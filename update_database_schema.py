#!/usr/bin/env python3
"""
Database schema update script for ML classifier and admin review system
"""

import sqlite3
from datetime import datetime

def update_database_schema():
    """Add new tables and columns for ML classifier and admin review"""
    
    conn = sqlite3.connect('grievance_system.db')
    cursor = conn.cursor()
    
    print("Updating database schema...")
    
    # 1. Add new columns to complaints table
    try:
        cursor.execute('''
            ALTER TABLE complaints ADD COLUMN ml_confidence REAL DEFAULT 0.0
        ''')
        print("✓ Added ml_confidence column")
    except sqlite3.OperationalError:
        print("  ml_confidence column already exists")
    
    try:
        cursor.execute('''
            ALTER TABLE complaints ADD COLUMN classification_method TEXT DEFAULT 'rule'
        ''')
        print("✓ Added classification_method column")
    except sqlite3.OperationalError:
        print("  classification_method column already exists")
    
    try:
        cursor.execute('''
            ALTER TABLE complaints ADD COLUMN needs_review INTEGER DEFAULT 0
        ''')
        print("✓ Added needs_review column")
    except sqlite3.OperationalError:
        print("  needs_review column already exists")
    
    try:
        cursor.execute('''
            ALTER TABLE complaints ADD COLUMN reviewed_by INTEGER
        ''')
        print("✓ Added reviewed_by column")
    except sqlite3.OperationalError:
        print("  reviewed_by column already exists")
    
    try:
        cursor.execute('''
            ALTER TABLE complaints ADD COLUMN reviewed_at TIMESTAMP
        ''')
        print("✓ Added reviewed_at column")
    except sqlite3.OperationalError:
        print("  reviewed_at column already exists")
    
    try:
        cursor.execute('''
            ALTER TABLE complaints ADD COLUMN original_category TEXT
        ''')
        print("✓ Added original_category column")
    except sqlite3.OperationalError:
        print("  original_category column already exists")
    
    try:
        cursor.execute('''
            ALTER TABLE complaints ADD COLUMN original_priority TEXT
        ''')
        print("✓ Added original_priority column")
    except sqlite3.OperationalError:
        print("  original_priority column already exists")
    
    # 2. Create classification_feedback table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS classification_feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            complaint_id TEXT NOT NULL,
            original_category TEXT NOT NULL,
            original_priority TEXT NOT NULL,
            corrected_category TEXT NOT NULL,
            corrected_priority TEXT NOT NULL,
            admin_id INTEGER NOT NULL,
            feedback_text TEXT,
            ml_confidence REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (admin_id) REFERENCES users (id)
        )
    ''')
    print("✓ Created classification_feedback table")
    
    # 3. Create admin_notifications table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS admin_notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            complaint_id TEXT NOT NULL,
            notification_type TEXT NOT NULL,
            message TEXT NOT NULL,
            is_read INTEGER DEFAULT 0,
            admin_id INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            read_at TIMESTAMP,
            FOREIGN KEY (admin_id) REFERENCES users (id)
        )
    ''')
    print("✓ Created admin_notifications table")
    
    # 4. Create ml_model_metrics table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ml_model_metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            metric_type TEXT NOT NULL,
            metric_value REAL NOT NULL,
            total_predictions INTEGER DEFAULT 0,
            correct_predictions INTEGER DEFAULT 0,
            accuracy REAL DEFAULT 0.0,
            recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    print("✓ Created ml_model_metrics table")
    
    # 5. Update existing complaints to have default values
    cursor.execute('''
        UPDATE complaints 
        SET ml_confidence = 0.5,
            classification_method = 'rule',
            needs_review = 0
        WHERE ml_confidence IS NULL OR ml_confidence = 0.0
    ''')
    print("✓ Updated existing complaints with default values")
    
    conn.commit()
    conn.close()
    
    print("\n✅ Database schema updated successfully!")
    print("\nNew features added:")
    print("  - ML confidence tracking")
    print("  - Classification method tracking")
    print("  - Admin review system")
    print("  - Classification feedback logging")
    print("  - Admin notifications")
    print("  - ML model metrics")

if __name__ == "__main__":
    update_database_schema()
