import speech_recognition as sr
from googletrans import Translator
import time

class SimpleMultiLanguageConverter:
    def __init__(self, language_mode):
        """
        Simple converter with clear language modes
        language_mode: 'hindi', 'telugu', or 'both'
        """
        self.recognizer = sr.Recognizer()
        self.translator = Translator()
        self.microphone = sr.Microphone()
        self.language_mode = language_mode
        
        # Language configurations
        self.languages = {
            'hindi': {
                'code': 'hi-IN',
                'name': 'Hindi',
                'flag': '🟠',
                'translate_code': 'hi'
            },
            'telugu': {
                'code': 'te-IN', 
                'name': 'Telugu',
                'flag': '🟡',
                'translate_code': 'te'
            }
        }
        
        # Calibrate microphone
        print("🎙️ Calibrating microphone...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
        print("✅ Microphone ready!")
        
        # Show mode
        if language_mode == 'both':
            print("🌐 Mode: Auto-detect Telugu + Hindi")
        else:
            lang_info = self.languages[language_mode]
            print(f"🎯 Mode: {lang_info['name']} Only")
    
    def start_listening(self):
        """Start listening and converting"""
        if self.language_mode == 'both':
            print("🎤 Listening for Telugu or Hindi speech...")
        else:
            lang_name = self.languages[self.language_mode]['name']
            print(f"🎤 Listening for {lang_name} speech...")
        
        print("Press Ctrl+C to stop\n")
        
        consecutive_errors = 0
        
        try:
            while True:
                try:
                    print("🗣️ Speak now...", end='\r')
                    
                    with self.microphone as source:
                        audio = self.recognizer.listen(source, timeout=2, phrase_time_limit=8)
                    
                    print("🔄 Processing...     ")
                    
                    # Process based on mode
                    if self.language_mode == 'hindi':
                        self._process_single_language(audio, 'hindi')
                    elif self.language_mode == 'telugu':
                        self._process_single_language(audio, 'telugu')
                    else:  # both
                        self._process_auto_detect(audio)
                    
                    consecutive_errors = 0
                    
                except sr.WaitTimeoutError:
                    pass  # No speech - normal
                except sr.UnknownValueError:
                    print("❓ Could not understand audio")
                    consecutive_errors += 1
                except sr.RequestError as e:
                    print(f"❌ Recognition error: {e}")
                    consecutive_errors += 1
                except Exception as e:
                    print(f"❌ Error: {e}")
                    consecutive_errors += 1
                
                if consecutive_errors >= 5:
                    print("⏳ Too many errors, waiting...")
                    time.sleep(3)
                    consecutive_errors = 0
                    
        except KeyboardInterrupt:
            print("\n🛑 Stopping...")
    
    def _process_single_language(self, audio, lang_key):
        """Process audio in single language mode"""
        lang_info = self.languages[lang_key]
        
        try:
            # Force recognition in specific language
            original_text = self.recognizer.recognize_google(
                audio, 
                language=lang_info['code']
            )
            
            if original_text and len(original_text.strip()) > 0:
                # Translate to English
                english_text = self.translator.translate(
                    original_text,
                    src=lang_info['translate_code'],
                    dest='en'
                ).text
                
                # Display results
                timestamp = time.strftime("%H:%M:%S")
                print(f"\n[{timestamp}] Translation:")
                print(f"🎯 Mode: {lang_info['name']} Only")
                print(f"{lang_info['flag']} {lang_info['name']}: {original_text}")
                print(f"🇺🇸 English: {english_text}")
                print("-" * 50)
                
        except Exception as e:
            print(f"❌ {lang_info['name']} recognition failed")
    
    def _process_auto_detect(self, audio):
        """Process audio with auto-detection"""
        detected_lang = None
        original_text = None
        
        # Try Hindi first
        try:
            original_text = self.recognizer.recognize_google(audio, language='hi-IN')
            if original_text and len(original_text.strip()) > 0:
                detected_lang = 'hindi'
        except:
            pass
        
        # If Hindi failed, try Telugu
        if not detected_lang:
            try:
                original_text = self.recognizer.recognize_google(audio, language='te-IN')
                if original_text and len(original_text.strip()) > 0:
                    detected_lang = 'telugu'
            except:
                pass
        
        if detected_lang and original_text:
            lang_info = self.languages[detected_lang]
            
            # Translate to English
            english_text = self.translator.translate(
                original_text,
                src=lang_info['translate_code'],
                dest='en'
            ).text
            
            # Display results
            timestamp = time.strftime("%H:%M:%S")
            print(f"\n[{timestamp}] Translation:")
            print(f"🔍 Auto-detected: {lang_info['name']}")
            print(f"{lang_info['flag']} {lang_info['name']}: {original_text}")
            print(f"🇺🇸 English: {english_text}")
            print("-" * 50)

def main():
    print("🎯 Simple Multi-Language Speech to English Converter")
    print("=" * 60)
    print("Choose your mode:")
    print("1. Hindi Only")
    print("2. Telugu Only") 
    print("3. Auto-detect (Hindi + Telugu)")
    
    choice = input("Enter choice (1-3): ").strip()
    
    try:
        if choice == "1":
            print("\n🟠 Starting Hindi-only mode...")
            converter = SimpleMultiLanguageConverter('hindi')
            converter.start_listening()
            
        elif choice == "2":
            print("\n🟡 Starting Telugu-only mode...")
            converter = SimpleMultiLanguageConverter('telugu')
            converter.start_listening()
            
        elif choice == "3":
            print("\n🌐 Starting Auto-detect mode...")
            converter = SimpleMultiLanguageConverter('both')
            converter.start_listening()
            
        else:
            print("❌ Invalid choice!")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Make sure you have installed:")
        print("   pip install SpeechRecognition googletrans==4.0.0-rc1 pyaudio")

if __name__ == "__main__":
    main()

# import speech_recognition as sr
# from googletrans import Translator
# import time

# class ImprovedMultiLanguageConverter:
#     def __init__(self, language_mode):
#         """
#         Improved converter with better language detection
#         language_mode: 'hindi', 'telugu', or 'both'
#         """
#         self.recognizer = sr.Recognizer()
#         self.translator = Translator()
#         self.microphone = sr.Microphone()
#         self.language_mode = language_mode
        
#         # Language configurations
#         self.languages = {
#             'hindi': {
#                 'code': 'hi-IN',
#                 'name': 'Hindi',
#                 'flag': '🟠',
#                 'translate_code': 'hi'
#             },
#             'telugu': {
#                 'code': 'te-IN', 
#                 'name': 'Telugu',
#                 'flag': '🟡',
#                 'translate_code': 'te'
#             }
#         }
        
#         # Calibrate microphone
#         print("🎙️ Calibrating microphone...")
#         with self.microphone as source:
#             self.recognizer.adjust_for_ambient_noise(source, duration=2)
#         print("✅ Microphone ready!")
        
#         # Show mode
#         if language_mode == 'both':
#             print("🌐 Mode: Auto-detect Telugu + Hindi")
#         else:
#             lang_info = self.languages[language_mode]
#             print(f"🎯 Mode: {lang_info['name']} Only")
    
#     def detect_language(self, text):
#         """
#         Detect if text is Hindi or Telugu using googletrans
#         """
#         try:
#             detected = self.translator.detect(text)
#             if detected.lang == 'hi':
#                 return 'hindi'
#             elif detected.lang == 'te':
#                 return 'telugu'
#             else:
#                 # If detection fails, try to identify based on script
#                 if any('\u0900' <= char <= '\u097F' for char in text):
#                     # Devanagari script range (Hindi)
#                     return 'hindi'
#                 elif any('\u0C00' <= char <= '\u0C7F' for char in text):
#                     # Telugu script range
#                     return 'telugu'
#         except:
#             pass
#         return None
    
#     def start_listening(self):
#         """Start listening and converting"""
#         if self.language_mode == 'both':
#             print("🎤 Listening for Telugu or Hindi speech...")
#         else:
#             lang_name = self.languages[self.language_mode]['name']
#             print(f"🎤 Listening for {lang_name} speech...")
        
#         print("Press Ctrl+C to stop\n")
        
#         consecutive_errors = 0
        
#         try:
#             while True:
#                 try:
#                     print("🗣️ Speak now...", end='\r')
                    
#                     with self.microphone as source:
#                         audio = self.recognizer.listen(source, timeout=2, phrase_time_limit=8)
                    
#                     print("🔄 Processing...     ")
                    
#                     # Process based on mode
#                     if self.language_mode == 'hindi':
#                         self._process_single_language(audio, 'hindi')
#                     elif self.language_mode == 'telugu':
#                         self._process_single_language(audio, 'telugu')
#                     else:  # both
#                         self._process_auto_detect_improved(audio)
                    
#                     consecutive_errors = 0
                    
#                 except sr.WaitTimeoutError:
#                     pass  # No speech - normal
#                 except sr.UnknownValueError:
#                     print("❓ Could not understand audio")
#                     consecutive_errors += 1
#                 except sr.RequestError as e:
#                     print(f"❌ Recognition error: {e}")
#                     consecutive_errors += 1
#                 except Exception as e:
#                     print(f"❌ Error: {e}")
#                     consecutive_errors += 1
                
#                 if consecutive_errors >= 5:
#                     print("⏳ Too many errors, waiting...")
#                     time.sleep(3)
#                     consecutive_errors = 0
                    
#         except KeyboardInterrupt:
#             print("\n🛑 Stopping...")
    
#     def _process_single_language(self, audio, lang_key):
#         """Process audio in single language mode"""
#         lang_info = self.languages[lang_key]
        
#         try:
#             # Force recognition in specific language
#             original_text = self.recognizer.recognize_google(
#                 audio, 
#                 language=lang_info['code']
#             )
            
#             if original_text and len(original_text.strip()) > 0:
#                 # Translate to English
#                 english_text = self.translator.translate(
#                     original_text,
#                     src=lang_info['translate_code'],
#                     dest='en'
#                 ).text
                
#                 # Display results
#                 timestamp = time.strftime("%H:%M:%S")
#                 print(f"\n[{timestamp}] Translation:")
#                 print(f"🎯 Mode: {lang_info['name']} Only")
#                 print(f"{lang_info['flag']} {lang_info['name']}: {original_text}")
#                 print(f"🇺🇸 English: {english_text}")
#                 print("-" * 50)
                
#         except Exception as e:
#             print(f"❌ {lang_info['name']} recognition failed")
    
#     def _process_auto_detect_improved(self, audio):
#         """Improved auto-detection using parallel recognition and language detection"""
#         results = {}
        
#         # Try both languages in parallel
#         for lang_key in ['hindi', 'telugu']:
#             try:
#                 lang_info = self.languages[lang_key]
#                 text = self.recognizer.recognize_google(
#                     audio, 
#                     language=lang_info['code']
#                 )
#                 if text and len(text.strip()) > 0:
#                     results[lang_key] = text
#             except:
#                 pass
        
#         if not results:
#             print("❓ Could not recognize speech in any language")
#             return
        
#         # If only one language succeeded, use that
#         if len(results) == 1:
#             detected_lang = list(results.keys())[0]
#             original_text = results[detected_lang]
#         else:
#             # Both languages returned results, need to determine which is correct
#             # Method 1: Use language detection on the recognized text
#             detected_lang = None
#             original_text = None
            
#             for lang_key, text in results.items():
#                 detected = self.detect_language(text)
#                 if detected == lang_key:
#                     # The detected language matches the recognition language
#                     detected_lang = lang_key
#                     original_text = text
#                     break
            
#             # Method 2: If detection failed, compare confidence by checking script
#             if not detected_lang:
#                 for lang_key, text in results.items():
#                     if lang_key == 'hindi':
#                         # Check for Devanagari script
#                         if any('\u0900' <= char <= '\u097F' for char in text):
#                             detected_lang = 'hindi'
#                             original_text = text
#                             break
#                     elif lang_key == 'telugu':
#                         # Check for Telugu script
#                         if any('\u0C00' <= char <= '\u0C7F' for char in text):
#                             detected_lang = 'telugu'
#                             original_text = text
#                             break
            
#             # Method 3: If still no detection, use the first result
#             if not detected_lang:
#                 detected_lang = list(results.keys())[0]
#                 original_text = results[detected_lang]
#                 print("⚠️ Language detection uncertain, using best guess")
        
#         if detected_lang and original_text:
#             lang_info = self.languages[detected_lang]
            
#             try:
#                 # Translate to English
#                 english_text = self.translator.translate(
#                     original_text,
#                     src=lang_info['translate_code'],
#                     dest='en'
#                 ).text
                
#                 # Display results
#                 timestamp = time.strftime("%H:%M:%S")
#                 print(f"\n[{timestamp}] Translation:")
#                 print(f"🔍 Auto-detected: {lang_info['name']}")
#                 print(f"{lang_info['flag']} {lang_info['name']}: {original_text}")
#                 print(f"🇺🇸 English: {english_text}")
                
#                 # Show alternative if both languages had results
#                 if len(results) > 1:
#                     other_lang = 'telugu' if detected_lang == 'hindi' else 'hindi'
#                     if other_lang in results:
#                         print(f"📝 Alternative ({self.languages[other_lang]['name']}): {results[other_lang]}")
                
#                 print("-" * 50)
#             except Exception as e:
#                 print(f"❌ Translation error: {e}")

# def main():
#     print("🎯 Improved Multi-Language Speech to English Converter")
#     print("=" * 60)
#     print("Choose your mode:")
#     print("1. Hindi Only")
#     print("2. Telugu Only") 
#     print("3. Auto-detect (Hindi + Telugu)")
    
#     choice = input("Enter choice (1-3): ").strip()
    
#     try:
#         if choice == "1":
#             print("\n🟠 Starting Hindi-only mode...")
#             converter = ImprovedMultiLanguageConverter('hindi')
#             converter.start_listening()
            
#         elif choice == "2":
#             print("\n🟡 Starting Telugu-only mode...")
#             converter = ImprovedMultiLanguageConverter('telugu')
#             converter.start_listening()
            
#         elif choice == "3":
#             print("\n🌐 Starting Auto-detect mode...")
#             converter = ImprovedMultiLanguageConverter('both')
#             converter.start_listening()
            
#         else:
#             print("❌ Invalid choice!")
            
#     except Exception as e:
#         print(f"❌ Error: {e}")
#         print("💡 Make sure you have installed:")
#         print("   pip install SpeechRecognition googletrans==4.0.0-rc1 pyaudio")

# if __name__ == "__main__":
#     main()