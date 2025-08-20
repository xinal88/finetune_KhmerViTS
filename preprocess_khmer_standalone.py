import os
import json
import sys
import argparse
import re
import unicodedata
from pathlib import Path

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

def clean_khmer_text(text):
    """Clean Khmer text for TTS processing"""
    # Remove language tags if present
    text = re.sub(r'\[KM\]', '', text)
    text = re.sub(r'\[/KM\]', '', text)
    
    # Normalize the text
    text = normalize_khmer_text(text)
    
    # Add sentence ending if not present
    if not text.endswith(('.', '!', '?')):
        text += '.'
    
    return text

def preprocess_khmer_dataset(dataset_path, config_path, output_dir="."):
    """
    Preprocess Khmer dataset for VITS training
    
    Args:
        dataset_path: Path to the km_kh_male directory
        config_path: Path to the khmer_finetune.json config file
        output_dir: Output directory for processed files
    """
    
    # Read the line_index.tsv file
    tsv_file = os.path.join(dataset_path, "line_index.tsv")
    if not os.path.exists(tsv_file):
        raise FileNotFoundError(f"Dataset file not found: {tsv_file}")
    
    print(f"Reading dataset from: {tsv_file}")
    
    # Read and parse the TSV file
    annotations = []
    with open(tsv_file, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
                
            # Split by tabs - format: filename\t\tkhmer_text
            parts = line.split('\t')
            if len(parts) >= 3:
                filename = parts[0]
                text = parts[2]  # Skip the empty middle column
                
                # Construct full path to audio file
                audio_path = os.path.join(dataset_path, "wavs", f"{filename}.wav")
                
                # Check if audio file exists
                if os.path.exists(audio_path):
                    # Format: audio_path|speaker_id|text
                    annotations.append(f"{audio_path}|0|{text}")
                else:
                    print(f"Warning: Audio file not found: {audio_path}")
            else:
                print(f"Warning: Invalid line format at line {line_num}: {line}")
    
    print(f"Found {len(annotations)} valid audio-text pairs")
    
    if len(annotations) == 0:
        raise ValueError("No valid annotations found!")
    
    # Load config file
    with open(config_path, 'r', encoding='utf-8') as f:
        config = json.load(f)
    
    # Split data into train/validation (90/10 split)
    split_idx = int(len(annotations) * 0.9)
    train_annotations = annotations[:split_idx]
    val_annotations = annotations[split_idx:]
    
    print(f"Train samples: {len(train_annotations)}")
    print(f"Validation samples: {len(val_annotations)}")
    
    # Clean the text using Khmer text processing
    cleaned_train_annotations = []
    cleaned_val_annotations = []
    
    print("Cleaning training annotations...")
    for annotation in train_annotations:
        path, speaker, txt = annotation.split("|")
        if len(txt) > 150:  # Skip very long texts
            continue
        try:
            # Use Khmer-specific cleaning
            cleaned_text = clean_khmer_text(txt)
            cleaned_text += "\n" if not cleaned_text.endswith("\n") else ""
            cleaned_train_annotations.append(f"{path}|{speaker}|{cleaned_text}")
        except Exception as e:
            print(f"Warning: Failed to clean text '{txt}': {e}")
            continue
    
    print("Cleaning validation annotations...")
    for annotation in val_annotations:
        path, speaker, txt = annotation.split("|")
        if len(txt) > 150:  # Skip very long texts
            continue
        try:
            # Use Khmer-specific cleaning
            cleaned_text = clean_khmer_text(txt)
            cleaned_text += "\n" if not cleaned_text.endswith("\n") else ""
            cleaned_val_annotations.append(f"{path}|{speaker}|{cleaned_text}")
        except Exception as e:
            print(f"Warning: Failed to clean text '{txt}': {e}")
            continue
    
    # Save training annotations
    train_file = os.path.join(output_dir, "final_annotation_train.txt")
    with open(train_file, 'w', encoding='utf-8') as f:
        for annotation in cleaned_train_annotations:
            f.write(annotation)
    
    # Save validation annotations
    val_file = os.path.join(output_dir, "final_annotation_val.txt")
    with open(val_file, 'w', encoding='utf-8') as f:
        for annotation in cleaned_val_annotations:
            f.write(annotation)
    
    print(f"Saved training annotations to: {train_file}")
    print(f"Saved validation annotations to: {val_file}")
    print(f"Final training samples: {len(cleaned_train_annotations)}")
    print(f"Final validation samples: {len(cleaned_val_annotations)}")
    
    return len(cleaned_train_annotations), len(cleaned_val_annotations)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Preprocess Khmer dataset for VITS training")
    parser.add_argument("--dataset_path", default="km_kh_male", 
                       help="Path to the Khmer dataset directory")
    parser.add_argument("--config_path", default="configs/khmer_finetune.json",
                       help="Path to the config file")
    parser.add_argument("--output_dir", default=".",
                       help="Output directory for processed files")
    
    args = parser.parse_args()
    
    try:
        train_count, val_count = preprocess_khmer_dataset(
            args.dataset_path, 
            args.config_path, 
            args.output_dir
        )
        print("\nPreprocessing completed successfully!")
        print(f"Ready for training with {train_count} training samples and {val_count} validation samples")
        
    except Exception as e:
        print(f"\nError during preprocessing: {e}")
        sys.exit(1)