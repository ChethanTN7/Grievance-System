# 🤖 ML Classification System - Complete Guide

## Overview

The ML Classification System is an advanced upgrade to the Grievance Management System that replaces simple rule-based classification with a hybrid Machine Learning approach. The system learns from admin feedback and continuously improves its accuracy.

## 🌟 Key Features

### 1. Hybrid Classification Approach
- **ML-Based**: Uses scikit-learn's Naive Bayes classifier with TF-IDF vectorization
- **Rule-Based Fallback**: Maintains keyword-based classification for reliability
- **Confidence Scoring**: Provides confidence levels for each prediction
- **Intelligent Combination**: Automatically chooses the best method based on confidence

### 2. Admin Feedback & Learning
- **Review Interface**: Admins can review and correct classifications
- **Automatic Learning**: Model retrains every 10 feedback submissions
- **Feedback Logging**: All corrections are logged for analysis
- **Performance Tracking**: Real-time accuracy metrics

### 3. Smart Notifications
- **Real-Time Alerts**: Admins notified of new complaints
- **Low Confidence Warnings**: Highlights complaints needing review
- **Popup Interface**: Non-intrusive notification system
- **Mark as Read**: Track reviewed notifications

### 4. Comprehensive Analytics
- **Model Accuracy**: Track classification accuracy over time
- **Training Progress**: Monitor learning samples
- **Method Distribution**: See ML vs rule-based usage
- **Correction Statistics**: Analyze improvement areas

## 📋 System Architecture

### Components

```
┌─────────────────────────────────────────────────────────┐
│                   User Submits Complaint                 │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              Translation (if needed)                     │
│              Hindi/Kannada → English                     │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              ML Classifier (ml_classifier.py)            │
│  ┌──────────────────────────────────────────────────┐  │
│  │  1. ML Prediction (TF-IDF + Naive Bayes)        │  │
│  │  2. Rule-Based Prediction (Keywords)            │  │
│  │  3. Confidence Comparison                       │  │
│  │  4. Best Method Selection                       │  │
│  └──────────────────────────────────────────────────┘  │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│         Save to Database with ML Metadata               │
│  - Category, Priority, Department                       │
│  - Confidence Score                                     │
│  - Classification Method                                │
│  - Needs Review Flag                                    │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│         Create Admin Notification                        │
│  - New complaint alert                                  │
│  - Low confidence warning (if < 70%)                    │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│         Admin Reviews (if needed)                        │
│  - View complaint details                               │
│  - Correct classification                               │
│  - Provide feedback                                     │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│         ML Model Learning                                │
│  - Log feedback to training history                     │
│  - Retrain model (every 10 feedbacks)                   │
│  - Update model files                                   │
└─────────────────────────────────────────────────────────┘
```

### Database Schema

#### New Tables

**classification_feedback**
```sql
- id: Primary key
- complaint_id: Reference to complaint
- original_category: ML predicted category
- original_priority: ML predicted priority
- corrected_category: Admin corrected category
- corrected_priority: Admin corrected priority
- admin_id: Admin who provided feedback
- feedback_text: Optional explanation
- ml_confidence: Confidence at time of prediction
- created_at: Timestamp
```

**admin_notifications**
```sql
- id: Primary key
- complaint_id: Reference to complaint
- notification_type: Type of notification
- message: Notification message
- is_read: Read status (0/1)
- admin_id: Admin who read it
- created_at: Timestamp
- read_at: When marked as read
```

**ml_model_metrics**
```sql
- id: Primary key
- metric_type: Type of metric
- metric_value: Metric value
- total_predictions: Total predictions made
- correct_predictions: Correct predictions
- accuracy: Accuracy percentage
- recorded_at: Timestamp
```

