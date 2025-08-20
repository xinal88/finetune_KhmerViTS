# Complete Khmer VITS TTS Training Guide

## 🎯 Overview

This guide provides everything you need to train a VITS TTS model for Khmer language using your dataset of 2906 audio-text pairs.

## 📊 Dataset Summary

- **Total samples**: 2906 audio-text pairs
- **Training samples**: 2612 (90%)
- **Validation samples**: 291 (10%)
- **Audio format**: WAV files at 22050 Hz
- **Text**: Khmer script (Unicode)

## 🚀 Quick Start (Recommended)

### Option 1: Automated Setup
```bash
cd VITS-fast-fine-tuning
train_khmer_quickstart.bat
```

### Option 2: Manual Step-by-Step

#### Step 1: Install Dependencies
```bash
pip install torch torchvision torchaudio
pip install librosa scipy numpy matplotlib tensorboard
pip install unidecode
```

#### Step 2: Setup Monotonic Alignment
```bash
cd monotonic_align
python setup.py build_ext --inplace
cd ..
```

#### Step 3: Preprocess Dataset
```bash
python preprocess_khmer_standalone.py --dataset_path km_kh_male --config_path configs/khmer_finetune.json
```

#### Step 4: Start Training
```bash
python train_khmer.py -c configs/khmer_finetune.json -m logs/khmer_model
```

#### Step 5: Monitor Training
```bash
tensorboard --logdir logs/khmer_model
```
Open http://localhost:6006 in your browser

#### Step 6: Test Model
```bash
python inference_khmer.py -t "សួស្តី ខ្ញុំជាម៉ូដែល VITS" -m logs/khmer_model/G_10000.pth -c logs/khmer_model/config.json -o test.wav
```

## 📁 Created Files Summary

### Core Files:
1. **`text/khmer.py`** - Khmer text processing module
2. **`configs/khmer_finetune.json`** - Khmer-specific model configuration
3. **`preprocess_khmer_standalone.py`** - Dataset preprocessing script
4. **`train_khmer.py`** - Training script
5. **`inference_khmer.py`** - Inference script for testing

### Helper Files:
6. **`train_khmer_quickstart.bat`** - Automated setup script
7. **`KHMER_TRAINING_GUIDE.md`** - Detailed training guide

## ⚙️ Configuration Details

### Model Configuration (`configs/khmer_finetune.json`):
```json
{
  "train": {
    "epochs": 10000,
    "batch_size": 16,
    "learning_rate": 0.0002,
    "eval_interval": 100
  },
  "data": {
    "text_cleaners": ["khmer_cleaners"],
    "sampling_rate": 22050,
    "n_speakers": 1
  },
  "symbols": ["_", ",", ".", "!", "?", "-", "~", "…", "ក", "ខ", "គ", ...]
}
```

### Key Features:
- **Khmer Unicode Support**: Full Khmer character set included
- **Text Normalization**: Automatic Khmer text cleaning
- **Single Speaker**: Optimized for your male Khmer voice
- **GPU Training**: CUDA acceleration enabled

## 🔧 Training Process

### Expected Timeline:
- **Setup**: 5-10 minutes
- **Preprocessing**: 2-3 minutes
- **Training**: 2-6 hours (depending on GPU)

### Training Stages:
1. **Steps 0-1000**: Initial learning, high losses
2. **Steps 1000-5000**: Convergence, improving quality
3. **Steps 5000+**: Fine-tuning, best quality

### Monitoring:
- **TensorBoard**: Real-time loss curves and audio samples
- **Console**: Training progress and metrics
- **Checkpoints**: Saved every 100 steps

## 📈 Performance Tips

### For Better Quality:
1. **Train Longer**: 15000-20000 steps for best results
2. **Clean Data**: Ensure high-quality audio recordings
3. **Consistent Format**: All audio at 22050 Hz sampling rate

### For Faster Training:
1. **Reduce Batch Size**: If GPU memory issues, use batch_size: 8 or 4
2. **Use Pretrained Model**: Download multilingual VITS model as starting point
3. **Multiple GPUs**: Automatic multi-GPU support included

## 🎵 Testing Your Model

### Basic Test:
```bash
python inference_khmer.py \
  -t "សួស្តី ខ្ញុំជាម៉ូដែល VITS សម្រាប់ភាសាខ្មែរ" \
  -m logs/khmer_model/G_latest.pth \
  -c logs/khmer_model/config.json \
  -o hello_khmer.wav
```

### Test Different Texts:
```bash
# Short greeting
python inference_khmer.py -t "សួស្តី" -m logs/khmer_model/G_latest.pth -c logs/khmer_model/config.json -o greeting.wav

# Longer sentence
python inference_khmer.py -t "ខ្ញុំចង់រៀនភាសាខ្មែរ" -m logs/khmer_model/G_latest.pth -c logs/khmer_model/config.json -o learning.wav
```

## 🛠️ Troubleshooting

### Common Issues:

#### 1. CUDA Out of Memory
```json
// In configs/khmer_finetune.json, reduce:
"batch_size": 8  // or 4
```

#### 2. Poor Audio Quality
- Train for more steps (15000+)
- Check original audio quality
- Ensure consistent sampling rate

#### 3. Training Crashes
- Check GPU memory usage
- Verify all audio files are accessible
- Resume from last checkpoint

#### 4. Text Processing Errors
- Ensure UTF-8 encoding
- Check Khmer text formatting
- Verify character set coverage

## 📊 Expected Results

### After 5000 Steps:
- Clear, intelligible Khmer speech
- Good pronunciation of common words
- Natural rhythm and timing

### After 10000+ Steps:
- High-quality, natural-sounding speech
- Accurate pronunciation
- Good prosody and intonation

## 🔄 Next Steps

1. **Evaluate**: Test with various Khmer texts
2. **Fine-tune**: Adjust hyperparameters if needed
3. **Deploy**: Integrate into your TTS application
4. **Expand**: Add more speakers or improve text processing

## 📝 File Structure After Training

```
VITS-fast-fine-tuning/
├── configs/
│   └── khmer_finetune.json
├── text/
│   └── khmer.py
├── logs/khmer_model/
│   ├── config.json
│   ├── G_latest.pth          # Latest generator
│   ├── D_latest.pth          # Latest discriminator
│   ├── G_10000.pth           # Checkpoint at step 10000
│   └── events.out.tfevents.* # TensorBoard logs
├── final_annotation_train.txt
├── final_annotation_val.txt
├── preprocess_khmer_standalone.py
├── train_khmer.py
├── inference_khmer.py
└── train_khmer_quickstart.bat
```

## 🎉 Success Indicators

✅ **Preprocessing completed**: 2612 training samples ready  
✅ **Training started**: Loss curves visible in TensorBoard  
✅ **Model converging**: Generator loss decreasing  
✅ **Audio generated**: Clear Khmer speech output  
✅ **Quality improving**: Natural-sounding pronunciation  

## 💡 Pro Tips

1. **Monitor TensorBoard**: Watch loss curves and listen to generated samples
2. **Save Checkpoints**: Keep multiple checkpoints for comparison
3. **Test Regularly**: Generate samples every 1000 steps to track progress
4. **Backup Models**: Save your best models to prevent data loss
5. **Document Results**: Keep notes on what works best for your voice

---

**Ready to start training your Khmer TTS model!** 🚀

Run `train_khmer_quickstart.bat` to begin, or follow the manual steps above.

For questions or issues, refer to the troubleshooting section or check the training logs.