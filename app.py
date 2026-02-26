from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify, send_from_directory
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import sqlite3
import os
from datetime import datetime
import uuid
from ai_classifier import GrievanceClassifier
from ml_classifier import ml_classifier
from translations import get_text, get_available_languages
from translator import ComplaintTranslator
from ai_chatbot import chatbot

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize AI classifiers and translator
classifier = GrievanceClassifier()  # Keep for backward compatibility
translator = ComplaintTranslator()

def get_current_language():
    """Get current language from session or default to English"""
    return session.get('language', 'en')

@app.context_processor
def inject_language_functions():
    """Make translation functions available in all templates"""
    return {
        'get_text': lambda key: get_text(key, get_current_language()),
        'current_lang': get_current_language(),
        'available_languages': get_available_languages(),
        'current_year': datetime.now().year
    }

@app.route('/set_language/<lang_code>')
def set_language(lang_code):
    """Set the current language"""
    if lang_code in ['en', 'hi', 'kn']:
        session['language'] = lang_code
    return redirect(request.referrer or url_for('index'))

def get_db_connection():
    conn = sqlite3.connect('grievance_system.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    
    # Users table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user',
            department TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Complaints table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            complaint_id TEXT UNIQUE NOT NULL,
            user_id INTEGER NOT NULL,
            text TEXT NOT NULL,
            text_translated TEXT,
            original_language TEXT DEFAULT 'en',
            location TEXT,
            image_path TEXT,
            category TEXT NOT NULL,
            department TEXT NOT NULL,
            priority TEXT NOT NULL,
            predicted_resolution_days INTEGER,
            status TEXT DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Status logs table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS status_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            complaint_id TEXT NOT NULL,
            old_status TEXT,
            new_status TEXT NOT NULL,
            remarks TEXT,
            changed_by INTEGER,
            changed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (changed_by) REFERENCES users (id)
        )
    ''')
    
    # Create default admin user
    admin_hash = generate_password_hash('admin123')
    conn.execute('''
        INSERT OR IGNORE INTO users (username, email, password_hash, role)
        VALUES (?, ?, ?, ?)
    ''', ('admin', 'admin@grievance.com', admin_hash, 'admin'))
    
    # Create sample officers
    officer_hash = generate_password_hash('officer123')
    departments = ['Water', 'Electricity', 'Road', 'Sanitation', 'Transport', 'Safety']
    for dept in departments:
        conn.execute('''
            INSERT OR IGNORE INTO users (username, email, password_hash, role, department)
            VALUES (?, ?, ?, ?, ?)
        ''', (f'{dept.lower()}_officer', f'{dept.lower()}@grievance.com', officer_hash, 'officer', dept))
    
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        if not username or not email or not password:
            flash('All fields are required')
            return render_template('register.html')
        
        conn = get_db_connection()
        
        # Check if user exists
        existing_user = conn.execute(
            'SELECT id FROM users WHERE username = ? OR email = ?',
            (username, email)
        ).fetchone()
        
        if existing_user:
            flash('Username or email already exists')
            conn.close()
            return render_template('register.html')
        
        # Create new user
        password_hash = generate_password_hash(password)
        conn.execute(
            'INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)',
            (username, email, password_hash)
        )
        conn.commit()
        conn.close()
        
        flash('Registration successful! Please login.')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = get_db_connection()
        user = conn.execute(
            'SELECT * FROM users WHERE username = ?', (username,)
        ).fetchone()
        conn.close()
        
        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['role'] = user['role']
            session['department'] = user['department']
            
            if user['role'] == 'admin':
                return redirect(url_for('admin_dashboard'))
            elif user['role'] == 'officer':
                return redirect(url_for('officer_dashboard'))
            else:
                return redirect(url_for('user_dashboard'))
        else:
            flash('Invalid username or password')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

@app.route('/submit_complaint', methods=['GET', 'POST'])
def submit_complaint():
    if 'user_id' not in session or session['role'] != 'user':
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        text = request.form['text']
        location = request.form['location']
        
        if not text or not location:
            flash(get_text('complaint_text') + ' and ' + get_text('location') + ' are required')
            return render_template('submit_complaint.html')
        
        # Handle image upload
        image_path = None
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename:
                filename = secure_filename(file.filename)
                filename = f"{uuid.uuid4()}_{filename}"
                file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(file_path)
                # Store relative path for web display
                image_path = f"uploads/{filename}"
        
        # Translate complaint text if needed
        try:
            translation_result = translator.translate_text(text)
            original_text = translation_result['original']
            translated_text = translation_result['translated']
            detected_language = translation_result['detected_language']
            translation_applied = translation_result['translation_applied']
        except Exception as e:
            # Fallback if translation fails
            print(f"Translation error: {e}")
            original_text = text
            translated_text = None
            detected_language = 'en'
            translation_applied = False
        
        # Use translated text for AI classification, fallback to original
        text_for_ai = translated_text if translation_applied and translated_text else original_text
        
        # Use ML classifier
        classification = ml_classifier.classify_complaint(text_for_ai)
        
        # Generate unique complaint ID
        complaint_id = f"GRV{datetime.now().strftime('%Y%m%d')}{str(uuid.uuid4())[:8].upper()}"
        
        # Save to database with ML metadata
        conn = get_db_connection()
        conn.execute('''
            INSERT INTO complaints (
                complaint_id, user_id, text, text_translated, original_language,
                location, image_path, category, department, priority, predicted_resolution_days,
                ml_confidence, classification_method, needs_review, original_category, original_priority
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            complaint_id, session['user_id'], original_text, 
            translated_text if translation_applied else None,
            detected_language, location, image_path,
            classification['category'], classification['department'],
            classification['priority'], classification['estimated_days'],
            classification['confidence'], classification['method'], 
            1 if classification['needs_review'] else 0,
            classification['category'], classification['priority']
        ))
        
        # Log initial status
        conn.execute('''
            INSERT INTO status_logs (complaint_id, new_status, changed_by)
            VALUES (?, ?, ?)
        ''', (complaint_id, 'Pending', session['user_id']))
        
        # Create admin notification for new complaint
        notification_message = f"New complaint {complaint_id} submitted"
        if classification['needs_review']:
            notification_message += f" (Low confidence: {classification['confidence']:.0%} - Needs Review)"
        
        conn.execute('''
            INSERT INTO admin_notifications (complaint_id, notification_type, message, is_read)
            VALUES (?, ?, ?, ?)
        ''', (complaint_id, 'new_complaint', notification_message, 0))
        
        conn.commit()
        conn.close()
        
        # Create success message with translation info
        success_message = get_text('complaint_submitted') + f' Your complaint ID is: {complaint_id}'
        if translation_applied:
            lang_name = translator.get_language_name(detected_language)
            success_message += f' (Translated from {lang_name})'
        
        flash(success_message)
        return redirect(url_for('user_dashboard'))
    
    return render_template('submit_complaint.html')

