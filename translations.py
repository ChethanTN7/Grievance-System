#!/usr/bin/env python3
"""
Multilingual translations for the Grievance Management System
Supports English, Hindi, and Kannada
"""

TRANSLATIONS = {
    'en': {
        # Navigation
        'grievance_system': 'Grievance System',
        'welcome': 'Welcome',
        'dashboard': 'Dashboard',
        'submit_complaint': 'Submit Complaint',
        'officer_dashboard': 'Officer Dashboard',
        'admin_dashboard': 'Admin Dashboard',
        'logout': 'Logout',
        'login': 'Login',
        'register': 'Register',
        
        # Home Page
        'hero_title': 'AI-Powered Grievance Management System',
        'hero_subtitle': 'Submit complaints, track progress, and get resolutions with our intelligent system',
        'get_started': 'Get Started',
        'learn_more': 'Learn More',
        
        # Features
        'features_title': 'Key Features',
        'ai_classification': 'AI Classification',
        'ai_classification_desc': 'Automatic complaint categorization and priority assignment',
        'real_time_tracking': 'Real-Time Tracking',
        'real_time_tracking_desc': 'Track your complaint status with unique IDs',
        'role_based_access': 'Role-Based Access',
        'role_based_access_desc': 'Different interfaces for citizens, officers, and admins',
        
        # Categories
        'categories_title': 'Complaint Categories',
        'water': 'Water',
        'electricity': 'Electricity',
        'road': 'Road',
        'sanitation': 'Sanitation',
        'transport': 'Transport',
        'safety': 'Safety',
        
        # Forms
        'username': 'Username',
        'email': 'Email',
        'password': 'Password',
        'complaint_text': 'Complaint Description',
        'location': 'Location',
        'image': 'Upload Image (Optional)',
        'submit': 'Submit',
        'cancel': 'Cancel',
        
        # Status
        'pending': 'Pending',
        'processing': 'Processing',
        'resolved': 'Resolved',
        'status': 'Status',
        'priority': 'Priority',
        'high': 'High',
        'medium': 'Medium',
        'low': 'Low',
        
        # Dashboard
        'my_complaints': 'My Complaints',
        'total_complaints': 'Total Complaints',
        'complaint_id': 'Complaint ID',
        'category': 'Category',
        'department': 'Department',
        'created': 'Created',
        'description': 'Description',
        'estimated_resolution': 'Estimated Resolution',
        'days': 'days',
        'submitted': 'Submitted',
        'updated': 'Updated',
        
        # Messages
        'no_complaints_yet': 'No Complaints Yet',
        'no_complaints_desc': "You haven't submitted any complaints yet.",
        'submit_first_complaint': 'Submit Your First Complaint',
        'complaint_submitted': 'Complaint submitted successfully!',
        'login_required': 'Please login to continue',
        'invalid_credentials': 'Invalid username or password',
        'registration_successful': 'Registration successful! Please login.',
        
        # Footer
        'footer_text': 'Grievance Management System. All rights reserved.',
        
        # Additional translations
        'in_progress': 'In Progress',
        'view_image': 'View Image',
        'update_status': 'Update Status',
        'new_status': 'New Status',
        'remarks': 'Remarks',
        'add_comments': 'Add any comments or updates about this complaint...',
        'system_statistics': 'System Statistics',
        'complaints_by_department': 'Complaints by Department',
        'department_officers': 'Department Officers',
        'all_complaints': 'All Complaints',
        'user': 'User',
        'joined': 'Joined',
        'no_complaints_system': 'No complaints have been submitted to the system yet.',
        
        # Language
        'language': 'Language',
        'english': 'English',
        'hindi': 'हिंदी',
        'kannada': 'ಕನ್ನಡ',
        
        # Chatbot translations
        'ai_assistant': 'AI Assistant',
        'chatbot_description': 'Ask me anything about the grievance system',
        'chatbot_welcome': 'Hello! I\'m your AI assistant for the Grievance Management System. I can help you with filing complaints, checking status, understanding departments, and more. How can I assist you today?',
        'clear_chat': 'Clear Chat',
        'just_now': 'Just now',
        'quick_questions': 'Quick Questions',
        'type_your_question': 'Type your question here...',
        'chatbot_multilingual_support': 'Supports English, Hindi, and Kannada',
        'confirm_clear_chat': 'Are you sure you want to clear the chat history?'
    },
    
    'hi': {
        # Navigation
        'grievance_system': 'शिकायत प्रबंधन प्रणाली',
        'welcome': 'स्वागत',
        'dashboard': 'डैशबोर्ड',
        'submit_complaint': 'शिकायत दर्ज करें',
        'officer_dashboard': 'अधिकारी डैशबोर्ड',
        'admin_dashboard': 'प्रशासक डैशबोर्ड',
        'logout': 'लॉग आउट',
        'login': 'लॉग इन',
        'register': 'पंजीकरण',
        
        # Home Page
        'hero_title': 'AI-संचालित शिकायत प्रबंधन प्रणाली',
        'hero_subtitle': 'हमारी बुद्धिमान प्रणाली के साथ शिकायतें दर्ज करें, प्रगति ट्रैक करें और समाधान प्राप्त करें',
        'get_started': 'शुरू करें',
        'learn_more': 'और जानें',
        
        # Features
        'features_title': 'मुख्य विशेषताएं',
        'ai_classification': 'AI वर्गीकरण',
        'ai_classification_desc': 'स्वचालित शिकायत वर्गीकरण और प्राथमिकता निर्धारण',
        'real_time_tracking': 'रियल-टाइम ट्रैकिंग',
        'real_time_tracking_desc': 'अद्वितीय ID के साथ अपनी शिकायत की स्थिति ट्रैक करें',
        'role_based_access': 'भूमिका-आधारित पहुंच',
        'role_based_access_desc': 'नागरिकों, अधिकारियों और प्रशासकों के लिए अलग इंटरफेस',
        
        # Categories
        'categories_title': 'शिकायत श्रेणियां',
        'water': 'पानी',
        'electricity': 'बिजली',
        'road': 'सड़क',
        'sanitation': 'स्वच्छता',
        'transport': 'परिवहन',
        'safety': 'सुरक्षा',
        
        # Forms
        'username': 'उपयोगकर्ता नाम',
        'email': 'ईमेल',
        'password': 'पासवर्ड',
        'complaint_text': 'शिकायत विवरण',
        'location': 'स्थान',
        'image': 'छवि अपलोड करें (वैकल्पिक)',
        'submit': 'जमा करें',
        'cancel': 'रद्द करें',
        
        # Status
        'pending': 'लंबित',
        'processing': 'प्रसंस्करण',
        'resolved': 'हल हो गया',
        'status': 'स्थिति',
        'priority': 'प्राथमिकता',
        'high': 'उच्च',
        'medium': 'मध्यम',
        'low': 'कम',
        
        # Dashboard
        'my_complaints': 'मेरी शिकायतें',
        'total_complaints': 'कुल शिकायतें',
        'complaint_id': 'शिकायत ID',
        'category': 'श्रेणी',
        'department': 'विभाग',
        'created': 'बनाया गया',
        'description': 'विवरण',
        'estimated_resolution': 'अनुमानित समाधान',
        'days': 'दिन',
        'submitted': 'जमा किया गया',
        'updated': 'अपडेट किया गया',
        
        # Messages
        'no_complaints_yet': 'अभी तक कोई शिकायत नहीं',
        'no_complaints_desc': 'आपने अभी तक कोई शिकायत दर्ज नहीं की है।',
        'submit_first_complaint': 'अपनी पहली शिकायत दर्ज करें',
        'complaint_submitted': 'शिकायत सफलतापूर्वक दर्ज की गई!',
        'login_required': 'जारी रखने के लिए कृपया लॉग इन करें',
        'invalid_credentials': 'अमान्य उपयोगकर्ता नाम या पासवर्ड',
        'registration_successful': 'पंजीकरण सफल! कृपया लॉग इन करें।',
        
        # Footer
        'footer_text': 'शिकायत प्रबंधन प्रणाली। सभी अधिकार सुरक्षित।',
        
        # Additional translations
        'in_progress': 'प्रगति में',
        'view_image': 'छवि देखें',
        'update_status': 'स्थिति अपडेट करें',
        'new_status': 'नई स्थिति',
        'remarks': 'टिप्पणियां',
        'add_comments': 'इस शिकायत के बारे में कोई टिप्पणी या अपडेट जोड़ें...',
        'system_statistics': 'सिस्टम आंकड़े',
        'complaints_by_department': 'विभाग के अनुसार शिकायतें',
        'department_officers': 'विभागीय अधिकारी',
        'all_complaints': 'सभी शिकायतें',
        'user': 'उपयोगकर्ता',
        'joined': 'शामिल हुआ',
        'no_complaints_system': 'सिस्टम में अभी तक कोई शिकायत दर्ज नहीं की गई है।',
        
        # Language
        'language': 'भाषा',
        'english': 'English',
        'hindi': 'हिंदी',
        'kannada': 'ಕನ್ನಡ',
        
        # Chatbot translations
        'ai_assistant': 'एआई सहायक',
        'chatbot_description': 'शिकायत प्रणाली के बारे में मुझसे कुछ भी पूछें',
        'chatbot_welcome': 'नमस्ते! मैं शिकायत प्रबंधन प्रणाली के लिए आपका एआई सहायक हूं। मैं शिकायत दर्ज करने, स्थिति जांचने, विभागों को समझने और बहुत कुछ में आपकी सहायता कर सकता हूं। आज मैं आपकी कैसे सहायता कर सकता हूं?',
        'clear_chat': 'चैट साफ़ करें',
        'just_now': 'अभी',
        'quick_questions': 'त्वरित प्रश्न',
        'type_your_question': 'यहाँ अपना प्रश्न टाइप करें...',
        'chatbot_multilingual_support': 'अंग्रेजी, हिंदी और कन्नड़ का समर्थन करता है',
        'confirm_clear_chat': 'क्या आप वाकई चैट इतिहास साफ़ करना चाहते हैं?'
    },
    
    'kn': {
        # Navigation
        'grievance_system': 'ದೂರು ನಿರ್ವಹಣಾ ವ್ಯವಸ್ಥೆ',
        'welcome': 'ಸ್ವಾಗತ',
        'dashboard': 'ಡ್ಯಾಶ್‌ಬೋರ್ಡ್',
        'submit_complaint': 'ದೂರು ಸಲ್ಲಿಸಿ',
        'officer_dashboard': 'ಅಧಿಕಾರಿ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್',
        'admin_dashboard': 'ನಿರ್ವಾಹಕ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್',
        'logout': 'ಲಾಗ್ ಔಟ್',
        'login': 'ಲಾಗಿನ್',
        'register': 'ನೋಂದಣಿ',
        
        # Home Page
        'hero_title': 'AI-ಚಾಲಿತ ದೂರು ನಿರ್ವಹಣಾ ವ್ಯವಸ್ಥೆ',
        'hero_subtitle': 'ನಮ್ಮ ಬುದ್ಧಿವಂತ ವ್ಯವಸ್ಥೆಯೊಂದಿಗೆ ದೂರುಗಳನ್ನು ಸಲ್ಲಿಸಿ, ಪ್ರಗತಿಯನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡಿ ಮತ್ತು ಪರಿಹಾರಗಳನ್ನು ಪಡೆಯಿರಿ',
        'get_started': 'ಪ್ರಾರಂಭಿಸಿ',
        'learn_more': 'ಇನ್ನಷ್ಟು ತಿಳಿಯಿರಿ',
        
        # Features
        'features_title': 'ಮುಖ್ಯ ವೈಶಿಷ್ಟ್ಯಗಳು',
        'ai_classification': 'AI ವರ್ಗೀಕರಣ',
        'ai_classification_desc': 'ಸ್ವಯಂಚಾಲಿತ ದೂರು ವರ್ಗೀಕರಣ ಮತ್ತು ಆದ್ಯತೆ ನಿಯೋಜನೆ',
        'real_time_tracking': 'ನೈಜ-ಸಮಯ ಟ್ರ್ಯಾಕಿಂಗ್',
        'real_time_tracking_desc': 'ಅನನ್ಯ ID ಗಳೊಂದಿಗೆ ನಿಮ್ಮ ದೂರಿನ ಸ್ಥಿತಿಯನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡಿ',
        'role_based_access': 'ಪಾತ್ರ-ಆಧಾರಿತ ಪ್ರವೇಶ',
        'role_based_access_desc': 'ನಾಗರಿಕರು, ಅಧಿಕಾರಿಗಳು ಮತ್ತು ನಿರ್ವಾಹಕರಿಗೆ ವಿಭಿನ್ನ ಇಂಟರ್‌ಫೇಸ್‌ಗಳು',
        
        # Categories
        'categories_title': 'ದೂರು ವರ್ಗಗಳು',
        'water': 'ನೀರು',
        'electricity': 'ವಿದ್ಯುತ್',
        'road': 'ರಸ್ತೆ',
        'sanitation': 'ನೈರ್ಮಲ್ಯ',
        'transport': 'ಸಾರಿಗೆ',
        'safety': 'ಸುರಕ್ಷತೆ',
        
        # Forms
        'username': 'ಬಳಕೆದಾರ ಹೆಸರು',
        'email': 'ಇಮೇಲ್',
        'password': 'ಪಾಸ್‌ವರ್ಡ್',
        'complaint_text': 'ದೂರಿನ ವಿವರಣೆ',
        'location': 'ಸ್ಥಳ',
        'image': 'ಚಿತ್ರ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ (ಐಚ್ಛಿಕ)',
        'submit': 'ಸಲ್ಲಿಸಿ',
        'cancel': 'ರದ್ದುಮಾಡಿ',
        
        # Status
        'pending': 'ಬಾಕಿ',
        'processing': 'ಪ್ರಕ್ರಿಯೆಗೊಳಿಸುವಿಕೆ',
        'resolved': 'ಪರಿಹರಿಸಲಾಗಿದೆ',
        'status': 'ಸ್ಥಿತಿ',
        'priority': 'ಆದ್ಯತೆ',
        'high': 'ಹೆಚ್ಚು',
        'medium': 'ಮಧ್ಯಮ',
        'low': 'ಕಡಿಮೆ',
        
        # Dashboard
        'my_complaints': 'ನನ್ನ ದೂರುಗಳು',
        'total_complaints': 'ಒಟ್ಟು ದೂರುಗಳು',
        'complaint_id': 'ದೂರು ID',
        'category': 'ವರ್ಗ',
        'department': 'ವಿಭಾಗ',
        'created': 'ರಚಿಸಲಾಗಿದೆ',
        'description': 'ವಿವರಣೆ',
        'estimated_resolution': 'ಅಂದಾಜು ಪರಿಹಾರ',
        'days': 'ದಿನಗಳು',
        'submitted': 'ಸಲ್ಲಿಸಲಾಗಿದೆ',
        'updated': 'ನವೀಕರಿಸಲಾಗಿದೆ',
        
        # Messages
        'no_complaints_yet': 'ಇನ್ನೂ ಯಾವುದೇ ದೂರುಗಳಿಲ್ಲ',
        'no_complaints_desc': 'ನೀವು ಇನ್ನೂ ಯಾವುದೇ ದೂರುಗಳನ್ನು ಸಲ್ಲಿಸಿಲ್ಲ.',
        'submit_first_complaint': 'ನಿಮ್ಮ ಮೊದಲ ದೂರು ಸಲ್ಲಿಸಿ',
        'complaint_submitted': 'ದೂರು ಯಶಸ್ವಿಯಾಗಿ ಸಲ್ಲಿಸಲಾಗಿದೆ!',
        'login_required': 'ಮುಂದುವರಿಸಲು ದಯವಿಟ್ಟು ಲಾಗಿನ್ ಮಾಡಿ',
        'invalid_credentials': 'ಅಮಾನ್ಯ ಬಳಕೆದಾರ ಹೆಸರು ಅಥವಾ ಪಾಸ್‌ವರ್ಡ್',
        'registration_successful': 'ನೋಂದಣಿ ಯಶಸ್ವಿ! ದಯವಿಟ್ಟು ಲಾಗಿನ್ ಮಾಡಿ.',
        
        # Footer
        'footer_text': 'ದೂರು ನಿರ್ವಹಣಾ ವ್ಯವಸ್ಥೆ. ಎಲ್ಲಾ ಹಕ್ಕುಗಳನ್ನು ಕಾಯ್ದಿರಿಸಲಾಗಿದೆ.',
        
        # Additional translations
        'in_progress': 'ಪ್ರಗತಿಯಲ್ಲಿದೆ',
        'view_image': 'ಚಿತ್ರ ವೀಕ್ಷಿಸಿ',
        'update_status': 'ಸ್ಥಿತಿ ನವೀಕರಿಸಿ',
        'new_status': 'ಹೊಸ ಸ್ಥಿತಿ',
        'remarks': 'ಟಿಪ್ಪಣಿಗಳು',
        'add_comments': 'ಈ ದೂರಿನ ಬಗ್ಗೆ ಯಾವುದೇ ಕಾಮೆಂಟ್‌ಗಳು ಅಥವಾ ಅಪ್‌ಡೇಟ್‌ಗಳನ್ನು ಸೇರಿಸಿ...',
        'system_statistics': 'ಸಿಸ್ಟಂ ಅಂಕಿಅಂಶಗಳು',
        'complaints_by_department': 'ವಿಭಾಗದ ಪ್ರಕಾರ ದೂರುಗಳು',
        'department_officers': 'ವಿಭಾಗೀಯ ಅಧಿಕಾರಿಗಳು',
        'all_complaints': 'ಎಲ್ಲಾ ದೂರುಗಳು',
        'user': 'ಬಳಕೆದಾರ',
        'joined': 'ಸೇರಿದರು',
        'no_complaints_system': 'ಸಿಸ್ಟಂನಲ್ಲಿ ಇನ್ನೂ ಯಾವುದೇ ದೂರುಗಳನ್ನು ಸಲ್ಲಿಸಲಾಗಿಲ್ಲ.',
        
        # Language
        'language': 'ಭಾಷೆ',
        'english': 'English',
        'hindi': 'हिंदी',
        'kannada': 'ಕನ್ನಡ',
        
        # Chatbot translations
        'ai_assistant': 'ಎಐ ಸಹಾಯಕ',
        'chatbot_description': 'ದೂರು ವ್ಯವಸ್ಥೆಯ ಬಗ್ಗೆ ನನ್ನನ್ನು ಏನು ಬೇಕಾದರೂ ಕೇಳಿ',
        'chatbot_welcome': 'ನಮಸ್ಕಾರ! ನಾನು ದೂರು ನಿರ್ವಹಣಾ ವ್ಯವಸ್ಥೆಗಾಗಿ ನಿಮ್ಮ ಎಐ ಸಹಾಯಕ. ದೂರುಗಳನ್ನು ದಾಖಲಿಸುವುದು, ಸ್ಥಿತಿ ಪರಿಶೀಲಿಸುವುದು, ವಿಭಾಗಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು ಮತ್ತು ಇನ್ನಷ್ಟು ವಿಷಯಗಳಲ್ಲಿ ನಾನು ನಿಮಗೆ ಸಹಾಯ ಮಾಡಬಲ್ಲೆ. ಇಂದು ನಾನು ನಿಮಗೆ ಹೇಗೆ ಸಹಾಯ ಮಾಡಬಹುದು?',
        'clear_chat': 'ಚಾಟ್ ತೆರವುಗೊಳಿಸಿ',
        'just_now': 'ಈಗಷ್ಟೇ',
        'quick_questions': 'ತ್ವರಿತ ಪ್ರಶ್ನೆಗಳು',
        'type_your_question': 'ನಿಮ್ಮ ಪ್ರಶ್ನೆಯನ್ನು ಇಲ್ಲಿ ಟೈಪ್ ಮಾಡಿ...',
        'chatbot_multilingual_support': 'ಇಂಗ್ಲಿಷ್, ಹಿಂದಿ ಮತ್ತು ಕನ್ನಡವನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ',
        'confirm_clear_chat': 'ನೀವು ನಿಜವಾಗಿಯೂ ಚಾಟ್ ಇತಿಹಾಸವನ್ನು ತೆರವುಗೊಳಿಸಲು ಬಯಸುವಿರಾ?'
    }
}

def get_text(key, lang='en'):
    """Get translated text for a given key and language"""
    return TRANSLATIONS.get(lang, TRANSLATIONS['en']).get(key, key)

def get_available_languages():
    """Get list of available languages"""
    return [
        {'code': 'en', 'name': 'English', 'native': 'English'},
        {'code': 'hi', 'name': 'Hindi', 'native': 'हिंदी'},
        {'code': 'kn', 'name': 'Kannada', 'native': 'ಕನ್ನಡ'}
    ]