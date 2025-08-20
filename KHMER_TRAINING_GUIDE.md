# Khmer VITS TTS Training Guide

This guide will walk you through the complete process of training a VITS TTS model for Khmer language using your dataset.

## Prerequisites

1. **Python Environment**: Python 3.8+ with CUDA support
2. **GPU**: NVIDIA GPU with at least 8GB VRAM (recommended)
3. **Dependencies**: Install required packages

```bash
cd VITS-fast-fine-tuning
pip install -r requirements.txt
```

## Dataset Structure

Your Khmer dataset is already properly organized:
```
km_kh_male/
├── line_index.tsv          # Text annotations (filename\t\tkhmer_text)
└── wavs/                   # Audio files (.wav format)
    ├── khm_0308_0011865648.wav
    ├── khm_0308_0032157149.wav
    └── ... (140+ audio files)
```

## Step-by-Step Training Process

### Step 1: Setup Monotonic Alignment

First, compile the monotonic alignment module:

```bash
cd monotonic_align
python setup.py build_ext --inplace
cd ..
```

### Step 2: Preprocess the Dataset

Run the Khmer preprocessing script to prepare your data:

```bash
python preprocess_khmer.py --dataset_path km_kh_male --config_path configs/khmer_finetune.json
```

This will:
- Parse your `line_index.tsv` file
- Clean and normalize Khmer text
- Split data into training (90%) and validation (10%) sets
- Generate `final_annotation_train.txt` and `final_annotation_val.txt`

Expected output:
```
Found 140+ valid audio-text pairs
Train samples: 126
Validation samples: 14
✅ Preprocessing completed successfully!
```

### Step 3: Download Pretrained Model (Optional but Recommended)

For faster convergence, download a pretrained multilingual model:

```bash
# Create pretrained_models directory
mkdir pretrained_models

# Download pretrained model (example - trilingual model)
# You can use wget or download manually from HuggingFace
wget https://huggingface.co/spaces/Plachta/VITS-Umamusume-voice-synthesizer/resolve/main/pretrained_models/G_trilingual.pth -O pretrained_models/G_0.pth
```

### Step 4: Start Training

#### Option A: Training from Scratch
```bash
python train_khmer.py -c configs/khmer_finetune.json -m logs/khmer_model
```

#### Option B: Training with Pretrained Model (Recommended)
```bash
python train_khmer.py -c configs/khmer_finetune.json -m logs/khmer_model --pretrained pretrained_models/G_0.pth
```

#### Option C: Resume Training from Checkpoint
```bash
python train_khmer.py -c configs/khmer_finetune.json -m logs/khmer_model -r logs/khmer_model/G_10000.pth
```

### Step 5: Monitor Training

Training progress can be monitored using TensorBoard:

```bash
tensorboard --logdir logs/khmer_model
```

Open your browser and go to `http://localhost:6006` to view:
- Loss curves (Generator and Discriminator losses)
- Audio samples during training
- Mel-spectrogram visualizations

### Step 6: Training Configuration

Key training parameters in `configs/khmer_finetune.json`:

```json
{
  "train": {
    "epochs": 10000,           # Maximum epochs
    "batch_size": 16,          # Adjust based on GPU memory
    "learning_rate": 0.0002,   # Learning rate
    "eval_interval": 100,      # Evaluation frequency
    "log_interval": 10         # Logging frequency
  }
}
```

**Training Tips:**
- **Batch Size**: Reduce to 8 or 4 if you encounter GPU memory issues
- **Training Time**: Expect 2-6 hours depending on your GPU and dataset size
- **Checkpoints**: Models are saved every 100 steps in `logs/khmer_model/`

### Step 7: Test the Trained Model

Once training is complete, test your model:

```bash
python inference_khmer.py \
  -t "សួស្តី ខ្ញុំជាម៉ូដែល VITS សម្រាប់ភាសាខ្មែរ" \
  -m logs/khmer_model/G_10000.pth \
  -c logs/khmer_model/config.json \
  -o test_output.wav
```

This will generate `test_output.wav` with synthesized Khmer speech.

## Training Stages and Expected Results

### Stage 1: Initial Training (0-1000 steps)
- High losses, poor audio quality
- Model learns basic phoneme mappings

### Stage 2: Convergence (1000-5000 steps)
- Losses stabilize
- Audio becomes more intelligible
- Mel-spectrograms show clearer patterns

### Stage 3: Fine-tuning (5000+ steps)
- Minor improvements in quality
- Better prosody and naturalness

## Troubleshooting

### Common Issues:

1. **CUDA Out of Memory**
   ```
   Solution: Reduce batch_size in config from 16 to 8 or 4
   ```

2. **Text Processing Errors**
   ```
   Check that Khmer text is properly encoded in UTF-8
   Verify that khmer_cleaners is working correctly
   ```

3. **Poor Audio Quality**
   ```
   - Train for more steps (10000+)
   - Check audio file quality in dataset
   - Ensure consistent sampling rate (22050 Hz)
   ```

4. **Training Stops/Crashes**
   ```
   - Check GPU memory usage
   - Verify all audio files are accessible
   - Resume from last checkpoint
   ```

## Model Files

After successful training, you'll have:

```
logs/khmer_model/
├── config.json              # Model configuration
├── G_latest.pth             # Latest generator checkpoint
├── D_latest.pth             # Latest discriminator checkpoint
├── G_10000.pth              # Generator at step 10000
├── events.out.tfevents.*    # TensorBoard logs
└── train.log                # Training logs
```

## Performance Optimization

### For Better Quality:
1. **More Training Data**: Add more diverse Khmer audio samples
2. **Longer Training**: Train for 15000-20000 steps
3. **Data Quality**: Ensure clean, high-quality audio recordings
4. **Text Normalization**: Improve Khmer text preprocessing

### For Faster Training:
1. **Pretrained Models**: Always use pretrained weights when available
2. **Mixed Precision**: Enable fp16_run in config (already enabled)
3. **Multiple GPUs**: Use multiple GPUs for distributed training

## Next Steps

1. **Evaluate Model**: Test with various Khmer texts
2. **Fine-tune**: Adjust hyperparameters based on results
3. **Deploy**: Use the trained model in your TTS application
4. **Expand**: Add more speakers or improve text processing

## File Summary

Created files for Khmer TTS:
- `text/khmer.py` - Khmer text processing
- `text/cleaners.py` - Updated with khmer_cleaners
- `text/symbols.py` - Updated with Khmer characters
- `configs/khmer_finetune.json` - Khmer-specific configuration
- `preprocess_khmer.py` - Dataset preprocessing script
- `train_khmer.py` - Training script
- `inference_khmer.py` - Inference script
- `KHMER_TRAINING_GUIDE.md` - This guide

Happy training! 🎉