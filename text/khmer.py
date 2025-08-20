"""
Khmer text processing for VITS TTS
"""
import re
import unicodedata

# Khmer Unicode ranges
KHMER_CONSONANTS = 'កខគឃងចឆជឈញដឋឌឍណតថទធនបផពភមយរលវសហឡអ'
KHMER_VOWELS = 'ាិីឹឺុូួើឿៀេែៃោៅ'
KHMER_SUBSCRIPTS = '្'
KHMER_DIACRITICS = '់័៌៍៎៏័៑្'
KHMER_DIGITS = '០១២៣៤៥៦៧៨៩'
KHMER_PUNCTUATION = '។៕៖ៗ៘៙៚៛ៜ៝៞៟'

def normalize_khmer_text(text):
    """
    Normalize Khmer text by:
    1. Converting to NFC normalization
    2. Removing extra whitespace
    3. Standardizing punctuation
    """
    # Unicode normalization
    text = unicodedata.normalize('NFC', text)
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    
    # Standardize punctuation
    text = text.replace('។', '.')
    text = text.replace('៕', '!')
    text = text.replace('៖', ':')
    text = text.replace('ៗ', '?')
    
    return text

def khmer_to_phoneme(text):
    """
    Simple Khmer to phoneme conversion
    This is a basic implementation - for production use, 
    consider using a proper Khmer G2P system
    """
    # For now, we'll keep the Khmer characters as they are
    # and let the model learn the pronunciation directly
    text = normalize_khmer_text(text)
    
    # Add sentence ending if not present
    if not text.endswith(('.', '!', '?')):
        text += '.'
    
    return text

def is_khmer_text(text):
    """Check if text contains Khmer characters"""
    khmer_chars = KHMER_CONSONANTS + KHMER_VOWELS + KHMER_SUBSCRIPTS + KHMER_DIACRITICS
    return any(char in khmer_chars for char in text)

def clean_khmer_text(text):
    """Clean Khmer text for TTS processing"""
    # Remove language tags if present
    text = re.sub(r'\[KM\]', '', text)
    text = re.sub(r'\[/KM\]', '', text)
    
    # Normalize the text
    text = normalize_khmer_text(text)
    
    # Convert to phonemes
    text = khmer_to_phoneme(text)
    
    return text