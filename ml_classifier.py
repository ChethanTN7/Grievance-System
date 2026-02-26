#!/usr/bin/env python3
"""
Machine Learning Classifier for Grievance Management System
Combines ML model with rule-based fallback and admin feedback learning
"""

import re
import pickle
import os
import sqlite3
from typing import Dict, List, Tuple
from datetime import datetime
import json

# Try to import ML libraries, fallback to rule-based if not available
try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.naive_bayes import MultinomialNB
    from sklearn.pipeline import Pipeline
    import numpy as np
    ML_AVAILABLE = True
except ImportError:
    ML_AVAILABLE = False
    print("Warning: scikit-learn not available. Using rule-based classification only.")


class MLGrievanceClassifier:
    """
    Hybrid ML + Rule-based classifier with admin feedback learning
    """
    
    def __init__(self, model_path='models/classifier_model.pkl'):
        self.model_path = model_path
        self.model_dir = os.path.dirname(model_path)
        
        # Ensure model directory exists
        os.makedirs(self.model_dir, exist_ok=True)
        
        # Categories and departments
        self.categories = ['Water', 'Electricity', 'Road', 'Sanitation', 'Transport', 'Safety']
        self.priorities = ['High', 'Medium', 'Low']
        
        # Department mapping
        self.department_mapping = {
            'Water': 'Water',
            'Electricity': 'Electricity',
            'Road': 'Road',
            'Sanitation': 'Sanitation',
            'Transport': 'Transport',
            'Safety': 'Safety'
        }
        
        # Rule-based keywords (fallback and feature enhancement)
        self.category_keywords = {
            'Water': [
                'water', 'tap', 'pipe', 'leak', 'drainage', 'sewage', 'plumbing',
                'water supply', 'no water', 'dirty water', 'contaminated',
                'water pressure', 'burst pipe', 'water shortage', 'borewell'
            ],
            'Electricity': [
                'electricity', 'power', 'light', 'electric', 'transformer',
                'power cut', 'no electricity', 'blackout', 'voltage',
                'electric pole', 'wire', 'meter', 'bill', 'connection', 'fuse'
            ],
            'Road': [
                'road', 'street', 'pothole', 'traffic', 'signal', 'crossing',
                'footpath', 'sidewalk', 'bridge', 'highway', 'construction',
                'repair', 'maintenance', 'damaged road', 'bad condition', 'jam'
            ],
            'Sanitation': [
                'garbage', 'waste', 'trash', 'cleaning', 'sanitation',
                'dustbin', 'collection', 'dirty', 'hygiene', 'toilet',
                'public toilet', 'waste management', 'litter', 'drain'
            ],
            'Transport': [
                'bus', 'transport', 'vehicle', 'auto', 'taxi', 'metro',
                'train', 'station', 'route', 'schedule', 'fare',
                'public transport', 'rickshaw', 'parking', 'driver'
            ],
            'Safety': [
                'safety', 'security', 'crime', 'theft', 'robbery', 'violence',
                'harassment', 'police', 'emergency', 'accident', 'fire',
                'dangerous', 'unsafe', 'protection', 'street light'
            ]
        }
        
        # Priority keywords
        self.priority_keywords = {
            'High': [
                'urgent', 'emergency', 'immediate', 'critical', 'serious',
                'dangerous', 'life threatening', 'accident', 'fire',
                'burst', 'flood', 'no water', 'no electricity', 'theft',
                'crime', 'robbery', 'violence', 'need security', 'asap'
            ],
            'Medium': [
                'problem', 'issue', 'concern', 'complaint', 'repair',
                'maintenance', 'fix', 'broken', 'damaged', 'not working',
                'collection', 'garbage', 'need attention'
            ],
            'Low': [
                'request', 'suggestion', 'improvement', 'minor', 'small',
                'regularly', 'schedule', 'please', 'kindly'
            ]
        }
        
        # Resolution days
        self.resolution_days = {
            'Water': {'High': 1, 'Medium': 3, 'Low': 7},
            'Electricity': {'High': 1, 'Medium': 2, 'Low': 5},
            'Road': {'High': 3, 'Medium': 7, 'Low': 15},
            'Sanitation': {'High': 1, 'Medium': 2, 'Low': 5},
            'Transport': {'High': 2, 'Medium': 5, 'Low': 10},
            'Safety': {'High': 1, 'Medium': 1, 'Low': 3}
        }
        
        # ML models
        self.category_model = None
        self.priority_model = None
        
        # Load or initialize models
        if ML_AVAILABLE:
            self.load_or_initialize_models()
    
    def preprocess_text(self, text: str) -> str:
        """Clean and preprocess complaint text"""
        if not text:
            return ""
        
        text = text.lower().strip()
        text = re.sub(r'\s+', ' ', text)
        return text
    
    def rule_based_category(self, text: str) -> Tuple[str, float]:
        """Rule-based category prediction with confidence score"""
        scores = {}
        text_words = set(text.split())
        
        for category, keywords in self.category_keywords.items():
            score = 0
            for keyword in keywords:
                if keyword in text:
                    score += 2
                else:
                    keyword_words = set(keyword.split())
                    matches = len(keyword_words.intersection(text_words))
                    if matches > 0:
                        score += matches / len(keyword_words)
            scores[category] = score
        
        if not any(scores.values()):
            return 'Road', 0.3  # Default with low confidence
        
        max_category = max(scores, key=scores.get)
        max_score = scores[max_category]
        total_score = sum(scores.values())
        
        confidence = max_score / total_score if total_score > 0 else 0.3
        return max_category, min(confidence, 0.95)
    
    def rule_based_priority(self, text: str) -> Tuple[str, float]:
        """Rule-based priority prediction with confidence score"""
        text_lower = text.lower()
        
        # Check for high priority keywords
        high_matches = sum(1 for kw in self.priority_keywords['High'] if kw in text_lower)
        if high_matches > 0:
            return 'High', min(0.7 + (high_matches * 0.1), 0.95)
        
        # Check for medium priority keywords
        medium_matches = sum(1 for kw in self.priority_keywords['Medium'] if kw in text_lower)
        if medium_matches > 0:
            return 'Medium', min(0.6 + (medium_matches * 0.1), 0.9)
        
        return 'Low', 0.5
    
    def load_or_initialize_models(self):
        """Load existing models or initialize new ones"""
        if not ML_AVAILABLE:
            return
        
        try:
            if os.path.exists(self.model_path):
                with open(self.model_path, 'rb') as f:
                    models = pickle.load(f)
                    self.category_model = models.get('category')
                    self.priority_model = models.get('priority')
                print(f"✓ ML models loaded from {self.model_path}")
            else:
                self._initialize_new_models()
        except Exception as e:
            print(f"Error loading models: {e}")
            self._initialize_new_models()
    
    def _initialize_new_models(self):
        """Initialize new ML models with default training data"""
        if not ML_AVAILABLE:
            return
        
        # Create pipelines
        self.category_model = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=500, ngram_range=(1, 2))),
            ('clf', MultinomialNB(alpha=0.1))
        ])
        
        self.priority_model = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=300, ngram_range=(1, 2))),
            ('clf', MultinomialNB(alpha=0.1))
        ])
        
        # Train with seed data
        self._train_with_seed_data()
        print("✓ New ML models initialized with seed data")
    
    def _train_with_seed_data(self):
        """Train models with initial seed data"""
        # Seed training data
        seed_data = [
            # Water
            ("no water supply in our area", "Water", "High"),
            ("water pipe is leaking", "Water", "Medium"),
            ("dirty water coming from tap", "Water", "High"),
            ("water pressure is very low", "Water", "Medium"),
            ("request for new water connection", "Water", "Low"),
            
            # Electricity
            ("power cut for 3 hours", "Electricity", "High"),
            ("electricity meter not working", "Electricity", "Medium"),
            ("street light not working", "Electricity", "Medium"),
            ("high electricity bill issue", "Electricity", "Low"),
            ("transformer making noise", "Electricity", "High"),
            
            # Road
            ("big pothole on main road", "Road", "High"),
            ("traffic signal not working", "Road", "High"),
            ("road needs repair", "Road", "Medium"),
            ("footpath is damaged", "Road", "Low"),
            ("traffic jam every day", "Road", "Medium"),
            
            # Sanitation
            ("garbage not collected for days", "Sanitation", "High"),
            ("dustbin is overflowing", "Sanitation", "Medium"),
            ("public toilet is dirty", "Sanitation", "Medium"),
            ("need more dustbins", "Sanitation", "Low"),
            ("drain is blocked", "Sanitation", "High"),
            
            # Transport
            ("bus not coming on time", "Transport", "Medium"),
            ("auto driver charging extra", "Transport", "Low"),
            ("bus stop needs shelter", "Transport", "Low"),
            ("no parking space", "Transport", "Medium"),
            ("bus route change needed", "Transport", "Low"),
            
            # Safety
            ("theft in our area", "Safety", "High"),
            ("street light not working", "Safety", "High"),
            ("accident prone area", "Safety", "High"),
            ("need police patrolling", "Safety", "Medium"),
            ("stray dogs problem", "Safety", "Medium"),
        ]
        
        texts = [item[0] for item in seed_data]
        categories = [item[1] for item in seed_data]
        priorities = [item[2] for item in seed_data]
        
        # Train models
        self.category_model.fit(texts, categories)
        self.priority_model.fit(texts, priorities)
        
        # Save models
        self.save_models()
    
    def ml_predict_category(self, text: str) -> Tuple[str, float]:
        """ML-based category prediction with confidence"""
        if not ML_AVAILABLE or self.category_model is None:
            return self.rule_based_category(text)
        
        try:
            # Get prediction and probabilities
            prediction = self.category_model.predict([text])[0]
            probabilities = self.category_model.predict_proba([text])[0]
            confidence = max(probabilities)
            
            return prediction, confidence
        except Exception as e:
            print(f"ML prediction error: {e}")
            return self.rule_based_category(text)
    
    def ml_predict_priority(self, text: str) -> Tuple[str, float]:
        """ML-based priority prediction with confidence"""
        if not ML_AVAILABLE or self.priority_model is None:
            return self.rule_based_priority(text)
        
        try:
            prediction = self.priority_model.predict([text])[0]
            probabilities = self.priority_model.predict_proba([text])[0]
            confidence = max(probabilities)
            
            return prediction, confidence
        except Exception as e:
            print(f"ML prediction error: {e}")
            return self.rule_based_priority(text)
    
    def classify_complaint(self, complaint_text: str, use_ml: bool = True) -> Dict:
        """
        Main classification function combining ML and rule-based approaches
        """
        if not complaint_text or not complaint_text.strip():
            return {
                'category': 'Road',
                'department': 'Road',
                'priority': 'Low',
                'estimated_days': 7,
                'confidence': 0.3,
                'method': 'default'
            }
        
        processed_text = self.preprocess_text(complaint_text)
        
        # Get predictions from both methods
        if use_ml and ML_AVAILABLE:
            ml_category, ml_cat_conf = self.ml_predict_category(processed_text)
            ml_priority, ml_pri_conf = self.ml_predict_priority(processed_text)
            
            rule_category, rule_cat_conf = self.rule_based_category(processed_text)
            rule_priority, rule_pri_conf = self.rule_based_priority(processed_text)
            
            # Combine predictions (weighted average favoring ML if confident)
            if ml_cat_conf > 0.6:
                category = ml_category
                cat_confidence = ml_cat_conf
                method = 'ml'
            elif rule_cat_conf > ml_cat_conf:
                category = rule_category
                cat_confidence = rule_cat_conf
                method = 'rule'
            else:
                category = ml_category
                cat_confidence = ml_cat_conf
                method = 'ml_low_conf'
            
            if ml_pri_conf > 0.6:
                priority = ml_priority
                pri_confidence = ml_pri_conf
            elif rule_pri_conf > ml_pri_conf:
                priority = rule_priority
                pri_confidence = rule_pri_conf
            else:
                priority = ml_priority
                pri_confidence = ml_pri_conf
            
            overall_confidence = (cat_confidence + pri_confidence) / 2
        else:
            # Fallback to rule-based only
            category, cat_confidence = self.rule_based_category(processed_text)
            priority, pri_confidence = self.rule_based_priority(processed_text)
            overall_confidence = (cat_confidence + pri_confidence) / 2
            method = 'rule'
        
        department = self.department_mapping[category]
        estimated_days = self.resolution_days[category][priority]
        
        return {
            'category': category,
            'department': department,
            'priority': priority,
            'estimated_days': estimated_days,
            'confidence': round(overall_confidence, 2),
            'method': method,
            'needs_review': overall_confidence < 0.7
        }
    
    def learn_from_feedback(self, complaint_text: str, correct_category: str, 
                           correct_priority: str, admin_id: int):
        """
        Learn from admin feedback and retrain models
        """
        if not ML_AVAILABLE:
            print("ML not available, cannot learn from feedback")
            return False
        
        try:
            # Load training history
            history_file = os.path.join(self.model_dir, 'training_history.json')
            if os.path.exists(history_file):
                with open(history_file, 'r') as f:
                    history = json.load(f)
            else:
                history = {'samples': []}
            
            # Add new training sample
            history['samples'].append({
                'text': complaint_text,
                'category': correct_category,
                'priority': correct_priority,
                'admin_id': admin_id,
                'timestamp': datetime.now().isoformat()
            })
            
            # Save updated history
            with open(history_file, 'w') as f:
                json.dump(history, f, indent=2)
            
            # Retrain if we have enough new samples (every 10 feedbacks)
            if len(history['samples']) % 10 == 0:
                self._retrain_models(history['samples'])
                print(f"✓ Models retrained with {len(history['samples'])} samples")
            
            return True
        except Exception as e:
            print(f"Error learning from feedback: {e}")
            return False
    
    def _retrain_models(self, training_samples: List[Dict]):
        """Retrain models with accumulated training data"""
        if not ML_AVAILABLE or not training_samples:
            return
        
        texts = [sample['text'] for sample in training_samples]
        categories = [sample['category'] for sample in training_samples]
        priorities = [sample['priority'] for sample in training_samples]
        
        # Retrain models
        self.category_model.fit(texts, categories)
        self.priority_model.fit(texts, priorities)
        
        # Save updated models
        self.save_models()
    
    def save_models(self):
        """Save trained models to disk"""
        if not ML_AVAILABLE:
            return
        
        try:
            models = {
                'category': self.category_model,
                'priority': self.priority_model,
                'timestamp': datetime.now().isoformat()
            }
            
            with open(self.model_path, 'wb') as f:
                pickle.dump(models, f)
            
            print(f"✓ Models saved to {self.model_path}")
        except Exception as e:
            print(f"Error saving models: {e}")
    
    def get_model_stats(self) -> Dict:
        """Get statistics about the ML models"""
        stats = {
            'ml_available': ML_AVAILABLE,
            'models_loaded': self.category_model is not None,
            'categories': self.categories,
            'priorities': self.priorities
        }
        
        # Get training history stats
        history_file = os.path.join(self.model_dir, 'training_history.json')
        if os.path.exists(history_file):
            with open(history_file, 'r') as f:
                history = json.load(f)
                stats['training_samples'] = len(history.get('samples', []))
        else:
            stats['training_samples'] = 0
        
        return stats


# Global classifier instance
ml_classifier = MLGrievanceClassifier()


if __name__ == "__main__":
    # Test the classifier
    classifier = MLGrievanceClassifier()
    
    test_complaints = [
        "There is no water supply in our area for the past 3 days. This is urgent!",
        "The road has big potholes and needs immediate repair",
        "Electricity meter is not working properly",
        "Garbage is not being collected from our street",
        "Bus service is very irregular on this route",
        "There was a theft in our neighborhood last night"
    ]
    
    print("\n" + "="*60)
    print("Testing ML Grievance Classifier")
    print("="*60)
    
    for complaint in test_complaints:
        result = classifier.classify_complaint(complaint)
        print(f"\nComplaint: {complaint}")
        print(f"Category: {result['category']} (Confidence: {result['confidence']})")
        print(f"Department: {result['department']}")
        print(f"Priority: {result['priority']}")
        print(f"Estimated Days: {result['estimated_days']}")
        print(f"Method: {result['method']}")
        print(f"Needs Review: {result['needs_review']}")
        print("-" * 60)
