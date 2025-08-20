import os
import json
import torch
import argparse
import numpy as np
from scipy.io.wavfile import write
import text
from models import SynthesizerTrn
import utils
import commons

def get_text(text_input, hps):
    """Convert text to sequence of IDs"""
    text_norm = text.text_to_sequence(text_input, hps.symbols, hps.data.text_cleaners)
    if hps.data.add_blank:
        text_norm = commons.intersperse(text_norm, 0)
    text_norm = torch.LongTensor(text_norm)
    return text_norm

def inference(text_input, model_path, config_path, output_path="output.wav", speaker_id=0):
    """
    Perform TTS inference with trained Khmer model
    
    Args:
        text_input: Khmer text to synthesize
        model_path: Path to trained model checkpoint
        config_path: Path to model config file
        output_path: Output audio file path
        speaker_id: Speaker ID (default 0 for single speaker)
    """
    
    # Load config
    with open(config_path, 'r', encoding='utf-8') as f:
        config = json.load(f)
    
    hps = utils.HParams(**config)
    
    # Load model
    net_g = SynthesizerTrn(
        len(hps.symbols),
        hps.data.filter_length // 2 + 1,
        hps.train.segment_size // hps.data.hop_length,
        n_speakers=hps.data.n_speakers,
        **hps.model)
    
    # Load checkpoint
    checkpoint = torch.load(model_path, map_location='cpu')
    if 'model' in checkpoint:
        net_g.load_state_dict(checkpoint['model'])
    else:
        net_g.load_state_dict(checkpoint)
    
    net_g.eval()
    
    # Move to GPU if available
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    net_g = net_g.to(device)
    
    print(f"Model loaded on: {device}")
    print(f"Input text: {text_input}")
    
    # Convert text to sequence
    stn_tst = get_text(text_input, hps)
    
    with torch.no_grad():
        x_tst = stn_tst.unsqueeze(0).to(device)
        x_tst_lengths = torch.LongTensor([stn_tst.size(0)]).to(device)
        sid = torch.LongTensor([speaker_id]).to(device)
        
        # Generate audio
        audio = net_g.infer(x_tst, x_tst_lengths, sid=sid, noise_scale=0.667, 
                           noise_scale_w=0.8, length_scale=1.0)[0][0,0].data.cpu().float().numpy()
    
    # Save audio
    write(output_path, hps.data.sampling_rate, audio)
    print(f"Audio saved to: {output_path}")
    
    return audio

def main():
    parser = argparse.ArgumentParser(description="Khmer TTS Inference")
    parser.add_argument('-t', '--text', type=str, required=True,
                       help='Khmer text to synthesize')
    parser.add_argument('-m', '--model', type=str, required=True,
                       help='Path to trained model checkpoint')
    parser.add_argument('-c', '--config', type=str, required=True,
                       help='Path to model config file')
    parser.add_argument('-o', '--output', type=str, default='output_khmer.wav',
                       help='Output audio file path')
    parser.add_argument('-s', '--speaker', type=int, default=0,
                       help='Speaker ID')
    
    args = parser.parse_args()
    
    # Perform inference
    try:
        audio = inference(args.text, args.model, args.config, args.output, args.speaker)
        print(f"✅ Successfully generated audio for: '{args.text}'")
        print(f"Audio length: {len(audio)/22050:.2f} seconds")
    except Exception as e:
        print(f"❌ Error during inference: {e}")

if __name__ == "__main__":
    main()