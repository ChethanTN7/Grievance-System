# 🔧 Troubleshooting Guide

## Common Issues and Solutions

### Issue 1: "table complaints has no column named ml_confidence"

**Error Message:**
```
sqlite3.OperationalError: table complaints has no column named ml_confidence
```

**Cause:** The database schema hasn't been updated with the new ML columns.

**Solution:**
```bash
# Run the database migration script
py update_database_schema.py
```

This will add all the necessary ML-related columns to your database.

**What it does:**
- Adds `ml_confidence` column
- Adds `classification_method` column
- Adds `needs_review` column
- Adds `reviewed_by` column
- Adds `reviewed_at` column
- Adds `original_category` column
- Adds `original_priority` column
- Creates `classification_feedback` table
- Creates `admin_notifications` table
- Creates `ml_model_metrics` table

---

### Issue 2: Python command not found

**Error Message:**
```
Python was not found
```

**Solution:**
Try these commands in order:
```bash
# Try py (Windows Python Launcher)
py --version

# Try python3
python3 --version

# Try python
python --version
```

Use whichever command works for all subsequent commands.

**For Windows users:** Use `py` instead of `python`

---

### Issue 3: scikit-learn not installed

**Error Message:**
```
ModuleNotFoundError: No module named 'sklearn'
```

**Solution:**
```bash
# Install ML dependencies
py -m pip install scikit-learn==1.3.0 numpy==1.24.3

# Or install all dependencies
py -m pip install -r requirements.txt
```

---

### Issue 4: ML models not loading

**Error Message:**
```
Error loading models
```

**Solution:**
```bash
# Delete existing models and reinitialize
rmdir /s /q models
py setup_ml_system.py
```

Or manually:
```bash
# Remove models directory
Remove-Item -Recurse -Force models

# Run setup
py setup_ml_system.py
```

---

### Issue 5: Low ML accuracy

**Symptoms:**
- Many incorrect classifications
- Low confidence scores
- Frequent review requests

**Solutions:**

1. **Review more complaints** (aim for 50+ per category)
   - Login as admin
   - Visit `/admin_ml_review`
   - Review and correct classifications

2. **Be consistent** in your corrections
   - Use same criteria for similar complaints
   - Add feedback text explaining why

3. **Balance reviews** across all departments
   - Don't focus on just one category
   - Review various priority levels

4. **Check training data**
   ```bash
   # View training history
   type models\training_history.json
   ```

---

### Issue 6: Database locked error

**Error Message:**
```
sqlite3.OperationalError: database is locked
```

**Cause:** Another process is accessing the database.

**Solution:**
1. Close all other instances of the application
2. Close any database browser tools
3. Restart the application

**Prevention:**
- Don't open the database file in multiple programs
- Use only one Flask instance at a time

---

### Issue 7: Port already in use

**Error Message:**
```
OSError: [Errno 98] Address already in use
```

**Solution:**

**Windows:**
```bash
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (replace PID with actual process ID)
taskkill /PID <PID> /F
```

**Or use a different port:**
```python
# In app.py, change the last line to:
app.run(debug=True, port=5001)
```

---

### Issue 8: Translation not working

**Symptoms:**
- Hindi/Kannada text not translating
- Wrong department assignment for non-English complaints

**Solution:**

1. **Test translation:**
   - Visit `/test_translation`
   - Submit text in Hindi/Kannada
   - Verify translation output

2. **Check language detection:**
   ```python
   # In translator.py, the detect_language function
   # should identify the script correctly
   ```

3. **Update translation dictionary:**
   - Add missing words to `translator.py`
   - In `kannada_translations` or `hindi_translations`

---

### Issue 9: Admin notifications not showing

**Symptoms:**
- No popup on admin login
- Notifications not appearing

**Solution:**

1. **Check if notifications exist:**
   ```sql
   -- Open database and run:
   SELECT * FROM admin_notifications WHERE is_read = 0;
   ```

2. **Clear browser cache:**
   - Press Ctrl+Shift+Delete
   - Clear cached images and files
   - Reload the page

3. **Check JavaScript console:**
   - Press F12 in browser
   - Look for JavaScript errors
   - Fix any reported issues

---

### Issue 10: Charts not displaying

**Symptoms:**
- Admin dashboard shows no charts
- Blank chart areas

**Solution:**

1. **Check Chart.js is loaded:**
   - View page source
   - Verify Chart.js CDN link is present

2. **Check data:**
   - Ensure there are complaints in the database
   - Submit test complaints if needed

3. **Check browser console:**
   - Press F12
   - Look for JavaScript errors

---

## Quick Fixes

### Reset Everything

If you want to start fresh:

```bash
# Backup current database
copy grievance_system.db grievance_system.db.backup

# Delete database
del grievance_system.db

# Delete models
rmdir /s /q models

# Run setup
py setup_ml_system.py

# Start application
py app.py
```

### Verify Installation

Check if everything is installed correctly:

```bash
# Check Python version
py --version

# Check Flask
py -c "import flask; print(flask.__version__)"

# Check scikit-learn
py -c "import sklearn; print(sklearn.__version__)"

# Check numpy
py -c "import numpy; print(numpy.__version__)"
```

### Test ML Classifier

Test the ML classifier independently:

```bash
py ml_classifier.py
```

This will run test classifications and show results.

---

## Getting Help

If you're still having issues:

1. **Check the logs:**
   - Look at the Flask console output
   - Check for error messages

2. **Review documentation:**
   - README.md - Main documentation
   - ML_CLASSIFICATION_SYSTEM.md - ML details
   - QUICK_START_ML.md - Setup guide

3. **Test with demo accounts:**
   - Admin: admin / admin123
   - Officer: water_officer / officer123

4. **Check database:**
   ```bash
   # Open SQLite database
   py -c "import sqlite3; conn = sqlite3.connect('grievance_system.db'); print('Tables:', [t[0] for t in conn.execute('SELECT name FROM sqlite_master WHERE type=\"table\"').fetchall()])"
   ```

---

## Prevention Tips

### Before Starting

1. **Always run setup first:**
   ```bash
   py setup_ml_system.py
   ```

2. **Verify dependencies:**
   ```bash
   py -m pip install -r requirements.txt
   ```

3. **Check database schema:**
   ```bash
   py update_database_schema.py
   ```

### During Development

1. **Use only one Flask instance**
2. **Don't edit database while app is running**
3. **Backup database regularly**
4. **Test changes with demo accounts**

### For Production

1. **Change secret key in app.py**
2. **Use production database (PostgreSQL/MySQL)**
3. **Set up proper logging**
4. **Use production WSGI server (Gunicorn)**
5. **Configure HTTPS**
6. **Set up monitoring**

---

## Error Reference

| Error | Cause | Solution |
|-------|-------|----------|
| No column named ml_confidence | Database not updated | Run update_database_schema.py |
| Module not found | Missing dependencies | pip install -r requirements.txt |
| Database locked | Multiple access | Close other instances |
| Port in use | Another process | Kill process or use different port |
| Models not loading | Corrupted models | Delete models/ and reinitialize |
| Low accuracy | Insufficient training | Review more complaints |
| Translation fails | Missing dictionary | Update translator.py |
| Charts not showing | No data or JS error | Check console and data |

---

## Contact & Support

For additional help:
- Check README.md for complete documentation
- Review code comments in source files
- Test with demo accounts
- Check GitHub issues (if applicable)

---

**Last Updated:** February 25, 2026
**Version:** 2.0.0
