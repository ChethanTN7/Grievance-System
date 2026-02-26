#!/usr/bin/env python3
"""
AI Chatbot for Grievance Management System
Provides Q&A support for users in multiple languages
"""

import re
import random
from datetime import datetime
from translator import ComplaintTranslator

class GrievanceChatbot:
    def __init__(self):
        self.translator = ComplaintTranslator()
        self.conversation_history = []
        
        # Knowledge base for grievance-related Q&A
        self.knowledge_base = {
            'greetings': {
                'patterns': [
                    r'\b(hello|hi|hey|good morning|good afternoon|good evening|namaste|vanakkam)\b',
                    r'\b(how are you|what\'s up|sup)\b'
                ],
                'responses': [
                    "Hello! I'm your AI assistant for the Grievance Management System. How can I help you today?",
                    "Hi there! I'm here to help you with any questions about filing complaints or using our system.",
                    "Greetings! I can assist you with information about our grievance system. What would you like to know?"
                ]
            },
            
            'complaint_filing': {
                'patterns': [
                    r'\b(how to file|submit|lodge|register) (complaint|grievance)\b',
                    r'\b(file a complaint|submit complaint|new complaint)\b',
                    r'\b(complaint process|how to complain)\b'
                ],
                'responses': [
                    "To file a complaint: 1) Login to your account 2) Click 'Submit Complaint' 3) Fill in details including description, location, and optionally attach an image 4) Submit. Our AI will automatically categorize and assign it to the right department.",
                    "Filing a complaint is easy! Just go to the 'Submit Complaint' page, describe your issue, provide the location, and submit. The system supports English, Hindi, and Kannada languages.",
                    "You can file complaints in 3 simple steps: Login → Submit Complaint → Fill details. Our AI automatically routes your complaint to the appropriate department based on your description."
                ]
            },
            
            'complaint_status': {
                'patterns': [
                    r'\b(check status|complaint status|track complaint)\b',
                    r'\b(where is my complaint|complaint progress)\b',
                    r'\b(status of complaint|complaint update)\b'
                ],
                'responses': [
                    "You can check your complaint status by logging into your account and visiting the User Dashboard. All your complaints are listed with their current status: Pending, Processing, or Resolved.",
                    "To track your complaint: Login → User Dashboard → View your complaints with real-time status updates. You'll see the current status and any remarks from officers.",
                    "Your complaint status is available on your dashboard. Each complaint shows its current stage: Pending (just submitted), Processing (being worked on), or Resolved (completed)."
                ]
            },
            
            'departments': {
                'patterns': [
                    r'\b(which department|what department|department handles)\b',
                    r'\b(water|electricity|road|sanitation|transport|safety) (department|issues|problems)\b',
                    r'\b(who handles|responsible for)\b'
                ],
                'responses': [
                    "Our system handles 6 main departments: Water (supply, quality issues), Electricity (power cuts, billing), Road (potholes, traffic), Sanitation (garbage, cleanliness), Transport (bus services, traffic), and Safety (street lights, security). Our AI automatically assigns complaints to the right department.",
                    "We cover these departments: 🚰 Water, ⚡ Electricity, 🛣️ Road, 🗑️ Sanitation, 🚌 Transport, and 🛡️ Safety. Just describe your issue and our AI will route it correctly!",
                    "The system automatically categorizes complaints into: Water Department (supply/quality), Electricity (power/billing), Road (maintenance/traffic), Sanitation (waste/cleaning), Transport (public transport), Safety (security/lighting)."
                ]
            },
            
            'languages': {
                'patterns': [
                    r'\b(language support|languages|kannada|hindi|english)\b',
                    r'\b(can I write in|support for|multilingual)\b',
                    r'\b(ಕನ್ನಡ|हिंदी|english)\b'
                ],
                'responses': [
                    "Yes! Our system supports 3 languages: English, Hindi (हिंदी), and Kannada (ಕನ್ನಡ). You can file complaints in any of these languages, and our AI will automatically translate and process them.",
                    "You can use the system in English, Hindi, or Kannada. There's a language selector in the top navigation. Complaints filed in Hindi or Kannada are automatically translated for processing while preserving your original text.",
                    "Full multilingual support available! Switch languages using the dropdown menu. File complaints in your preferred language - English, Hindi (हिंदी), or Kannada (ಕನ್ನಡ)."
                ]
            },
            
            'resolution_time': {
                'patterns': [
                    r'\b(how long|resolution time|when will|how much time)\b',
                    r'\b(time to resolve|days to fix|completion time)\b',
                    r'\b(urgent|priority|emergency)\b'
                ],
                'responses': [
                    "Resolution times vary by department and priority: High priority (2-5 days), Medium priority (5-10 days), Low priority (10-15 days). Our AI automatically assigns priority based on your complaint description.",
                    "Typical resolution times: Water/Safety issues: 2-7 days, Electricity: 3-8 days, Road maintenance: 10-20 days, Sanitation: 2-5 days, Transport: 5-12 days. Priority is auto-assigned by our AI system.",
                    "Our AI predicts resolution time based on complaint type and priority. High-priority issues are resolved faster. You can see the estimated resolution time on your dashboard after filing."
                ]
            },
            
            'account_help': {
                'patterns': [
                    r'\b(create account|register|sign up|new user)\b',
                    r'\b(forgot password|reset password|login issues)\b',
                    r'\b(account problems|can\'t login)\b'
                ],
                'responses': [
                    "To create an account: Go to Register page → Fill username, email, password → Submit. For login issues, ensure you're using the correct username and password. Contact admin if you need password reset.",
                    "New users can register easily on the Register page. If you forgot your password, please contact the system administrator. Make sure to use a valid email address during registration.",
                    "Account creation is simple: Register → Provide details → Start filing complaints. For login problems, double-check your credentials or contact support."
                ]
            },
            
            'system_features': {
                'patterns': [
                    r'\b(features|what can|capabilities|functions)\b',
                    r'\b(ai features|smart system|automatic)\b',
                    r'\b(image upload|attach photo|picture)\b'
                ],
                'responses': [
                    "Key features: 🤖 AI-powered complaint classification, 🌍 Multilingual support (English/Hindi/Kannada), 📊 Real-time status tracking, 📷 Image attachments, 📈 Smart analytics dashboard, 🔄 Automatic department routing.",
                    "Our smart system offers: Automatic complaint categorization, Multi-language support, Image uploads, Real-time tracking, AI-powered analytics, Officer performance monitoring, and comprehensive reporting.",
                    "Advanced features include: AI classification of complaints, Automatic translation, Priority assignment, Department routing, Status tracking, Image support, Analytics dashboard, and multilingual interface."
                ]
            },
            
            'contact_support': {
                'patterns': [
                    r'\b(contact|support|help|admin|officer)\b',
                    r'\b(phone number|email|address)\b',
                    r'\b(emergency|urgent help|immediate)\b'
                ],
                'responses': [
                    "For additional support: Contact your department officer through the system, or reach out to the admin. Emergency issues are automatically marked as high priority by our AI system.",
                    "Need more help? Your assigned department officer will respond to your complaint. For system issues, contact the administrator. Emergency complaints get immediate attention.",
                    "Support options: 1) File a complaint for issue resolution 2) Contact department officers via the system 3) Reach admin for technical issues. Emergency cases are prioritized automatically."
                ]
            },
            
            'thanks': {
                'patterns': [
                    r'\b(thank you|thanks|appreciate|helpful)\b',
                    r'\b(good|great|excellent|perfect)\b'
                ],
                'responses': [
                    "You're welcome! I'm glad I could help. Feel free to ask if you have any other questions about the grievance system.",
                    "Happy to help! If you need any more assistance with filing complaints or using the system, just ask.",
                    "Thank you! I'm here whenever you need help with the grievance management system. Have a great day!"
                ]
            },
            
            'goodbye': {
                'patterns': [
                    r'\b(bye|goodbye|see you|take care)\b',
                    r'\b(that\'s all|no more questions|done)\b'
                ],
                'responses': [
                    "Goodbye! Feel free to return anytime if you have questions about the grievance system. Have a great day!",
                    "Take care! Remember, I'm always here to help with any grievance-related questions. See you soon!",
                    "Bye! Don't hesitate to ask if you need help with complaints or system features. Have a wonderful day!"
                ]
            }
        }
        
        # Fallback responses for unmatched queries
        self.fallback_responses = [
            "I'm here to help with grievance-related questions. You can ask me about filing complaints, checking status, departments, languages, or system features. What would you like to know?",
            "I can assist with questions about our grievance system including complaint filing, status tracking, departments, and features. How can I help you today?",
            "I specialize in helping with the grievance management system. Ask me about filing complaints, department information, language support, or any system features!",
            "I'm your AI assistant for grievance-related queries. I can help with complaint processes, status checks, department info, and system guidance. What do you need help with?"
        ]
    
    def preprocess_message(self, message):
        """Clean and prepare message for processing"""
        # Convert to lowercase and strip whitespace
        message = message.lower().strip()
        
        # Remove extra spaces
        message = re.sub(r'\s+', ' ', message)
        
        return message
    
    def detect_intent(self, message):
        """Detect user intent from message"""
        message = self.preprocess_message(message)
        
        # Check each category for pattern matches
        for category, data in self.knowledge_base.items():
            for pattern in data['patterns']:
                if re.search(pattern, message, re.IGNORECASE):
                    return category
        
        return 'unknown'
    
    def generate_response(self, message, user_language='en'):
        """Generate appropriate response based on user message"""
        # Store conversation
        self.conversation_history.append({
            'timestamp': datetime.now(),
            'user_message': message,
            'language': user_language
        })
        
        # Translate message to English if needed for processing
        if user_language != 'en':
            try:
                translation_result = self.translator.translate_text(message)
                processed_message = translation_result['translated'] if translation_result['translation_applied'] else message
            except:
                processed_message = message
        else:
            processed_message = message
        
        # Detect intent
        intent = self.detect_intent(processed_message)
        
        # Generate response
        if intent != 'unknown':
            response = random.choice(self.knowledge_base[intent]['responses'])
        else:
            response = random.choice(self.fallback_responses)
        
        # Translate response back to user's language if needed
        if user_language != 'en':
            try:
                # Simple translation for common responses
                if user_language == 'hi':
                    response = self.translate_to_hindi(response)
                elif user_language == 'kn':
                    response = self.translate_to_kannada(response)
            except:
                pass  # Keep English response if translation fails
        
        # Store response
        self.conversation_history[-1]['bot_response'] = response
        
        return {
            'response': response,
            'intent': intent,
            'confidence': 0.8 if intent != 'unknown' else 0.3,
            'timestamp': datetime.now().isoformat()
        }
    
    def translate_to_hindi(self, text):
        """Basic Hindi translations for common responses"""
        hindi_translations = {
            'Hello': 'नमस्ते',
            'Hi': 'नमस्ते',
            'Thank you': 'धन्यवाद',
            'You\'re welcome': 'आपका स्वागत है',
            'Goodbye': 'अलविदा',
            'complaint': 'शिकायत',
            'department': 'विभाग',
            'status': 'स्थिति',
            'help': 'सहायता'
        }
        
        for english, hindi in hindi_translations.items():
            text = text.replace(english, hindi)
        
        return text
    
    def translate_to_kannada(self, text):
        """Basic Kannada translations for common responses"""
        kannada_translations = {
            'Hello': 'ನಮಸ್ಕಾರ',
            'Hi': 'ನಮಸ್ಕಾರ',
            'Thank you': 'ಧನ್ಯವಾದಗಳು',
            'You\'re welcome': 'ನಿಮಗೆ ಸ್ವಾಗತ',
            'Goodbye': 'ವಿದಾಯ',
            'complaint': 'ದೂರು',
            'department': 'ವಿಭಾಗ',
            'status': 'ಸ್ಥಿತಿ',
            'help': 'ಸಹಾಯ'
        }
        
        for english, kannada in kannada_translations.items():
            text = text.replace(english, kannada)
        
        return text
    
    def get_conversation_history(self):
        """Get conversation history"""
        return self.conversation_history
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
    
    def get_quick_suggestions(self, user_language='en'):
        """Get quick suggestion buttons for users"""
        suggestions = {
            'en': [
                "How to file a complaint?",
                "Check complaint status",
                "Which departments are available?",
                "Language support",
                "Resolution time",
                "System features"
            ],
            'hi': [
                "शिकायत कैसे दर्ज करें?",
                "शिकायत की स्थिति जांचें",
                "कौन से विभाग उपलब्ध हैं?",
                "भाषा समर्थन",
                "समाधान का समय",
                "सिस्टम सुविधाएं"
            ],
            'kn': [
                "ದೂರು ಹೇಗೆ ದಾಖಲಿಸುವುದು?",
                "ದೂರಿನ ಸ್ಥಿತಿ ಪರಿಶೀಲಿಸಿ",
                "ಯಾವ ವಿಭಾಗಗಳು ಲಭ್ಯವಿವೆ?",
                "ಭಾಷಾ ಬೆಂಬಲ",
                "ಪರಿಹಾರದ ಸಮಯ",
                "ಸಿಸ್ಟಂ ವೈಶಿಷ್ಟ್ಯಗಳು"
            ]
        }
        
        return suggestions.get(user_language, suggestions['en'])

# Global chatbot instance
chatbot = GrievanceChatbot()