@app.route('/user_dashboard')
def user_dashboard():
    if 'user_id' not in session or session['role'] != 'user':
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    complaints = conn.execute('''
        SELECT * FROM complaints WHERE user_id = ? ORDER BY created_at DESC
    ''', (session['user_id'],)).fetchall()
    conn.close()
    
    return render_template('user_dashboard.html', complaints=complaints)

@app.route('/officer_dashboard')
def officer_dashboard():
    if 'user_id' not in session or session['role'] != 'officer':
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    complaints_rows = conn.execute('''
        SELECT * FROM complaints WHERE department = ? ORDER BY created_at DESC
    ''', (session['department'],)).fetchall()
    conn.close()
    
    # Convert Row objects to dictionaries for JSON serialization
    complaints = [dict(row) for row in complaints_rows]
    
    return render_template('officer_dashboard.html', complaints=complaints)

@app.route('/update_status/<complaint_id>', methods=['POST'])
def update_status(complaint_id):
    if 'user_id' not in session or session['role'] != 'officer':
        return redirect(url_for('login'))
    
    new_status = request.form['status']
    remarks = request.form.get('remarks', '')
    
    conn = get_db_connection()
    
    # Get current status
    current = conn.execute(
        'SELECT status FROM complaints WHERE complaint_id = ?', (complaint_id,)
    ).fetchone()
    
    if current:
        old_status = current['status']
        
        # Update complaint status
        conn.execute('''
            UPDATE complaints SET status = ?, updated_at = CURRENT_TIMESTAMP
            WHERE complaint_id = ?
        ''', (new_status, complaint_id))
        
        # Log status change
        conn.execute('''
            INSERT INTO status_logs (complaint_id, old_status, new_status, remarks, changed_by)
            VALUES (?, ?, ?, ?, ?)
        ''', (complaint_id, old_status, new_status, remarks, session['user_id']))
        
        conn.commit()
        flash('Status updated successfully')
    
    conn.close()
    return redirect(url_for('officer_dashboard'))

