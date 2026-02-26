#!/bin/bash

# Grievance Management System - Automated Deployment Script
# For Ubuntu/Debian Linux

set -e  # Exit on error

echo "============================================================"
echo "  Grievance Management System - Deployment Script"
echo "============================================================"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}→ $1${NC}"
}

# Check if running as root
if [ "$EUID" -eq 0 ]; then 
    print_error "Please do not run as root. Run as regular user with sudo privileges."
    exit 1
fi

# Get deployment directory
read -p "Enter deployment directory [/var/www/grievance-system]: " DEPLOY_DIR
DEPLOY_DIR=${DEPLOY_DIR:-/var/www/grievance-system}

# Get domain name
read -p "Enter domain name (or press Enter to skip SSL): " DOMAIN_NAME

# Confirm deployment
echo ""
echo "Deployment Configuration:"
echo "  Directory: $DEPLOY_DIR"
echo "  Domain: ${DOMAIN_NAME:-Not configured}"
echo ""
read -p "Continue with deployment? (y/n): " -n 1 -r
echo ""
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    print_error "Deployment cancelled"
    exit 1
fi

echo ""
print_info "Starting deployment..."
echo ""

# Step 1: Update system
print_info "Updating system packages..."
sudo apt update && sudo apt upgrade -y
print_success "System updated"

# Step 2: Install dependencies
print_info "Installing system dependencies..."
sudo apt install -y python3 python3-pip python3-venv nginx
print_success "System dependencies installed"

# Step 3: Create deployment directory
print_info "Creating deployment directory..."
sudo mkdir -p $DEPLOY_DIR
sudo chown $USER:$USER $DEPLOY_DIR
print_success "Deployment directory created"

# Step 4: Copy application files
print_info "Copying application files..."
if [ -d "$(pwd)/app.py" ]; then
    cp -r . $DEPLOY_DIR/
else
    print_error "Application files not found in current directory"
    exit 1
fi
print_success "Application files copied"

# Step 5: Create virtual environment
print_info "Creating Python virtual environment..."
cd $DEPLOY_DIR
python3 -m venv venv
source venv/bin/activate
print_success "Virtual environment created"

# Step 6: Install Python dependencies
print_info "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
pip install gunicorn
print_success "Python dependencies installed"

# Step 7: Initialize database
print_info "Initializing database..."
python update_database_schema.py
print_success "Database initialized"

# Step 8: Initialize ML models
print_info "Initializing ML models..."
python setup_ml_system.py
print_success "ML models initialized"

# Step 9: Create systemd service
print_info "Creating systemd service..."
sudo tee /etc/systemd/system/grievance.service > /dev/null <<EOF
[Unit]
Description=Grievance Management System
After=network.target

[Service]
User=$USER
Group=$USER
WorkingDirectory=$DEPLOY_DIR
Environment="PATH=$DEPLOY_DIR/venv/bin"
ExecStart=$DEPLOY_DIR/venv/bin/gunicorn --bind 0.0.0.0:8000 --workers 4 wsgi:app

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl daemon-reload
sudo systemctl enable grievance
sudo systemctl start grievance
print_success "Systemd service created and started"

# Step 10: Configure Nginx
print_info "Configuring Nginx..."
sudo tee /etc/nginx/sites-available/grievance > /dev/null <<EOF
server {
    listen 80;
    server_name ${DOMAIN_NAME:-_};

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }

    location /static {
        alias $DEPLOY_DIR/static;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    client_max_body_size 16M;
}
EOF

sudo ln -sf /etc/nginx/sites-available/grievance /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
print_success "Nginx configured"

# Step 11: Configure firewall
print_info "Configuring firewall..."
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw --force enable
print_success "Firewall configured"

# Step 12: Setup SSL (if domain provided)
if [ ! -z "$DOMAIN_NAME" ]; then
    print_info "Setting up SSL certificate..."
    sudo apt install -y certbot python3-certbot-nginx
    sudo certbot --nginx -d $DOMAIN_NAME --non-interactive --agree-tos --register-unsafely-without-email
    print_success "SSL certificate installed"
fi

# Step 13: Create backup script
print_info "Creating backup script..."
sudo mkdir -p /var/backups/grievance
sudo tee /usr/local/bin/backup-grievance.sh > /dev/null <<'EOF'
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/var/backups/grievance"
APP_DIR="$DEPLOY_DIR"

mkdir -p $BACKUP_DIR
cp $APP_DIR/grievance_system.db $BACKUP_DIR/grievance_db_$DATE.db
cp -r $APP_DIR/models $BACKUP_DIR/models_$DATE

find $BACKUP_DIR -name "*.db" -mtime +30 -delete
find $BACKUP_DIR -name "models_*" -mtime +30 -exec rm -rf {} \;

echo "Backup completed: $DATE"
EOF

sudo chmod +x /usr/local/bin/backup-grievance.sh

# Schedule daily backup
(crontab -l 2>/dev/null; echo "0 2 * * * /usr/local/bin/backup-grievance.sh") | crontab -
print_success "Backup script created and scheduled"

# Step 14: Create logs directory
print_info "Creating logs directory..."
mkdir -p $DEPLOY_DIR/logs
print_success "Logs directory created"

# Deployment complete
echo ""
echo "============================================================"
echo "  Deployment Complete!"
echo "============================================================"
echo ""
print_success "Application deployed successfully"
echo ""
echo "Access Information:"
echo "  URL: http://${DOMAIN_NAME:-localhost}"
if [ ! -z "$DOMAIN_NAME" ]; then
    echo "  HTTPS: https://$DOMAIN_NAME"
fi
echo "  Admin Login: admin / admin123"
echo ""
echo "Important Next Steps:"
echo "  1. Change admin password immediately"
echo "  2. Update secret key in app.py"
echo "  3. Review security settings"
echo ""
echo "Useful Commands:"
echo "  Status: sudo systemctl status grievance"
echo "  Logs: sudo journalctl -u grievance -f"
echo "  Restart: sudo systemctl restart grievance"
echo "  Backup: /usr/local/bin/backup-grievance.sh"
echo ""
echo "Documentation:"
echo "  Full guide: $DEPLOY_DIR/DEPLOYMENT.md"
echo "  Quick start: $DEPLOY_DIR/DEPLOYMENT_QUICK_START.md"
echo ""
print_success "Deployment script completed successfully!"
echo ""
