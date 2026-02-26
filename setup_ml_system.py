#!/usr/bin/env python3
"""
Setup script for ML Classification System
Installs dependencies, updates database, and initializes ML models
"""

import subprocess
import sys
import os

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")

def install_dependencies():
    """Install required Python packages"""
    print_header("Installing Dependencies")
    
    try:
        print("Installing scikit-learn and numpy...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", 
                             "scikit-learn==1.3.0", "numpy==1.24.3"])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error installing dependencies: {e}")
        print("\nPlease install manually:")
        print("  pip install scikit-learn==1.3.0 numpy==1.24.3")
        return False

def update_database():
    """Update database schema"""
    print_header("Updating Database Schema")
    
    try:
        import update_database_schema
        update_database_schema.update_database_schema()
        return True
    except Exception as e:
        print(f"✗ Error updating database: {e}")
        return False

def initialize_ml_models():
    """Initialize ML models"""
    print_header("Initializing ML Models")
    
    try:
        from ml_classifier import ml_classifier
        
        print("ML Classifier initialized successfully")
        stats = ml_classifier.get_model_stats()
        
        print(f"\nML System Status:")
        print(f"  - ML Available: {stats['ml_available']}")
        print(f"  - Models Loaded: {stats['models_loaded']}")
        print(f"  - Categories: {', '.join(stats['categories'])}")
        print(f"  - Training Samples: {stats['training_samples']}")
        
        return True
    except Exception as e:
        print(f"✗ Error initializing ML models: {e}")
        return False

def test_classification():
    """Test the ML classifier"""
    print_header("Testing ML Classifier")
    
    try:
        from ml_classifier import ml_classifier
        
        test_complaints = [
            "There is no water supply in our area for 3 days. Very urgent!",
            "Road has big potholes, needs immediate repair",
            "Garbage not collected for a week"
        ]
        
        print("Running test classifications...\n")
        
        for complaint in test_complaints:
            result = ml_classifier.classify_complaint(complaint)
            print(f"Text: {complaint[:50]}...")
            print(f"  → Category: {result['category']}")
            print(f"  → Priority: {result['priority']}")
            print(f"  → Confidence: {result['confidence']:.0%}")
            print(f"  → Method: {result['method']}")
            print()
        
        print("✓ Classification tests completed successfully")
        return True
    except Exception as e:
        print(f"✗ Error testing classifier: {e}")
        return False

def main():
    """Main setup function"""
    print("\n" + "="*60)
    print("  ML CLASSIFICATION SYSTEM SETUP")
    print("  Grievance Management System")
    print("="*60)
    
    steps = [
        ("Installing Dependencies", install_dependencies),
        ("Updating Database", update_database),
        ("Initializing ML Models", initialize_ml_models),
        ("Testing Classification", test_classification)
    ]
    
    results = []
    
    for step_name, step_func in steps:
        try:
            success = step_func()
            results.append((step_name, success))
        except Exception as e:
            print(f"\n✗ Unexpected error in {step_name}: {e}")
            results.append((step_name, False))
    
    # Print summary
    print_header("Setup Summary")
    
    all_success = True
    for step_name, success in results:
        status = "✓ SUCCESS" if success else "✗ FAILED"
        print(f"{status:12} - {step_name}")
        if not success:
            all_success = False
    
    print("\n" + "="*60)
    
    if all_success:
        print("\n🎉 ML Classification System setup completed successfully!")
        print("\nNext steps:")
        print("  1. Run the application: python app.py")
        print("  2. Login as admin (admin / admin123)")
        print("  3. Visit /admin_ml_review to review classifications")
        print("  4. Submit complaints to train the model")
        print("\nFeatures enabled:")
        print("  ✓ ML-based complaint classification")
        print("  ✓ Admin review and feedback system")
        print("  ✓ Automatic model learning from corrections")
        print("  ✓ Real-time notifications for new complaints")
        print("  ✓ Confidence-based review recommendations")
    else:
        print("\n⚠️  Setup completed with some errors")
        print("Please review the errors above and fix them manually")
        print("\nYou can still run the system with rule-based classification")
    
    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()