@app.route('/admin_dashboard')
def admin_dashboard():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    
    # Get all complaints
    complaints = conn.execute('''
        SELECT c.*, u.username FROM complaints c
        JOIN users u ON c.user_id = u.id
        ORDER BY c.created_at DESC
    ''').fetchall()
    
    # Get comprehensive statistics
    stats = {}
    
    # Complaints by department
    dept_stats = conn.execute('''
        SELECT department, COUNT(*) as count FROM complaints GROUP BY department
    ''').fetchall()
    stats['departments'] = dict(dept_stats)
    
    # Status counts
    status_stats = conn.execute('''
        SELECT status, COUNT(*) as count FROM complaints GROUP BY status
    ''').fetchall()
    stats['status'] = dict(status_stats)
    
    # Priority distribution
    priority_stats = conn.execute('''
        SELECT priority, COUNT(*) as count FROM complaints GROUP BY priority
    ''').fetchall()
    stats['priority'] = dict(priority_stats)
    
    # Monthly complaint trends (last 6 months)
    monthly_stats = conn.execute('''
        SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count 
        FROM complaints 
        WHERE created_at >= date('now', '-6 months')
        GROUP BY strftime('%Y-%m', created_at)
        ORDER BY month
    ''').fetchall()
    stats['monthly'] = dict(monthly_stats)
    
    # Department-wise priority distribution
    dept_priority_stats = conn.execute('''
        SELECT department, priority, COUNT(*) as count 
        FROM complaints 
        GROUP BY department, priority
    ''').fetchall()
    
    # Organize department-priority data
    dept_priority_data = {}
    for row in dept_priority_stats:
        dept = row['department']
        priority = row['priority']
        count = row['count']
        
        if dept not in dept_priority_data:
            dept_priority_data[dept] = {'High': 0, 'Medium': 0, 'Low': 0}
        dept_priority_data[dept][priority] = count
    
    stats['dept_priority'] = dept_priority_data
    
    # Resolution time analysis
    resolution_stats = conn.execute('''
        SELECT department, 
               AVG(predicted_resolution_days) as avg_resolution_days,
               COUNT(*) as total_complaints,
               COUNT(CASE WHEN status = 'Resolved' THEN 1 END) as resolved_complaints,
               AVG(CASE WHEN status = 'Resolved' 
                   THEN julianday('now') - julianday(created_at) 
                   END) as actual_avg_days
        FROM complaints 
        GROUP BY department
    ''').fetchall()
    stats['resolution'] = dict((row['department'], {
        'avg_days': round(row['avg_resolution_days'], 1),
        'total': row['total_complaints'],
        'resolved': row['resolved_complaints'],
        'actual_avg_days': round(row['actual_avg_days'] or 0, 1),
        'resolution_rate': round((row['resolved_complaints'] / row['total_complaints']) * 100, 1) if row['total_complaints'] > 0 else 0
    }) for row in resolution_stats)
    
    # AI Analytics - Most complained department
    most_complained_dept = max(stats['departments'].items(), key=lambda x: x[1]) if stats['departments'] else ('N/A', 0)
    stats['most_complained_dept'] = {'name': most_complained_dept[0], 'count': most_complained_dept[1]}
    
    # Hotspot locations analysis
    location_stats = conn.execute('''
        SELECT location, COUNT(*) as count, department
        FROM complaints 
        GROUP BY location, department
        ORDER BY count DESC
        LIMIT 10
    ''').fetchall()
    stats['hotspots'] = [{'location': row['location'], 'count': row['count'], 'department': row['department']} for row in location_stats]
    
    # Officer performance analysis
    officer_performance = conn.execute('''
        SELECT u.username, u.department, u.id,
               COUNT(c.id) as assigned_complaints,
               COUNT(CASE WHEN c.status = 'Resolved' THEN 1 END) as resolved_complaints,
               AVG(CASE WHEN c.status = 'Resolved' 
                   THEN julianday('now') - julianday(c.created_at) 
                   END) as avg_resolution_days,
               COUNT(CASE WHEN c.status = 'In Progress' THEN 1 END) as in_progress_complaints
        FROM users u
        LEFT JOIN complaints c ON u.department = c.department
        WHERE u.role = 'officer'
        GROUP BY u.id, u.username, u.department
        ORDER BY resolved_complaints DESC, avg_resolution_days ASC
    ''').fetchall()
    
    stats['officer_performance'] = [{
        'username': row['username'],
        'department': row['department'],
        'assigned': row['assigned_complaints'],
        'resolved': row['resolved_complaints'],
        'in_progress': row['in_progress_complaints'],
        'avg_days': round(row['avg_resolution_days'] or 0, 1),
        'resolution_rate': round((row['resolved_complaints'] / row['assigned_complaints']) * 100, 1) if row['assigned_complaints'] > 0 else 0,
        'performance_score': calculate_performance_score(row)
    } for row in officer_performance]
    
    # Weekly trends for better insights
    weekly_stats = conn.execute('''
        SELECT strftime('%Y-W%W', created_at) as week, COUNT(*) as count 
        FROM complaints 
        WHERE created_at >= date('now', '-8 weeks')
        GROUP BY strftime('%Y-W%W', created_at)
        ORDER BY week
    ''').fetchall()
    stats['weekly'] = dict(weekly_stats)
    
    # Priority trends over time
    priority_trends = conn.execute('''
        SELECT strftime('%Y-%m', created_at) as month, priority, COUNT(*) as count 
        FROM complaints 
        WHERE created_at >= date('now', '-6 months')
        GROUP BY strftime('%Y-%m', created_at), priority
        ORDER BY month
    ''').fetchall()
    
    priority_trends_data = {}
    for row in priority_trends:
        month = row['month']
        priority = row['priority']
        count = row['count']
        
        if month not in priority_trends_data:
            priority_trends_data[month] = {'High': 0, 'Medium': 0, 'Low': 0}
        priority_trends_data[month][priority] = count
    
    stats['priority_trends'] = priority_trends_data
    
    # Officers
    officers = conn.execute('''
        SELECT * FROM users WHERE role = 'officer' ORDER BY department
    ''').fetchall()
    
    conn.close()
    
    return render_template('admin_dashboard.html', 
                         complaints=complaints, 
                         stats=stats, 
                         officers=officers)