#### Updated Columns in complaints table
- `ml_confidence`: Confidence score (0.0 - 1.0)
- `classification_method`: 'ml', 'rule', 'ml_low_conf'
- `needs_review`: Flag for low confidence (0/1)
- `reviewed_by`: Admin who reviewed
- `reviewed_at`: Review timestamp
- `original_category`: Original ML prediction
- `original_priority`: Original ML prediction

## 🚀 Installation & Setup

### Step 1: Install Dependencies

```bash
pip install scikit-learn==1.3.0 numpy==1.24.3
```

Or use the automated setup:

```bash
python setup_ml_system.py
```

### Step 2: Update Database Schema

```bash
python update_database_schema.py
```

This will:
- Add new columns to complaints table
- Create classification_feedback table
- Create admin_notifications table
- Create ml_model_metrics table

### Step 3: Initialize ML Models

The models are automatically initialized on first run with seed training data covering all 6 departments and 3 priority levels.

### Step 4: Run the Application

```bash
python app.py
```

## 📖 Usage Guide

### For Admins

#### 1. Access ML Review Dashboard

Navigate to: `http://localhost:5000/admin_ml_review`

Or click "ML Review" in the admin navigation menu.

#### 2. Review Notifications

When you login, a popup will show new complaints that need review:
- **Red badge**: Low confidence (< 50%)
- **Orange badge**: Medium confidence (50-70%)
- **Green badge**: High confidence (> 70%)

#### 3. Review Complaints

**Option A: Quick Review**
- Click "✓ Mark as Correct" if classification is accurate
- This confirms the ML prediction without changes

**Option B: Detailed Review**
- Click "🔍 Review & Correct" to open the review modal
- View complaint details and current classification
- Adjust category and/or priority if needed
- Add optional feedback explaining the correction
- Submit review

#### 4. Monitor ML Performance

The dashboard shows:
- **Model Accuracy**: Percentage of correct classifications
- **Training Samples**: Number of feedback samples collected
- **Reviewed Complaints**: Total admin reviews
- **Corrections Made**: Number of classification changes

### For Users

No changes to the user experience! Users submit complaints as before, but now benefit from:
- More accurate categorization
- Better priority assignment
- Faster routing to correct departments

## 🧠 ML Model Details

### Algorithm: Multinomial Naive Bayes

**Why Naive Bayes?**
- Fast training and prediction
- Works well with text data
- Handles small training sets effectively
- Probabilistic output (confidence scores)
- Low computational requirements

### Feature Extraction: TF-IDF

**Configuration:**
- Max features: 500 (category), 300 (priority)
- N-gram range: (1, 2) - unigrams and bigrams
- Lowercase conversion
- Stop words: Not removed (domain-specific terms important)

### Training Strategy

**Initial Training:**
- 30 seed samples covering all categories
- Balanced across departments and priorities
- Real-world complaint examples

**Continuous Learning:**
- Retrains every 10 admin feedbacks
- Accumulates all historical corrections
- Preserves training history in JSON format

**Model Persistence:**
- Saved to: `models/classifier_model.pkl`
- Includes both category and priority models
- Timestamp of last training

### Confidence Thresholds

- **High Confidence**: > 70% - Auto-accept
- **Medium Confidence**: 50-70% - Flag for review
- **Low Confidence**: < 50% - Requires review

### Hybrid Decision Logic

```python
if ml_confidence > 0.6:
    use ML prediction
elif rule_confidence > ml_confidence:
    use rule-based prediction
else:
    use ML prediction (flagged for review)
```

## 📊 Performance Metrics

### Accuracy Calculation

```
Accuracy = (Total Reviewed - Total Corrected) / Total Reviewed × 100%
```

### Expected Performance

**Initial (Seed Data Only):**
- Accuracy: 60-70%
- Confidence: Medium
- Review Rate: High

**After 50 Feedbacks:**
- Accuracy: 75-85%
- Confidence: High
- Review Rate: Medium

**After 200+ Feedbacks:**
- Accuracy: 85-95%
- Confidence: Very High
- Review Rate: Low

## 🔧 Configuration

