#!/usr/bin/env python3
"""
Translation service for the Grievance Management System
Translates complaint text from Hindi/Kannada to English for AI processing
"""

import re
from typing import Dict, Optional

class ComplaintTranslator:
    """
    Simple rule-based translator for common complaint terms
    In production, you would use Google Translate API or similar service
    """
    
    def __init__(self):
        # Hindi to English translations for common complaint terms
        self.hindi_translations = {
            # Water related
            'पानी': 'water',
            'नल': 'tap',
            'पाइप': 'pipe',
            'लीकेज': 'leakage',
            'रिसाव': 'leak',
            'पानी की आपूर्ति': 'water supply',
            'पानी नहीं आ रहा': 'no water coming',
            'गंदा पानी': 'dirty water',
            'पानी की कमी': 'water shortage',
            'नाली': 'drainage',
            'सीवेज': 'sewage',
            
            # Electricity related
            'बिजली': 'electricity',
            'करंट': 'current',
            'पावर': 'power',
            'लाइट': 'light',
            'बिजली नहीं': 'no electricity',
            'पावर कट': 'power cut',
            'ट्रांसफार्मर': 'transformer',
            'मीटर': 'meter',
            'तार': 'wire',
            'खंभा': 'pole',
            'बिजली का बिल': 'electricity bill',
            
            # Road related
            'सड़क': 'road',
            'रास्ता': 'road',
            'गड्ढा': 'pothole',
            'गड्ढे': 'potholes',
            'ट्रैफिक': 'traffic',
            'सिग्नल': 'signal',
            'फुटपाथ': 'footpath',
            'पुल': 'bridge',
            'मरम्मत': 'repair',
            'टूटी सड़क': 'broken road',
            
            # Sanitation related
            'कचरा': 'garbage',
            'गंदगी': 'dirt',
            'सफाई': 'cleaning',
            'कूड़ा': 'waste',
            'डस्टबिन': 'dustbin',
            'शौचालय': 'toilet',
            'नाली की सफाई': 'drain cleaning',
            
            # Transport related
            'बस': 'bus',
            'ऑटो': 'auto',
            'टैक्सी': 'taxi',
            'मेट्रो': 'metro',
            'ट्रेन': 'train',
            'स्टेशन': 'station',
            'रूट': 'route',
            'समय': 'time',
            'किराया': 'fare',
            
            # Safety related
            'सुरक्षा': 'safety',
            'चोरी': 'theft',
            'डकैती': 'robbery',
            'पुलिस': 'police',
            'आपातकाल': 'emergency',
            'दुर्घटना': 'accident',
            'खतरनाक': 'dangerous',
            
            # Common words
            'समस्या': 'problem',
            'शिकायत': 'complaint',
            'जरूरी': 'urgent',
            'तुरंत': 'immediate',
            'बहुत': 'very',
            'बुरा': 'bad',
            'खराब': 'broken',
            'काम नहीं कर रहा': 'not working',
            'ठीक करें': 'please fix',
            'मदद': 'help',
            'जल्दी': 'quickly',
            'दिन': 'days',
            'हफ्ता': 'week',
            'महीना': 'month',
            'से': 'since',
            'में': 'in',
            'पर': 'at',
            'के लिए': 'for',
            'की वजह से': 'because of',
            'बहुत परेशानी': 'lot of trouble',
            'कृपया': 'please'
        }
        
        # Kannada to English translations (Enhanced with better phrase handling)
        self.kannada_translations = {
            # Complete phrases first (longer matches take priority)
            'ರಸ್ತೆಯಲ್ಲಿ ದೊಡ್ಡ ಗುಂಡಿಗಳಿವೆ': 'road has big potholes',
            'ಗುಂಡಿಗಳಿವೆ ರಸ್ತೆಯಲ್ಲಿ': 'potholes are there on road',
            'ತಕ್ಷಣ ದುರಸ್ತಿ ಬೇಕು': 'immediate repair needed',
            'ದುರಸ್ತಿ ಬೇಕು ತಕ್ಷಣ': 'repair needed immediately',
            'ಕಸ ಸಂಗ್ರಹಣೆ ಆಗುತ್ತಿಲ್ಲ': 'garbage collection not happening',
            'ನೀರು ಬರುತ್ತಿಲ್ಲ': 'water not coming',
            'ವಿದ್ಯುತ್ ಇಲ್ಲ': 'no electricity',
            'ಕರೆಂಟ್ ಇಲ್ಲ': 'no power',
            'ಪವರ್ ಕಟ್ ಆಗಿದೆ': 'power cut happened',
            'ಸಿಗ್ನಲ್ ಕೆಲಸ ಮಾಡುತ್ತಿಲ್ಲ': 'signal not working',
            'ಟ್ರಾಫಿಕ್ ಸಮಸ್ಯೆ ಇದೆ': 'traffic problem exists',
            'ದಯವಿಟ್ಟು ಸರಿಪಡಿಸಿ': 'please fix',
            'ತುಂಬಾ ಅವಸರ': 'very urgent',
            'ತುಂಬಾ ತೊಂದರೆ': 'lot of trouble',
            'ಮೂರು ದಿನಗಳಿಂದ': 'since three days',
            'ಒಂದು ವಾರದಿಂದ': 'since one week',
            'ಎರಡು ತಿಂಗಳಿಂದ': 'since two months',
            
            # Water related - Enhanced phrases
            'ನೀರು': 'water',
            'ನೀರಿನ': 'water',
            'ಟ್ಯಾಪ್': 'tap',
            'ಪೈಪ್': 'pipe',
            'ಸೋರಿಕೆ': 'leakage',
            'ಸೋರುತ್ತಿದೆ': 'leaking',
            'ನೀರಿನ ಪೂರೈಕೆ': 'water supply',
            'ನೀರು ಇಲ್ಲ': 'no water',
            'ಕೊಳಕು ನೀರು': 'dirty water',
            'ನೀರಿನ ಕೊರತೆ': 'water shortage',
            'ಒಳಚರಂಡಿ': 'drainage',
            'ಕೊಳಚೆನೀರು': 'sewage',
            'ನೀರಿನ ಒತ್ತಡ': 'water pressure',
            'ಪೈಪ್ ಒಡೆದಿದೆ': 'pipe burst',
            'ಬೋರ್‌ವೆಲ್': 'borewell',
            'ಟ್ಯಾಂಕ್': 'tank',
            
            # Electricity related - Enhanced
            'ವಿದ್ಯುತ್': 'electricity',
            'ವಿದ್ಯುತ್ತು': 'electricity',
            'ಕರೆಂಟ್': 'current',
            'ಪವರ್': 'power',
            'ಲೈಟ್': 'light',
            'ಬತ್ತಿ': 'light',
            'ಪವರ್ ಕಟ್': 'power cut',
            'ವಿದ್ಯುತ್ ಕಡಿತ': 'power cut',
            'ಟ್ರಾನ್ಸ್‌ಫಾರ್ಮರ್': 'transformer',
            'ಮೀಟರ್': 'meter',
            'ತಂತಿ': 'wire',
            'ಕಂಬ': 'pole',
            'ವಿದ್ಯುತ್ ಬಿಲ್': 'electricity bill',
            'ವೋಲ್ಟೇಜ್': 'voltage',
            'ಕನೆಕ್ಷನ್': 'connection',
            'ಸ್ವಿಚ್': 'switch',
            'ಫ್ಯೂಸ್': 'fuse',
            
            # Road related - Enhanced
            'ರಸ್ತೆ': 'road',
            'ರಸ್ತೆಯ': 'road',
            'ರಸ್ತೆಯಲ್ಲಿ': 'on road',
            'ಗುಂಡಿ': 'pothole',
            'ಗುಂಡಿಗಳು': 'potholes',
            'ಗುಂಡಿಗಳಿವೆ': 'potholes exist',
            'ದೊಡ್ಡ ಗುಂಡಿ': 'big pothole',
            'ದೊಡ್ಡ ಗುಂಡಿಗಳು': 'big potholes',
            'ಟ್ರಾಫಿಕ್': 'traffic',
            'ಸಿಗ್ನಲ್': 'signal',
            'ಫುಟ್‌ಪಾತ್': 'footpath',
            'ಸೇತುವೆ': 'bridge',
            'ದುರಸ್ತಿ': 'repair',
            'ಮುರಿದ ರಸ್ತೆ': 'broken road',
            'ರಸ್ತೆ ಹಾಳಾಗಿದೆ': 'road damaged',
            'ಟ್ರಾಫಿಕ್ ಸಮಸ್ಯೆ': 'traffic problem',
            'ಜಾಮ್': 'jam',
            'ಅಪಘಾತ': 'accident',
            
            # Sanitation related - Enhanced
            'ಕಸ': 'garbage',
            'ಕಸದ': 'garbage',
            'ಕೊಳಕು': 'dirt',
            'ಸ್ವಚ್ಛತೆ': 'cleaning',
            'ಕಸದ ಬುಟ್ಟಿ': 'dustbin',
            'ಶೌಚಾಲಯ': 'toilet',
            'ಒಳಚರಂಡಿ ಸ್ವಚ್ಛತೆ': 'drain cleaning',
            'ಕಸ ಸಂಗ್ರಹಣೆ': 'garbage collection',
            'ಕಸ ತೆಗೆಯುವಿಕೆ': 'garbage collection',
            'ಕಸ ಸಂಗ್ರಹ': 'garbage collection',
            'ನೈರ್ಮಲ್ಯ': 'sanitation',
            'ಸಂಗ್ರಹಣೆ': 'collection',
            'ತೆಗೆಯುವಿಕೆ': 'removal',
            'ಸ್ವಚ್ಛ': 'clean',
            
            # Transport related - Enhanced
            'ಬಸ್': 'bus',
            'ಆಟೋ': 'auto',
            'ಟ್ಯಾಕ್ಸಿ': 'taxi',
            'ಮೆಟ್ರೋ': 'metro',
            'ರೈಲು': 'train',
            'ನಿಲ್ದಾಣ': 'station',
            'ಮಾರ್ಗ': 'route',
            'ಸಮಯ': 'time',
            'ದರ': 'fare',
            'ಸಾರಿಗೆ': 'transport',
            'ಪಾರ್ಕಿಂಗ್': 'parking',
            'ವಾಹನ': 'vehicle',
            'ಚಾಲಕ': 'driver',
            
            # Safety related - Enhanced
            'ಸುರಕ್ಷತೆ': 'safety',
            'ಕಳ್ಳತನ': 'theft',
            'ದರೋಡೆ': 'robbery',
            'ಪೊಲೀಸ್': 'police',
            'ತುರ್ತು': 'emergency',
            'ಅಪಘಾತ': 'accident',
            'ಅಪಾಯಕಾರಿ': 'dangerous',
            'ಅಪರಾಧ': 'crime',
            'ಭದ್ರತೆ': 'security',
            'ಹಿಂಸೆ': 'violence',
            'ಅಪಾಯ': 'danger',
            
            # Common words and phrases - Enhanced
            'ಸಮಸ್ಯೆ': 'problem',
            'ದೂರು': 'complaint',
            'ಅವಸರ': 'urgent',
            'ತಕ್ಷಣ': 'immediate',
            'ತುಂಬಾ': 'very',
            'ಕೆಟ್ಟ': 'bad',
            'ಹಾಳಾದ': 'broken',
            'ಕೆಲಸ ಮಾಡುತ್ತಿಲ್ಲ': 'not working',
            'ಸಹಾಯ': 'help',
            'ಬೇಗ': 'quickly',
            'ದಿನಗಳು': 'days',
            'ದಿನ': 'day',
            'ವಾರ': 'week',
            'ತಿಂಗಳು': 'month',
            'ಇಂದ': 'since',
            'ನಲ್ಲಿ': 'in',
            'ಯಲ್ಲಿ': 'in',
            'ಗಾಗಿ': 'for',
            'ಕಾರಣ': 'because',
            'ದಯವಿಟ್ಟು': 'please',
            'ಬೇಕು': 'need',
            'ಬೇಕಾಗಿದೆ': 'needed',
            'ಮಾಡಬೇಕು': 'should do',
            'ಮಾಡಿ': 'do',
            'ಇದೆ': 'exists',
            'ಇಲ್ಲ': 'no',
            'ಆಗುತ್ತಿಲ್ಲ': 'not happening',
            'ಆಗುತ್ತಿದೆ': 'happening',
            'ಹೆಚ್ಚಾಗಿದೆ': 'increased',
            'ಕಡಿಮೆಯಾಗಿದೆ': 'decreased',
            'ಒಡೆದಿದೆ': 'broken',
            'ಹಾಳಾಗಿದೆ': 'damaged',
            
            # Numbers and quantities
            'ಒಂದು': 'one',
            'ಎರಡು': 'two',
            'ಮೂರು': 'three',
            'ನಾಲ್ಕು': 'four',
            'ಐದು': 'five',
            'ಆರು': 'six',
            'ಏಳು': 'seven',
            'ಎಂಟು': 'eight',
            'ಒಂಬತ್ತು': 'nine',
            'ಹತ್ತು': 'ten',
            
            # Location and direction words
            'ಪ್ರದೇಶ': 'area',
            'ಪ್ರದೇಶದಲ್ಲಿ': 'in area',
            'ಬ್ಲಾಕ್': 'block',
            'ರೋಡ್': 'road',
            'ಮೇನ್': 'main',
            'ಬೆಂಗಳೂರು': 'bangalore',
            'ಜಯನಗರ': 'jayanagar',
            'ಎಂ.ಜಿ.': 'mg',
            'ಮುಂದೆ': 'front',
            'ಹಿಂದೆ': 'back',
            'ಪಕ್ಕದಲ್ಲಿ': 'beside',
            
            # Time expressions
            'ಈಗ': 'now',
            'ಇಂದು': 'today',
            'ನಿನ್ನೆ': 'yesterday',
            'ನಾಳೆ': 'tomorrow',
            'ಗಂಟೆ': 'hour',
            'ನಿಮಿಷ': 'minute',
            
            # Connecting words
            'ಮತ್ತು': 'and',
            'ಅಥವಾ': 'or',
            'ಆದರೆ': 'but',
            'ಏಕೆಂದರೆ': 'because',
            'ಆದ್ದರಿಂದ': 'therefore'
        }
    
    def detect_language(self, text: str) -> str:
        """
        Detect the language of the input text
        Returns: 'hi' for Hindi, 'kn' for Kannada, 'en' for English
        """
        if not text or not text.strip():
            return 'en'
        
        # Count characters in different scripts
        hindi_chars = len(re.findall(r'[\u0900-\u097F]', text))
        kannada_chars = len(re.findall(r'[\u0C80-\u0CFF]', text))
        english_chars = len(re.findall(r'[a-zA-Z]', text))
        
        total_chars = len(re.sub(r'\s+', '', text))
        
        if total_chars == 0:
            return 'en'
        
        # Calculate percentages
        hindi_percent = (hindi_chars / total_chars) * 100
        kannada_percent = (kannada_chars / total_chars) * 100
        english_percent = (english_chars / total_chars) * 100
        
        # Determine language based on highest percentage
        if hindi_percent > 30:
            return 'hi'
        elif kannada_percent > 30:
            return 'kn'
        else:
            return 'en'
    
    def translate_text(self, text: str, source_lang: str = None) -> Dict[str, str]:
        """
        Translate text to English for AI processing
        Returns dict with original text, translated text, and detected language
        """
        if not text or not text.strip():
            return {
                'original': text,
                'translated': text,
                'detected_language': 'en',
                'translation_applied': False
            }
        
        # Detect language if not provided
        if source_lang is None:
            source_lang = self.detect_language(text)
        
        # If already English, return as is
        if source_lang == 'en':
            return {
                'original': text,
                'translated': text,
                'detected_language': 'en',
                'translation_applied': False
            }
        
        # Translate based on detected language
        translated_text = text.lower()
        translation_dict = {}
        
        if source_lang == 'hi':
            translation_dict = self.hindi_translations
        elif source_lang == 'kn':
            translation_dict = self.kannada_translations
        
        # Sort translation keys by length (longest first) for better phrase matching
        sorted_keys = sorted(translation_dict.keys(), key=len, reverse=True)
        
        # Apply translations (phrase by phrase, then word by word)
        for original_phrase in sorted_keys:
            if original_phrase in translated_text:
                english_phrase = translation_dict[original_phrase]
                translated_text = translated_text.replace(original_phrase, english_phrase)
        
        # Clean up the translated text
        translated_text = re.sub(r'\s+', ' ', translated_text).strip()
        
        # Post-process to improve readability
        translated_text = self._post_process_translation(translated_text, source_lang)
        
        return {
            'original': text,
            'translated': translated_text,
            'detected_language': source_lang,
            'translation_applied': True
        }
    
    def _post_process_translation(self, text: str, source_lang: str) -> str:
        """
        Post-process translated text to improve readability and AI classification
        """
        # Remove mixed script characters that weren't translated
        if source_lang == 'kn':
            # Remove remaining Kannada characters
            text = re.sub(r'[\u0C80-\u0CFF]+', '', text)
        elif source_lang == 'hi':
            # Remove remaining Hindi characters
            text = re.sub(r'[\u0900-\u097F]+', '', text)
        
        # Clean up extra spaces
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Fix common grammar issues
        text = text.replace('not happening', 'not working')
        text = text.replace('exists', 'is there')
        text = text.replace('need', 'needed')
        
        return text
    
    def get_language_name(self, lang_code: str) -> str:
        """Get human-readable language name"""
        lang_names = {
            'en': 'English',
            'hi': 'Hindi (हिंदी)',
            'kn': 'Kannada (ಕನ್ನಡ)'
        }
        return lang_names.get(lang_code, 'Unknown')

# Test the translator
if __name__ == "__main__":
    translator = ComplaintTranslator()
    
    # Test cases
    test_texts = [
        "पानी नहीं आ रहा है तीन दिन से। बहुत जरूरी है।",
        "ರಸ್ತೆಯಲ್ಲಿ ದೊಡ್ಡ ಗುಂಡಿಗಳಿವೆ। ತಕ್ಷಣ ದುರಸ್ತಿ ಬೇಕು।",
        "There is no water supply in our area for three days.",
        "बिजली मीटर काम नहीं कर रहा, कृपया ठीक करें।",
        "ಕಸ ಸಂಗ್ರಹಣೆ ನಿಯಮಿತವಾಗಿ ಆಗುತ್ತಿಲ್ಲ।"
    ]
    
    print("🔤 Testing Complaint Translator")
    print("=" * 50)
    
    for i, text in enumerate(test_texts, 1):
        result = translator.translate_text(text)
        print(f"\nTest {i}:")
        print(f"Original: {result['original']}")
        print(f"Language: {translator.get_language_name(result['detected_language'])}")
        print(f"Translated: {result['translated']}")
        print(f"Translation Applied: {result['translation_applied']}")
        print("-" * 30)