def calculate_performance_score(officer_data):
    """Calculate performance score for officers based on multiple factors"""
    assigned = officer_data['assigned_complaints'] or 0
    resolved = officer_data['resolved_complaints'] or 0
    avg_days = officer_data['avg_resolution_days'] or 0
    
    if assigned == 0:
        return 0
    
    # Resolution rate (40% weight)
    resolution_rate = (resolved / assigned) * 100
    resolution_score = min(resolution_rate, 100) * 0.4
    
    # Speed score (30% weight) - lower days = higher score
    speed_score = max(0, (30 - avg_days) / 30) * 100 * 0.3 if avg_days > 0 else 0
    
    # Volume score (30% weight) - handling more complaints
    volume_score = min(assigned / 10, 1) * 100 * 0.3
    
    return round(resolution_score + speed_score + volume_score, 1)

@app.route('/test_translation', methods=['GET', 'POST'])
def test_translation():
    """Test route for translation functionality"""
    if request.method == 'POST':
        text = request.form.get('text', '')
        if text:
            result = translator.translate_text(text)
            return jsonify(result)
    
    return render_template('test_translation.html')

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    """Serve uploaded files"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/chatbot')
def chatbot_page():
    """Chatbot interface page"""
    return render_template('chatbot.html')

@app.route('/api/chatbot/message', methods=['POST'])
def chatbot_message():
    """Handle chatbot messages"""
    try:
        data = request.get_json()
        message = data.get('message', '').strip()
        user_language = data.get('language', session.get('language', 'en'))
        
        if not message:
            return jsonify({'error': 'Message is required'}), 400
        
        # Generate response
        response_data = chatbot.generate_response(message, user_language)
        
        # Get quick suggestions
        suggestions = chatbot.get_quick_suggestions(user_language)
        
        return jsonify({
            'response': response_data['response'],
            'intent': response_data['intent'],
            'confidence': response_data['confidence'],
            'timestamp': response_data['timestamp'],
            'suggestions': suggestions[:4]  # Limit to 4 suggestions
        })
        
    except Exception as e:
        return jsonify({'error': f'Chatbot error: {str(e)}'}), 500

@app.route('/api/chatbot/suggestions')
def chatbot_suggestions():
    """Get quick suggestions for chatbot"""
    user_language = request.args.get('language', session.get('language', 'en'))
    suggestions = chatbot.get_quick_suggestions(user_language)
    return jsonify({'suggestions': suggestions})

@app.route('/api/chatbot/clear', methods=['POST'])
def chatbot_clear():
    """Clear chatbot conversation history"""
    try:
        chatbot.clear_history()
        return jsonify({'success': True, 'message': 'Conversation cleared'})
    except Exception as e:
        return jsonify({'error': f'Clear error: {str(e)}'}), 500

# ============================================================================
# ML CLASSIFIER AND ADMIN REVIEW ROUTES
# ============================================================================

@app.route('/admin_ml_review')
def admin_ml_review():
    """ML Classification Review Page"""
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
    
    return render_template('admin_ml_review.html')

@app.route('/api/admin/notifications')
def get_admin_notifications():
    """Get unread notifications for admin"""
    if 'user_id' not in session or session['role'] != 'admin':
        return jsonify({'error': 'Unauthorized'}), 403
    
    conn = get_db_connection()
    notifications = conn.execute('''
        SELECT * FROM admin_notifications 
        WHERE is_read = 0 
        ORDER BY created_at DESC
        LIMIT 50
    ''').fetchall()
    conn.close()
    
    return jsonify({
        'notifications': [dict(n) for n in notifications],
        'count': len(notifications)
    })

@app.route('/api/admin/mark_notification_read/<int:notification_id>', methods=['POST'])
def mark_notification_read(notification_id):
    """Mark a notification as read"""
    if 'user_id' not in session or session['role'] != 'admin':
        return jsonify({'error': 'Unauthorized'}), 403
    
    conn = get_db_connection()
    conn.execute('''
        UPDATE admin_notifications 
        SET is_read = 1, read_at = CURRENT_TIMESTAMP, admin_id = ?
        WHERE id = ?
    ''', (session['user_id'], notification_id))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

@app.route('/api/admin/review_complaint/<complaint_id>', methods=['POST'])
def review_complaint(complaint_id):
    """Admin reviews and corrects complaint classification"""
    if 'user_id' not in session or session['role'] != 'admin':
        return jsonify({'error': 'Unauthorized'}), 403
    
    data = request.get_json()
    corrected_category = data.get('category')
    corrected_priority = data.get('priority')
    feedback_text = data.get('feedback', '')
    
    if not corrected_category or not corrected_priority:
        return jsonify({'error': 'Category and priority are required'}), 400
    
    conn = get_db_connection()
    
    # Get current complaint data
    complaint = conn.execute('''
        SELECT * FROM complaints WHERE complaint_id = ?
    ''', (complaint_id,)).fetchone()
    
    if not complaint:
        conn.close()
        return jsonify({'error': 'Complaint not found'}), 404
    
    original_category = complaint['original_category'] or complaint['category']
    original_priority = complaint['original_priority'] or complaint['priority']
    ml_confidence = complaint['ml_confidence']
    
    # Check if classification was changed
    classification_changed = (
        corrected_category != complaint['category'] or 
        corrected_priority != complaint['priority']
    )
    
    # Update complaint with corrected classification
    corrected_department = corrected_category  # Department matches category
    estimated_days = ml_classifier.resolution_days[corrected_category][corrected_priority]
    
    conn.execute('''
        UPDATE complaints 
        SET category = ?, department = ?, priority = ?, 
            predicted_resolution_days = ?,
            needs_review = 0, reviewed_by = ?, reviewed_at = CURRENT_TIMESTAMP
        WHERE complaint_id = ?
    ''', (corrected_category, corrected_department, corrected_priority, 
          estimated_days, session['user_id'], complaint_id))
    
    # Log feedback if classification was changed
    if classification_changed:
        conn.execute('''
            INSERT INTO classification_feedback (
                complaint_id, original_category, original_priority,
                corrected_category, corrected_priority, admin_id, 
                feedback_text, ml_confidence
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (complaint_id, original_category, original_priority,
              corrected_category, corrected_priority, session['user_id'],
              feedback_text, ml_confidence))
        
        # Train ML model with feedback
        complaint_text = complaint['text_translated'] or complaint['text']
        ml_classifier.learn_from_feedback(
            complaint_text, corrected_category, corrected_priority, session['user_id']
        )
    
    conn.commit()
    conn.close()
    
    return jsonify({
        'success': True,
        'classification_changed': classification_changed,
        'message': 'Complaint reviewed successfully'
    })

@app.route('/api/admin/complaints_needing_review')
def get_complaints_needing_review():
    """Get complaints that need admin review"""
    if 'user_id' not in session or session['role'] != 'admin':
        return jsonify({'error': 'Unauthorized'}), 403
    
    conn = get_db_connection()
    complaints = conn.execute('''
        SELECT c.*, u.username 
        FROM complaints c
        JOIN users u ON c.user_id = u.id
        WHERE c.needs_review = 1 AND c.reviewed_by IS NULL
        ORDER BY c.created_at DESC
    ''').fetchall()
    conn.close()
    
    return jsonify({
        'complaints': [dict(c) for c in complaints],
        'count': len(complaints)
    })

@app.route('/api/admin/ml_stats')
def get_ml_stats():
    """Get ML model statistics"""
    if 'user_id' not in session or session['role'] != 'admin':
        return jsonify({'error': 'Unauthorized'}), 403
    
    conn = get_db_connection()
    
    # Get feedback statistics
    total_feedbacks = conn.execute('''
        SELECT COUNT(*) as count FROM classification_feedback
    ''').fetchone()['count']
    
    # Get complaints by classification method
    method_stats = conn.execute('''
        SELECT classification_method, COUNT(*) as count, AVG(ml_confidence) as avg_confidence
        FROM complaints
        GROUP BY classification_method
    ''').fetchall()
    
    # Get accuracy (complaints that weren't corrected)
    total_reviewed = conn.execute('''
        SELECT COUNT(*) as count FROM complaints WHERE reviewed_by IS NOT NULL
    ''').fetchone()['count']
    
    total_corrected = conn.execute('''
        SELECT COUNT(*) as count FROM classification_feedback
    ''').fetchone()['count']
    
    accuracy = ((total_reviewed - total_corrected) / total_reviewed * 100) if total_reviewed > 0 else 0
    
    conn.close()
    
    # Get model stats from classifier
    model_stats = ml_classifier.get_model_stats()
    
    return jsonify({
        'total_feedbacks': total_feedbacks,
        'total_reviewed': total_reviewed,
        'total_corrected': total_corrected,
        'accuracy': round(accuracy, 2),
        'method_stats': [dict(m) for m in method_stats],
        'model_info': model_stats
    })

@app.route('/api/admin/all_complaints')
def get_all_complaints():
    """Get all complaints with ML data for admin review"""
    if 'user_id' not in session or session['role'] != 'admin':
        return jsonify({'error': 'Unauthorized'}), 403
    
    conn = get_db_connection()
    complaints = conn.execute('''
        SELECT c.*, u.username 
        FROM complaints c
        JOIN users u ON c.user_id = u.id
        ORDER BY c.created_at DESC
        LIMIT 100
    ''').fetchall()
    conn.close()
    
    return jsonify({
        'complaints': [dict(c) for c in complaints],
        'count': len(complaints)
    })

if __name__ == '__main__':
    init_db()
    app.run(debug=True)