### Adjusting Confidence Thresholds

Edit `ml_classifier.py`:

```python
# In classify_complaint method
if ml_cat_conf > 0.6:  # Change this threshold
    category = ml_category
```

### Changing Retrain Frequency

Edit `ml_classifier.py`:

```python
# In learn_from_feedback method
if len(history['samples']) % 10 == 0:  # Change 10 to desired frequency
    self._retrain_models(history['samples'])
```

### Adding New Categories

1. Update `ml_classifier.py`:
```python
self.categories = ['Water', 'Electricity', 'Road', 
                   'Sanitation', 'Transport', 'Safety', 'NewCategory']
```

2. Add keywords:
```python
self.category_keywords['NewCategory'] = [
    'keyword1', 'keyword2', ...
]
```

3. Add resolution days:
```python
self.resolution_days['NewCategory'] = {
    'High': 2, 'Medium': 5, 'Low': 10
}
```

## 🐛 Troubleshooting

### Issue: ML models not loading

**Solution:**
```bash
# Delete existing models and reinitialize
rm -rf models/
python setup_ml_system.py
```

### Issue: Low accuracy

**Causes:**
- Insufficient training data
- Imbalanced feedback across categories
- Poor quality feedback

**Solutions:**
- Review more complaints (aim for 50+ per category)
- Ensure balanced reviews across all departments
- Provide detailed feedback text

### Issue: scikit-learn import error

**Solution:**
```bash
pip install --upgrade scikit-learn numpy
```

The system will automatically fall back to rule-based classification if ML libraries are unavailable.

### Issue: Database errors

**Solution:**
```bash
# Backup database first
cp grievance_system.db grievance_system.db.backup

# Run schema update
python update_database_schema.py
```

## 📈 Best Practices

### For Admins

1. **Review Regularly**: Check notifications daily
2. **Provide Feedback**: Add explanations for corrections
3. **Be Consistent**: Use same criteria for similar complaints
4. **Monitor Accuracy**: Track improvement over time
5. **Balance Reviews**: Review complaints from all departments

### For System Maintenance

1. **Backup Models**: Regularly backup `models/` directory
2. **Monitor Performance**: Check accuracy metrics weekly
3. **Retrain Periodically**: Consider full retraining quarterly
4. **Update Keywords**: Add new keywords as patterns emerge
5. **Log Analysis**: Review feedback logs for insights

## 🔐 Security Considerations

1. **Access Control**: Only admins can access ML review interface
2. **Audit Trail**: All corrections are logged with admin ID
3. **Data Privacy**: Complaint text used only for classification
4. **Model Security**: Model files should be protected
5. **API Authentication**: All ML endpoints require admin session

## 🚀 Future Enhancements

### Planned Features

1. **Deep Learning Models**: BERT/Transformer-based classification
2. **Multi-label Classification**: Multiple categories per complaint
3. **Sentiment Analysis**: Detect urgency from tone
4. **Auto-categorization**: Suggest sub-categories
5. **Batch Review**: Review multiple complaints at once
6. **Export Reports**: Download classification reports
7. **A/B Testing**: Compare model versions
8. **Real-time Retraining**: Immediate model updates

### Integration Possibilities

1. **External APIs**: Google Cloud NLP, AWS Comprehend
2. **Chatbot Integration**: Use ML for chatbot responses
3. **Predictive Analytics**: Forecast complaint trends
4. **Anomaly Detection**: Identify unusual complaint patterns
5. **Recommendation System**: Suggest similar past resolutions

## 📞 Support

For issues or questions:
1. Check this documentation
2. Review code comments in `ml_classifier.py`
3. Check logs in `models/training_history.json`
4. Test with `python ml_classifier.py`

## 📄 License

This ML Classification System is part of the Grievance Management System and follows the same license terms.

---

**Built with ❤️ for smarter grievance management**

Last Updated: February 2026
Version: 1.0.0
