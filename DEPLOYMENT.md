# 🚀 Deployment Guide - Grievance Management System

Complete guide for deploying the Grievance Management System with ML Classification.

---

## 📋 Table of Contents

1. [System Requirements](#system-requirements)
2. [Pre-Deployment Checklist](#pre-deployment-checklist)
3. [Local Development Setup](#local-development-setup)
4. [Production Deployment](#production-deployment)
5. [Database Setup](#database-setup)
6. [ML Model Setup](#ml-model-setup)
7. [Configuration](#configuration)
8. [Security Hardening](#security-hardening)
9. [Testing](#testing)
10. [Monitoring](#monitoring)
11. [Backup & Recovery](#backup--recovery)
12. [Troubleshooting](#troubleshooting)

---

## System Requirements

### Minimum Requirements

**Hardware:**
- CPU: 2 cores
- RAM: 2 GB
- Storage: 5 GB
- Network: Stable internet connection

**Software:**
- Python: 3.8 or higher (tested on 3.14)
- pip: Latest version
- SQLite: 3.x (included with Python)
- Web Browser: Chrome, Firefox, Safari, or Edge

### Recommended Requirements

**Hardware:**
- CPU: 4 cores
- RAM: 4 GB
- Storage: 10 GB
- Network: High-speed internet

**Software:**
- Python: 3.10+
- pip: Latest version
- PostgreSQL: 12+ (for production)
- Nginx: Latest (for production)
- Supervisor: Latest (for process management)

---

## Pre-Deployment Checklist

### Before You Start

- [ ] Python 3.8+ installed
- [ ] pip package manager available
- [ ] Git installed (optional, for version control)
- [ ] Admin credentials decided
- [ ] Domain name configured (for production)
- [ ] SSL certificate ready (for production)
- [ ] Backup strategy planned
- [ ] Monitoring tools selected

---

## Local Development Setup

### Step 1: Download/Clone the Project

```bash
# If using Git
git clone <repository-url>
cd grievance-management-system

# Or extract from ZIP
unzip grievance-management-system.zip
cd grievance-management-system
```

### Step 2: Create Virtual Environment (Recommended)

**Windows:**
```bash
py -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
# Upgrade pip first
py -m pip install --upgrade pip

# Install all requirements
py -m pip install -r requirements.txt
```

**Expected packages:**
- Flask==2.3.3
- Werkzeug==2.3.7
- scikit-learn>=1.3.0
- numpy>=1.24.3
- scipy (auto-installed)
- joblib (auto-installed)

### Step 4: Initialize Database

```bash
# Run database setup
py update_database_schema.py
```

**This creates:**
- `grievance_system.db` file
- All required tables
- Default admin user
- Sample officer accounts

### Step 5: Initialize ML Models

```bash
# Run ML setup
py setup_ml_system.py
```

**This creates:**
- `models/` directory
- `models/classifier_model.pkl` (trained models)
- `models/training_history.json` (training log)

### Step 6: Start Development Server

```bash
# Start Flask development server
py app.py
```

**Output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### Step 7: Access the Application

Open browser and navigate to:
- **URL:** http://localhost:5000
- **Admin Login:** admin / admin123
- **Officer Login:** water_officer / officer123 (or any department)

---

## Production Deployment

### Option 1: Deploy with Gunicorn (Recommended)

#### Step 1: Install Gunicorn

```bash
pip install gunicorn
```

#### Step 2: Create WSGI Entry Point

Create `wsgi.py`:
```python
from app import app

if __name__ == "__main__":
    app.run()
```

#### Step 3: Run with Gunicorn

```bash
gunicorn --bind 0.0.0.0:8000 --workers 4 wsgi:app
```

**Configuration:**
- `--bind 0.0.0.0:8000` - Listen on all interfaces, port 8000
- `--workers 4` - Number of worker processes (2-4 × CPU cores)
- `wsgi:app` - Module and application name

#### Step 4: Create Systemd Service (Linux)

Create `/etc/systemd/system/grievance.service`:
```ini
[Unit]
Description=Grievance Management System
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/grievance-system
Environment="PATH=/var/www/grievance-system/venv/bin"
ExecStart=/var/www/grievance-system/venv/bin/gunicorn --bind 0.0.0.0:8000 --workers 4 wsgi:app

[Install]
WantedBy=multi-user.target
```

**Enable and start:**
```bash
sudo systemctl enable grievance
sudo systemctl start grievance
sudo systemctl status grievance
```

### Option 2: Deploy with Nginx Reverse Proxy

#### Step 1: Install Nginx

```bash
# Ubuntu/Debian
sudo apt update
sudo apt install nginx

# CentOS/RHEL
sudo yum install nginx
```

#### Step 2: Configure Nginx

Create `/etc/nginx/sites-available/grievance`:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /static {
        alias /var/www/grievance-system/static;
        expires 30d;
    }

    client_max_body_size 16M;
}
```

**Enable site:**
```bash
sudo ln -s /etc/nginx/sites-available/grievance /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### Option 3: Deploy with SSL (HTTPS)

#### Step 1: Install Certbot

```bash
# Ubuntu/Debian
sudo apt install certbot python3-certbot-nginx

# CentOS/RHEL
sudo yum install certbot python3-certbot-nginx
```

#### Step 2: Obtain SSL Certificate

```bash
sudo certbot --nginx -d your-domain.com
```

**Certbot will:**
- Obtain certificate from Let's Encrypt
- Automatically configure Nginx
- Set up auto-renewal

#### Step 3: Verify SSL

Visit: https://your-domain.com

**Check:**
- Green padlock in browser
- Valid certificate
- HTTPS redirect working

### Option 4: Deploy on Cloud Platforms

#### AWS EC2

1. **Launch EC2 Instance**
   - AMI: Ubuntu 22.04 LTS
   - Instance Type: t2.small or larger
   - Security Group: Allow ports 22, 80, 443

2. **Connect and Setup**
   ```bash
   ssh -i your-key.pem ubuntu@your-ec2-ip
   sudo apt update
   sudo apt install python3-pip python3-venv nginx
   ```

3. **Deploy Application**
   ```bash
   cd /var/www
   git clone <your-repo>
   cd grievance-system
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Configure and Start**
   - Follow Gunicorn + Nginx steps above
   - Configure security groups
   - Set up Elastic IP (optional)

#### Google Cloud Platform

1. **Create Compute Engine Instance**
   - Machine type: e2-small or larger
   - Boot disk: Ubuntu 22.04 LTS
   - Firewall: Allow HTTP/HTTPS

2. **Setup Application**
   ```bash
   gcloud compute ssh your-instance-name
   # Follow same steps as AWS
   ```

#### Heroku

1. **Create Procfile**
   ```
   web: gunicorn wsgi:app
   ```

2. **Create runtime.txt**
   ```
   python-3.10.12
   ```

3. **Deploy**
   ```bash
   heroku create your-app-name
   git push heroku main
   heroku run python update_database_schema.py
   ```

#### DigitalOcean

1. **Create Droplet**
   - Image: Ubuntu 22.04
   - Plan: Basic ($6/month or higher)
   - Add SSH key

2. **Setup**
   ```bash
   ssh root@your-droplet-ip
   # Follow standard deployment steps
   ```

---

## Database Setup

### SQLite (Development/Small Scale)

**Default configuration** - No additional setup needed.

**Location:** `grievance_system.db` in project root

**Backup:**
```bash
# Create backup
cp grievance_system.db grievance_system.db.backup

# Restore backup
cp grievance_system.db.backup grievance_system.db
```

### PostgreSQL (Production/Large Scale)

#### Step 1: Install PostgreSQL

```bash
# Ubuntu/Debian
sudo apt install postgresql postgresql-contrib

# CentOS/RHEL
sudo yum install postgresql-server postgresql-contrib
```

#### Step 2: Create Database

```bash
sudo -u postgres psql

CREATE DATABASE grievance_db;
CREATE USER grievance_user WITH PASSWORD 'your-secure-password';
GRANT ALL PRIVILEGES ON DATABASE grievance_db TO grievance_user;
\q
```

#### Step 3: Install Python PostgreSQL Adapter

```bash
pip install psycopg2-binary
```

#### Step 4: Update app.py

Replace SQLite connection with PostgreSQL:

```python
import psycopg2
from psycopg2.extras import RealDictCursor

def get_db_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="grievance_db",
        user="grievance_user",
        password="your-secure-password"
    )
    conn.row_factory = RealDictCursor
    return conn
```

#### Step 5: Migrate Data (Optional)

If migrating from SQLite:

```bash
# Export from SQLite
sqlite3 grievance_system.db .dump > dump.sql

# Import to PostgreSQL
psql -U grievance_user -d grievance_db -f dump.sql
```

---

## ML Model Setup

### Initial Setup

```bash
# Run setup script
py setup_ml_system.py
```

**This creates:**
- Trained ML models
- Seed training data
- Model metrics tracking

### Verify ML Models

```bash
# Test classification
py -c "from ml_classifier import ml_classifier; print(ml_classifier.classify_complaint('no water supply urgent'))"
```

**Expected output:**
```python
{
    'category': 'Water',
    'priority': 'High',
    'confidence': 0.84,
    'method': 'ml',
    'needs_review': False
}
```

### Model Files

**Location:** `models/` directory

**Files:**
- `classifier_model.pkl` - Trained ML models (category + priority)
- `training_history.json` - Training data log

**Backup:**
```bash
# Backup models
cp -r models models_backup_$(date +%Y%m%d)

# Restore models
cp -r models_backup_20260225 models
```

### Model Retraining

**Automatic:** Retrains every 10 admin corrections

**Manual:**
```python
from ml_classifier import ml_classifier

# Force retrain with current training data
ml_classifier._retrain_models(training_samples)
ml_classifier.save_models()
```

---

## Configuration

### Environment Variables

Create `.env` file:

```bash
# Flask Configuration
FLASK_APP=app.py
FLASK_ENV=production
SECRET_KEY=your-very-secure-secret-key-change-this

# Database Configuration
DATABASE_URL=sqlite:///grievance_system.db
# Or for PostgreSQL:
# DATABASE_URL=postgresql://user:password@localhost/grievance_db

# Upload Configuration
UPLOAD_FOLDER=static/uploads
MAX_CONTENT_LENGTH=16777216  # 16MB in bytes

# ML Configuration
ML_MODEL_PATH=models/classifier_model.pkl
ML_CONFIDENCE_THRESHOLD=0.7

# Email Configuration (Optional)
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password

# Admin Configuration
DEFAULT_ADMIN_USERNAME=admin
DEFAULT_ADMIN_PASSWORD=admin123  # CHANGE IN PRODUCTION!
```

### Load Environment Variables

Install python-dotenv:
```bash
pip install python-dotenv
```

Update `app.py`:
```python
from dotenv import load_dotenv
import os

load_dotenv()

app.secret_key = os.getenv('SECRET_KEY', 'fallback-secret-key')
app.config['UPLOAD_FOLDER'] = os.getenv('UPLOAD_FOLDER', 'static/uploads')
```

### Application Settings

Edit `app.py` configuration:

```python
# Debug mode (disable in production)
app.debug = False

# Secret key (use environment variable)
app.secret_key = os.getenv('SECRET_KEY')

# Upload settings
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB

# Session settings
app.config['SESSION_COOKIE_SECURE'] = True  # HTTPS only
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
```

---

## Security Hardening

### 1. Change Default Credentials

**Admin Account:**
```python
# In app.py init_db() function
admin_hash = generate_password_hash('YOUR-STRONG-PASSWORD')
conn.execute('''
    INSERT OR IGNORE INTO users (username, email, password_hash, role)
    VALUES (?, ?, ?, ?)
''', ('admin', 'admin@yourdomain.com', admin_hash, 'admin'))
```

**Officer Accounts:**
```python
officer_hash = generate_password_hash('STRONG-OFFICER-PASSWORD')
```

### 2. Secure Secret Key

Generate strong secret key:
```python
import secrets
print(secrets.token_hex(32))
```

Use in production:
```python
app.secret_key = os.getenv('SECRET_KEY', secrets.token_hex(32))
```

### 3. Enable HTTPS

- Use SSL certificate (Let's Encrypt)
- Force HTTPS redirect
- Set secure cookie flags

### 4. File Upload Security

```python
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'pdf'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS
```

### 5. SQL Injection Prevention

**Already implemented** - Using parameterized queries:
```python
# Good (parameterized)
conn.execute('SELECT * FROM users WHERE username = ?', (username,))

# Bad (vulnerable)
# conn.execute(f'SELECT * FROM users WHERE username = {username}')
```

### 6. XSS Prevention

**Already implemented** - Flask auto-escapes templates

**Additional protection:**
```python
from markupsafe import escape

user_input = escape(request.form['text'])
```

### 7. CSRF Protection

Install Flask-WTF:
```bash
pip install Flask-WTF
```

Enable CSRF:
```python
from flask_wtf.csrf import CSRFProtect

csrf = CSRFProtect(app)
```

### 8. Rate Limiting

Install Flask-Limiter:
```bash
pip install Flask-Limiter
```

Add rate limiting:
```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

@app.route('/login', methods=['POST'])
@limiter.limit("5 per minute")
def login():
    # Login logic
    pass
```

### 9. Security Headers

```python
@app.after_request
def set_security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'SAMEORIGIN'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    return response
```

### 10. Firewall Configuration

```bash
# Ubuntu/Debian (UFW)
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable

# CentOS/RHEL (firewalld)
sudo firewall-cmd --permanent --add-service=http
sudo firewall-cmd --permanent --add-service=https
sudo firewall-cmd --reload
```

---

## Testing

### 1. Unit Tests

Create `tests/test_app.py`:
```python
import unittest
from app import app

class TestApp(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_index(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)

    def test_login_page(self):
        response = self.app.get('/login')
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
```

Run tests:
```bash
py -m pytest tests/
```

### 2. ML Model Tests

```bash
# Test classification
py ml_classifier.py
```

### 3. Load Testing

Install locust:
```bash
pip install locust
```

Create `locustfile.py`:
```python
from locust import HttpUser, task, between

class GrievanceUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def index(self):
        self.client.get("/")

    @task
    def login(self):
        self.client.post("/login", {
            "username": "testuser",
            "password": "testpass"
        })
```

Run load test:
```bash
locust -f locustfile.py
```

### 4. Security Testing

```bash
# Check for vulnerabilities
pip install safety
safety check

# Scan for security issues
pip install bandit
bandit -r app.py
```

---

## Monitoring

### 1. Application Logs

Configure logging in `app.py`:
```python
import logging
from logging.handlers import RotatingFileHandler

if not app.debug:
    file_handler = RotatingFileHandler('logs/grievance.log', maxBytes=10240, backupCount=10)
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    ))
    file_handler.setLevel(logging.INFO)
    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)
    app.logger.info('Grievance System startup')
```

### 2. System Monitoring

**Install monitoring tools:**
```bash
# htop for system monitoring
sudo apt install htop

# Monitor processes
htop
```

### 3. Database Monitoring

```bash
# SQLite
sqlite3 grievance_system.db "SELECT COUNT(*) FROM complaints;"

# PostgreSQL
psql -U grievance_user -d grievance_db -c "SELECT COUNT(*) FROM complaints;"
```

### 4. ML Model Monitoring

Check model performance:
```bash
py -c "from ml_classifier import ml_classifier; print(ml_classifier.get_model_stats())"
```

### 5. Uptime Monitoring

Use services like:
- UptimeRobot (free)
- Pingdom
- StatusCake
- New Relic

---

## Backup & Recovery

### 1. Database Backup

**Automated backup script** (`backup.sh`):
```bash
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/var/backups/grievance"

# Create backup directory
mkdir -p $BACKUP_DIR

# Backup database
cp grievance_system.db $BACKUP_DIR/grievance_db_$DATE.db

# Backup models
cp -r models $BACKUP_DIR/models_$DATE

# Keep only last 30 days
find $BACKUP_DIR -name "*.db" -mtime +30 -delete
find $BACKUP_DIR -name "models_*" -mtime +30 -exec rm -rf {} \;

echo "Backup completed: $DATE"
```

**Schedule with cron:**
```bash
# Edit crontab
crontab -e

# Add daily backup at 2 AM
0 2 * * * /path/to/backup.sh
```

### 2. Application Backup

```bash
# Backup entire application
tar -czf grievance_backup_$(date +%Y%m%d).tar.gz \
    app.py \
    templates/ \
    static/ \
    models/ \
    grievance_system.db \
    requirements.txt
```

### 3. Recovery Procedure

```bash
# Stop application
sudo systemctl stop grievance

# Restore database
cp /var/backups/grievance/grievance_db_20260225.db grievance_system.db

# Restore models
cp -r /var/backups/grievance/models_20260225 models

# Start application
sudo systemctl start grievance
```

---

## Troubleshooting

### Common Issues

#### 1. Port Already in Use

**Error:** `Address already in use`

**Solution:**
```bash
# Find process using port 5000
lsof -i :5000

# Kill process
kill -9 <PID>

# Or use different port
py app.py --port 5001
```

#### 2. Database Locked

**Error:** `database is locked`

**Solution:**
```bash
# Check for other processes
lsof grievance_system.db

# Close connections
# Restart application
```

#### 3. ML Models Not Loading

**Error:** `ML models not found`

**Solution:**
```bash
# Reinitialize models
py setup_ml_system.py

# Check models directory
ls -la models/
```

#### 4. Permission Denied

**Error:** `Permission denied`

**Solution:**
```bash
# Fix permissions
chmod 755 app.py
chmod 644 grievance_system.db
chmod -R 755 static/
```

#### 5. Module Not Found

**Error:** `ModuleNotFoundError: No module named 'flask'`

**Solution:**
```bash
# Activate virtual environment
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Reinstall requirements
pip install -r requirements.txt
```

### Debug Mode

Enable debug mode for development:
```python
# In app.py
if __name__ == '__main__':
    app.run(debug=True)
```

**Warning:** Never enable debug mode in production!

### Logs Location

- Application logs: `logs/grievance.log`
- System logs: `/var/log/syslog` (Linux)
- Nginx logs: `/var/log/nginx/`
- Gunicorn logs: Check systemd journal

```bash
# View application logs
tail -f logs/grievance.log

# View system logs
sudo journalctl -u grievance -f

# View Nginx logs
sudo tail -f /var/log/nginx/error.log
```

---

## Performance Optimization

### 1. Database Optimization

```sql
-- Create indexes
CREATE INDEX idx_complaints_user_id ON complaints(user_id);
CREATE INDEX idx_complaints_status ON complaints(status);
CREATE INDEX idx_complaints_created_at ON complaints(created_at);
```

### 2. Caching

Install Flask-Caching:
```bash
pip install Flask-Caching
```

Configure caching:
```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/dashboard')
@cache.cached(timeout=300)
def dashboard():
    # Cached for 5 minutes
    pass
```

### 3. Static File Optimization

```nginx
# In Nginx configuration
location /static {
    alias /var/www/grievance-system/static;
    expires 30d;
    add_header Cache-Control "public, immutable";
}
```

### 4. Gunicorn Workers

```bash
# Calculate optimal workers
# workers = (2 × CPU cores) + 1

# For 4 CPU cores
gunicorn --workers 9 --bind 0.0.0.0:8000 wsgi:app
```

---

## Maintenance

### Regular Tasks

**Daily:**
- Check application logs
- Monitor system resources
- Verify backups completed

**Weekly:**
- Review ML model performance
- Check for security updates
- Analyze complaint trends

**Monthly:**
- Update dependencies
- Review and archive old data
- Performance optimization
- Security audit

### Update Procedure

```bash
# 1. Backup current version
./backup.sh

# 2. Pull latest changes
git pull origin main

# 3. Update dependencies
pip install -r requirements.txt --upgrade

# 4. Run migrations
py update_database_schema.py

# 5. Restart application
sudo systemctl restart grievance

# 6. Verify deployment
curl http://localhost:8000
```

---

## Support & Documentation

### Documentation Files

- `README.md` - Project overview
- `DEPLOYMENT.md` - This file
- `TROUBLESHOOTING.md` - Common issues
- `ML_CLASSIFICATION_SYSTEM.md` - ML documentation
- `QUICK_REFERENCE.md` - Quick commands
- `NOTIFICATION_SYSTEM_GUIDE.md` - Notification features

### Getting Help

1. Check documentation files
2. Review logs for errors
3. Search GitHub issues
4. Contact support team

---

## Deployment Checklist

### Pre-Deployment

- [ ] Python 3.8+ installed
- [ ] All dependencies installed
- [ ] Database initialized
- [ ] ML models trained
- [ ] Default credentials changed
- [ ] Secret key configured
- [ ] Environment variables set
- [ ] Backup strategy implemented

### Deployment

- [ ] Application deployed
- [ ] Web server configured (Nginx)
- [ ] Process manager configured (Gunicorn/Systemd)
- [ ] SSL certificate installed
- [ ] Firewall configured
- [ ] Domain name configured
- [ ] DNS records updated

### Post-Deployment

- [ ] Application accessible
- [ ] Login working
- [ ] Complaint submission working
- [ ] ML classification working
- [ ] File uploads working
- [ ] Notifications working
- [ ] Monitoring configured
- [ ] Backups scheduled
- [ ] Documentation updated
- [ ] Team trained

---

## Quick Deployment Commands

### Development
```bash
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
py update_database_schema.py
py setup_ml_system.py
py app.py
```

### Production (Linux)
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python update_database_schema.py
python setup_ml_system.py
gunicorn --bind 0.0.0.0:8000 --workers 4 wsgi:app
```

---

## Conclusion

This deployment guide covers everything needed to deploy the Grievance Management System from development to production. Follow the steps carefully and refer to the troubleshooting section if you encounter issues.

**For additional help, refer to:**
- README.md for feature overview
- TROUBLESHOOTING.md for common issues
- ML_CLASSIFICATION_SYSTEM.md for ML details

---

**Document Version:** 1.0.0  
**Last Updated:** February 25, 2026  
**Maintained By:** Development Team  
**Status:** Production Ready ✅
