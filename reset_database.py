#!/usr/bin/env python3
"""
Reset Database - Clear all data and insert sample data
Keeps database structure intact
"""

import sqlite3
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta
import random

def reset_database():
    """Clear all data and insert fresh sample data"""
    
    conn = sqlite3.connect('grievance_system.db')
    cursor = conn.cursor()
    
    print("\n" + "="*70)
    print("  DATABASE RESET - Clearing all data")
    print("="*70)
    
    # Step 1: Clear all data from tables
    print("\n[STEP 1] Clearing existing data...")
    
    tables = [
        'ml_model_metrics',
        'admin_notifications',
        'classification_feedback',
        'status_logs',
        'complaints',
        'users'
    ]
    
    for table in tables:
        try:
            cursor.execute(f'DELETE FROM {table}')
            count = cursor.rowcount
            print(f"  ✓ Cleared {count} rows from {table}")
        except Exception as e:
            print(f"  ⚠ Warning: Could not clear {table}: {e}")
    
    conn.commit()
    print("\n✓ All data cleared successfully")
    
    # Step 2: Insert sample users
    print("\n[STEP 2] Creating sample users...")
    
    # Admin user
    admin_hash = generate_password_hash('admin123')
    cursor.execute('''
        INSERT INTO users (username, email, password_hash, role, created_at)
        VALUES (?, ?, ?, ?, ?)
    ''', ('admin', 'admin@grievance.com', admin_hash, 'admin', datetime.now()))
    print("  ✓ Created admin user (admin/admin123)")
    
    # Department officers
    officer_hash = generate_password_hash('officer123')
    departments = ['Water', 'Electricity', 'Road', 'Sanitation', 'Transport', 'Safety']
    
    for dept in departments:
        cursor.execute('''
            INSERT INTO users (username, email, password_hash, role, department, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            f'{dept.lower()}_officer',
            f'{dept.lower()}@grievance.com',
            officer_hash,
            'officer',
            dept,
            datetime.now()
        ))
    print(f"  ✓ Created {len(departments)} department officers (password: officer123)")
    
    # Regular users
    user_hash = generate_password_hash('user123')
    sample_users = [
        ('rajesh_kumar', 'rajesh@example.com'),
        ('priya_sharma', 'priya@example.com'),
        ('amit_patel', 'amit@example.com'),
        ('sneha_reddy', 'sneha@example.com'),
        ('vikram_singh', 'vikram@example.com'),
        ('anita_desai', 'anita@example.com'),
        ('rahul_verma', 'rahul@example.com'),
        ('kavita_nair', 'kavita@example.com'),
        ('suresh_rao', 'suresh@example.com'),
        ('meera_joshi', 'meera@example.com')
    ]
    
    user_ids = []
    for username, email in sample_users:
        cursor.execute('''
            INSERT INTO users (username, email, password_hash, role, created_at)
            VALUES (?, ?, ?, ?, ?)
        ''', (username, email, user_hash, 'user', datetime.now()))
        user_ids.append(cursor.lastrowid)
    
    print(f"  ✓ Created {len(sample_users)} regular users (password: user123)")
    
    conn.commit()
    
    # Step 3: Insert sample complaints
    print("\n[STEP 3] Creating sample complaints...")
    
    sample_complaints = [
        # Water complaints (English)
        {
            'text': 'No water supply in our area for the past 3 days. This is very urgent and affecting daily life.',
            'location': 'Jayanagar 4th Block, Bangalore',
            'category': 'Water',
            'priority': 'High',
            'status': 'Pending',
            'language': 'en'
        },
        # Water complaint (Kannada)
        {
            'text': 'ನಮ್ಮ ಪ್ರದೇಶದಲ್ಲಿ 3 ದಿನಗಳಿಂದ ನೀರು ಸರಬರಾಜು ಇಲ್ಲ। ಇದು ತುಂಬಾ ತುರ್ತು ಮತ್ತು ದೈನಂದಿನ ಜೀವನವನ್ನು ಪರಿಣಾಮ ಬೀರುತ್ತಿದೆ।',
            'text_translated': 'No water supply in our area for the past 3 days. This is very urgent and affecting daily life.',
            'location': 'Rajajinagar, Bangalore',
            'category': 'Water',
            'priority': 'High',
            'status': 'Pending',
            'language': 'kn'
        },
        # Water complaint (Hindi)
        {
            'text': 'हमारे क्षेत्र में पिछले 3 दिनों से पानी की आपूर्ति नहीं है। यह बहुत जरूरी है और दैनिक जीवन को प्रभावित कर रहा है।',
            'text_translated': 'No water supply in our area for the past 3 days. This is very urgent and affecting daily life.',
            'location': 'Yelahanka, Bangalore',
            'category': 'Water',
            'priority': 'High',
            'status': 'In Progress',
            'language': 'hi'
        },
        {
            'text': 'Water pipe is leaking on the main road causing wastage and traffic problems.',
            'location': 'MG Road, Bangalore',
            'category': 'Water',
            'priority': 'High',
            'status': 'In Progress',
            'language': 'en'
        },
        {
            'text': 'Low water pressure in our locality. Water comes only for 2 hours in the morning.',
            'location': 'Koramangala 5th Block, Bangalore',
            'category': 'Water',
            'priority': 'Medium',
            'status': 'Pending',
            'language': 'en'
        },
        {
            'text': 'Dirty water coming from tap. Need water quality check urgently.',
            'location': 'Indiranagar, Bangalore',
            'category': 'Water',
            'priority': 'High',
            'status': 'Resolved',
            'language': 'en'
        },
        
        # Electricity complaints (English)
        {
            'text': 'Power cuts happening daily for 4-5 hours. This is affecting work from home.',
            'location': 'Whitefield, Bangalore',
            'category': 'Electricity',
            'priority': 'High',
            'status': 'In Progress',
            'language': 'en'
        },
        # Electricity complaint (Kannada)
        {
            'text': 'ನಮ್ಮ ಪ್ರದೇಶದಲ್ಲಿ ಬೀದಿ ದೀಪಗಳು ಕಳೆದ ವಾರದಿಂದ ಕೆಲಸ ಮಾಡುತ್ತಿಲ್ಲ। ರಾತ್ರಿ ತುಂಬಾ ಅಸುರಕ್ಷಿತವಾಗಿದೆ।',
            'text_translated': 'Street lights not working in our area for the past week. Very unsafe at night.',
            'location': 'HSR Layout, Bangalore',
            'category': 'Electricity',
            'priority': 'High',
            'status': 'Pending',
            'language': 'kn'
        },
        # Electricity complaint (Hindi)
        {
            'text': 'बिजली का मीटर गलत रीडिंग दिखा रहा है। इस महीने का बिल बहुत ज्यादा है।',
            'text_translated': 'Electricity meter showing wrong readings. Bill is very high this month.',
            'location': 'BTM Layout, Bangalore',
            'category': 'Electricity',
            'priority': 'Medium',
            'status': 'Pending',
            'language': 'hi'
        },
        {
            'text': 'Transformer near our building is making loud noise and sparking.',
            'location': 'Malleshwaram, Bangalore',
            'category': 'Electricity',
            'priority': 'High',
            'status': 'Resolved',
            'language': 'en'
        },
        
        # Road complaints (English)
        {
            'text': 'Big potholes on the main road causing accidents. Two-wheelers are falling daily.',
            'location': 'Outer Ring Road, Bangalore',
            'category': 'Road',
            'priority': 'High',
            'status': 'In Progress',
            'language': 'en'
        },
        # Road complaint (Kannada)
        {
            'text': 'ಜಂಕ್ಷನ್‌ನಲ್ಲಿ ಟ್ರಾಫಿಕ್ ಸಿಗ್ನಲ್ ಕೆಲಸ ಮಾಡುತ್ತಿಲ್ಲ। ಟ್ರಾಫಿಕ್ ಜಾಮ್ ಮತ್ತು ಅಪಘಾತಗಳಿಗೆ ಕಾರಣವಾಗುತ್ತಿದೆ।',
            'text_translated': 'Traffic signal not working at the junction. Causing traffic jams and accidents.',
            'location': 'Silk Board Junction, Bangalore',
            'category': 'Road',
            'priority': 'High',
            'status': 'Pending',
            'language': 'kn'
        },
        # Road complaint (Hindi)
        {
            'text': 'सड़क निर्माण का काम महीनों से अधूरा है। सड़क बहुत खराब हालत में है।',
            'text_translated': 'Road construction work incomplete for months. Road is in very bad condition.',
            'location': 'Bannerghatta Road, Bangalore',
            'category': 'Road',
            'priority': 'Medium',
            'status': 'In Progress',
            'language': 'hi'
        },
        {
            'text': 'Footpath is damaged and dangerous for pedestrians. Need urgent repair.',
            'location': 'Brigade Road, Bangalore',
            'category': 'Road',
            'priority': 'Medium',
            'status': 'Resolved',
            'language': 'en'
        },
        
        # Sanitation complaints (English)
        {
            'text': 'Garbage not collected for the past week. Smell is unbearable and unhygienic.',
            'location': 'JP Nagar 7th Phase, Bangalore',
            'category': 'Sanitation',
            'priority': 'High',
            'status': 'Pending',
            'language': 'en'
        },
        # Sanitation complaint (Kannada)
        {
            'text': 'ಡ್ರೈನೇಜ್ ವ್ಯವಸ್ಥೆ ತಡೆಯಾಗಿದ್ದು ಮಳೆಯ ಸಮಯದಲ್ಲಿ ನೀರು ಸೇರುತ್ತಿದೆ। ಸೊಳ್ಳೆ ಸಂತಾನೋತ್ಪತ್ತಿ ಆಗುತ್ತಿದೆ।',
            'text_translated': 'Drainage system blocked causing water logging during rains. Mosquito breeding.',
            'location': 'Yelahanka, Bangalore',
            'category': 'Sanitation',
            'priority': 'High',
            'status': 'In Progress',
            'language': 'kn'
        },
        # Sanitation complaint (Hindi)
        {
            'text': 'सार्वजनिक शौचालय बहुत खराब स्थिति में है। दिनों से साफ नहीं किया गया। बहुत गंदा है।',
            'text_translated': 'Public toilet in very bad condition. Not cleaned for days. Very dirty.',
            'location': 'Majestic Bus Stand, Bangalore',
            'category': 'Sanitation',
            'priority': 'Medium',
            'status': 'Pending',
            'language': 'hi'
        },
        {
            'text': 'Need more dustbins in our area. People are throwing garbage on the road.',
            'location': 'Rajajinagar, Bangalore',
            'category': 'Sanitation',
            'priority': 'Low',
            'status': 'Resolved',
            'language': 'en'
        },
        
        # Transport complaints (English)
        {
            'text': 'BMTC bus service very irregular on route 500. Buses not coming on time.',
            'location': 'Electronic City, Bangalore',
            'category': 'Transport',
            'priority': 'Medium',
            'status': 'Pending',
            'language': 'en'
        },
        # Transport complaint (Kannada)
        {
            'text': 'ಆಟೋ ರಿಕ್ಷಾ ಚಾಲಕರು ಮೀಟರ್ ಮೂಲಕ ಹೋಗಲು ನಿರಾಕರಿಸುತ್ತಿದ್ದಾರೆ। ಹೆಚ್ಚುವರಿ ಶುಲ್ಕ ವಿಧಿಸುತ್ತಿದ್ದಾರೆ।',
            'text_translated': 'Auto rickshaw drivers refusing to go by meter. Charging extra fare.',
            'location': 'Marathahalli, Bangalore',
            'category': 'Transport',
            'priority': 'Low',
            'status': 'Pending',
            'language': 'kn'
        },
        # Transport complaint (Hindi)
        {
            'text': 'बस स्टॉप शेल्टर क्षतिग्रस्त है और मरम्मत की जरूरत है। बारिश से कोई सुरक्षा नहीं।',
            'text_translated': 'Bus stop shelter damaged and needs repair. No protection from rain.',
            'location': 'Hebbal, Bangalore',
            'category': 'Transport',
            'priority': 'Low',
            'status': 'In Progress',
            'language': 'hi'
        },
        {
            'text': 'No parking space near market area. Vehicles parked on road causing traffic.',
            'location': 'KR Market, Bangalore',
            'category': 'Transport',
            'priority': 'Medium',
            'status': 'Resolved',
            'language': 'en'
        },
        
        # Safety complaints (English)
        {
            'text': 'Chain snatching incidents increasing in our area. Need police patrolling.',
            'location': 'Kammanahalli, Bangalore',
            'category': 'Safety',
            'priority': 'High',
            'status': 'In Progress',
            'language': 'en'
        },
        # Safety complaint (Kannada)
        {
            'text': 'ಬೀದಿ ನಾಯಿಗಳು ತುಂಬಾ ಆಕ್ರಮಣಕಾರಿ ಮತ್ತು ಅಪಾಯಕಾರಿ. ಮಕ್ಕಳು ಹೊರಗೆ ಹೋಗಲು ಭಯಪಡುತ್ತಿದ್ದಾರೆ।',
            'text_translated': 'Street dogs are very aggressive and dangerous. Children are scared to go out.',
            'location': 'Basavanagudi, Bangalore',
            'category': 'Safety',
            'priority': 'High',
            'status': 'Pending',
            'language': 'kn'
        },
        # Safety complaint (Hindi)
        {
            'text': 'अंधेरी गली में कोई रोशनी नहीं है। रात में महिलाओं के लिए बहुत असुरक्षित है।',
            'text_translated': 'Dark street with no lighting. Very unsafe for women at night.',
            'location': 'Vijayanagar, Bangalore',
            'category': 'Safety',
            'priority': 'High',
            'status': 'Pending',
            'language': 'hi'
        },
        {
            'text': 'Accident-prone area near school. Need speed breakers and warning signs.',
            'location': 'RT Nagar, Bangalore',
            'category': 'Safety',
            'priority': 'High',
            'status': 'Resolved',
            'language': 'en'
        },
        
        # Additional multilingual complaints
        # More Kannada complaints
        {
            'text': 'ನಮ್ಮ ಬೀದಿಯಲ್ಲಿ ದೊಡ್ಡ ಗುಂಡಿಗಳಿವೆ। ತುರ್ತು ದುರಸ್ತಿ ಬೇಕು।',
            'text_translated': 'There are big potholes on our street. Urgent repair needed.',
            'location': 'Vijayanagar, Bangalore',
            'category': 'Road',
            'priority': 'High',
            'status': 'Pending',
            'language': 'kn'
        },
        {
            'text': 'ಕಸ ಸಂಗ್ರಹಣೆ ಕೆಲಸ ಮಾಡುತ್ತಿಲ್ಲ। ನಮ್ಮ ಪ್ರದೇಶದಲ್ಲಿ ಕೊಳಕು ಹೆಚ್ಚಾಗಿದೆ।',
            'text_translated': 'Garbage collection not working. Dirt has increased in our area.',
            'location': 'Malleshwaram, Bangalore',
            'category': 'Sanitation',
            'priority': 'High',
            'status': 'In Progress',
            'language': 'kn'
        },
        
        # More Hindi complaints
        {
            'text': 'हमारे क्षेत्र में पानी का दबाव बहुत कम है। सुबह केवल 2 घंटे के लिए पानी आता है।',
            'text_translated': 'Water pressure is very low in our area. Water comes only for 2 hours in the morning.',
            'location': 'Hebbal, Bangalore',
            'category': 'Water',
            'priority': 'Medium',
            'status': 'Pending',
            'language': 'hi'
        },
        {
            'text': 'रोज 4-5 घंटे बिजली कटौती हो रही है। घर से काम करने में बहुत परेशानी हो रही है।',
            'text_translated': 'Power cuts happening daily for 4-5 hours. Having lot of trouble working from home.',
            'location': 'Marathahalli, Bangalore',
            'category': 'Electricity',
            'priority': 'High',
            'status': 'Pending',
            'language': 'hi'
        }
    ]
    
    # Resolution days mapping
    resolution_days = {
        'Water': {'High': 1, 'Medium': 3, 'Low': 7},
        'Electricity': {'High': 1, 'Medium': 2, 'Low': 5},
        'Road': {'High': 3, 'Medium': 7, 'Low': 15},
        'Sanitation': {'High': 1, 'Medium': 2, 'Low': 5},
        'Transport': {'High': 2, 'Medium': 5, 'Low': 10},
        'Safety': {'High': 1, 'Medium': 1, 'Low': 3}
    }
    
    complaint_ids = []
    
    for i, complaint in enumerate(sample_complaints):
        # Generate complaint ID
        days_ago = len(sample_complaints) - i
        created_date = datetime.now() - timedelta(days=days_ago)
        complaint_id = f"GRV{created_date.strftime('%Y%m%d')}{random.randint(10000000, 99999999):08X}"
        
        # Random user
        user_id = random.choice(user_ids)
        
        # Calculate ML confidence (simulate ML classification)
        confidence = random.uniform(0.75, 0.95)
        method = 'ml' if confidence > 0.7 else 'rule'
        needs_review = 1 if confidence < 0.7 else 0
        
        # Get estimated days
        estimated_days = resolution_days[complaint['category']][complaint['priority']]
        
        # Get language and translation
        original_language = complaint.get('language', 'en')
        text_translated = complaint.get('text_translated', None)
        
        # Insert complaint
        cursor.execute('''
            INSERT INTO complaints (
                complaint_id, user_id, text, text_translated, original_language,
                location, category, department, 
                priority, predicted_resolution_days, status, 
                ml_confidence, classification_method, needs_review,
                original_category, original_priority,
                created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            complaint_id,
            user_id,
            complaint['text'],
            text_translated,
            original_language,
            complaint['location'],
            complaint['category'],
            complaint['category'],  # department same as category
            complaint['priority'],
            estimated_days,
            complaint['status'],
            confidence,
            method,
            needs_review,
            complaint['category'],
            complaint['priority'],
            created_date,
            created_date
        ))
        
        complaint_ids.append((complaint_id, complaint['status'], created_date))
        
        # Insert status log
        cursor.execute('''
            INSERT INTO status_logs (complaint_id, new_status, changed_by, changed_at)
            VALUES (?, ?, ?, ?)
        ''', (complaint_id, 'Pending', user_id, created_date))
        
        # If status changed, add more status logs
        if complaint['status'] == 'In Progress':
            progress_date = created_date + timedelta(days=1)
            cursor.execute('''
                INSERT INTO status_logs (complaint_id, old_status, new_status, remarks, changed_by, changed_at)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (complaint_id, 'Pending', 'In Progress', 'Assigned to officer', 1, progress_date))
        
        elif complaint['status'] == 'Resolved':
            progress_date = created_date + timedelta(days=1)
            resolved_date = created_date + timedelta(days=random.randint(2, 5))
            
            cursor.execute('''
                INSERT INTO status_logs (complaint_id, old_status, new_status, remarks, changed_by, changed_at)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (complaint_id, 'Pending', 'In Progress', 'Assigned to officer', 1, progress_date))
            
            cursor.execute('''
                INSERT INTO status_logs (complaint_id, old_status, new_status, remarks, changed_by, changed_at)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (complaint_id, 'In Progress', 'Resolved', 'Issue resolved successfully', 1, resolved_date))
    
    print(f"  ✓ Created {len(sample_complaints)} sample complaints")
    
    # Step 4: Create admin notifications for pending complaints
    print("\n[STEP 4] Creating admin notifications...")
    
    notification_count = 0
    for complaint_id, status, created_date in complaint_ids:
        if status == 'Pending':
            cursor.execute('''
                INSERT INTO admin_notifications (
                    complaint_id, notification_type, message, is_read, created_at
                ) VALUES (?, ?, ?, ?, ?)
            ''', (
                complaint_id,
                'new_complaint',
                f'New complaint {complaint_id} submitted',
                0,
                created_date
            ))
            notification_count += 1
    
    print(f"  ✓ Created {notification_count} admin notifications")
    
    conn.commit()
    
    # Step 5: Display summary
    print("\n" + "="*70)
    print("  DATABASE RESET COMPLETE")
    print("="*70)
    
    # Get counts
    user_count = cursor.execute('SELECT COUNT(*) FROM users').fetchone()[0]
    complaint_count = cursor.execute('SELECT COUNT(*) FROM complaints').fetchone()[0]
    pending_count = cursor.execute('SELECT COUNT(*) FROM complaints WHERE status="Pending"').fetchone()[0]
    progress_count = cursor.execute('SELECT COUNT(*) FROM complaints WHERE status="In Progress"').fetchone()[0]
    resolved_count = cursor.execute('SELECT COUNT(*) FROM complaints WHERE status="Resolved"').fetchone()[0]
    notification_count = cursor.execute('SELECT COUNT(*) FROM admin_notifications WHERE is_read=0').fetchone()[0]
    
    print("\n📊 Database Summary:")
    print(f"  Users: {user_count}")
    print(f"    - Admin: 1")
    print(f"    - Officers: 6")
    print(f"    - Regular Users: 10")
    print(f"\n  Complaints: {complaint_count}")
    print(f"    - Pending: {pending_count}")
    print(f"    - In Progress: {progress_count}")
    print(f"    - Resolved: {resolved_count}")
    print(f"\n  Unread Notifications: {notification_count}")
    
    print("\n🔑 Login Credentials:")
    print("  Admin:")
    print("    Username: admin")
    print("    Password: admin123")
    print("\n  Officers (all departments):")
    print("    Username: water_officer, electricity_officer, etc.")
    print("    Password: officer123")
    print("\n  Regular Users:")
    print("    Username: rajesh_kumar, priya_sharma, etc.")
    print("    Password: user123")
    
    print("\n✅ Database reset successful!")
    print("="*70)
    print()
    
    conn.close()

if __name__ == "__main__":
    try:
        reset_database()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
