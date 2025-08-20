# Git Setup Guide: Push Khmer VITS to GitHub

This guide shows you how to push your Khmer VITS TTS code to the GitHub repository: https://github.com/xinal88/finetune_KhmerViTS

## 🔧 Prerequisites

1. **Git installed** on your system
2. **GitHub account** with access to the repository
3. **Personal Access Token** or SSH key configured

## 📋 Step-by-Step Instructions

### Step 1: Initialize Git Repository (if not already done)

```bash
cd VITS-fast-fine-tuning
git init
```

### Step 2: Add Remote Repository

```bash
git remote add origin https://github.com/xinal88/finetune_KhmerViTS.git
```

### Step 3: Create .gitignore File

Create a `.gitignore` file to exclude unnecessary files:

```bash
# Create .gitignore
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Training outputs
logs/
*.pth
*.pt
*.ckpt
final_annotation_*.txt

# Dataset (optional - you may want to include or exclude)
km_kh_male/
*.wav

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Tensorboard
events.out.tfevents.*

# Temporary files
*.tmp
*.temp
EOF
```

### Step 4: Add Files to Git

```bash
# Add all Khmer-specific files
git add text/khmer.py
git add text/cleaners.py
git add text/symbols.py
git add configs/khmer_finetune.json
git add preprocess_khmer_standalone.py
git add train_khmer.py
git add inference_khmer.py
git add train_khmer_quickstart.bat
git add KHMER_TTS_COMPLETE_GUIDE.md
git add KHMER_TRAINING_GUIDE.md
git add GIT_SETUP_GUIDE.md
git add .gitignore

# Add other essential files
git add requirements.txt
git add README.md
```

### Step 5: Commit Changes

```bash
git commit -m "Add Khmer VITS TTS implementation

- Add Khmer text processing module (text/khmer.py)
- Update text cleaners with khmer_cleaners function
- Add Khmer Unicode symbols support
- Create Khmer-specific configuration file
- Add standalone preprocessing script for Khmer dataset
- Add training script optimized for Khmer TTS
- Add inference script for testing Khmer models
- Add comprehensive documentation and guides
- Add automated setup script for Windows

Features:
- Support for 2906+ Khmer audio-text pairs
- Full Khmer Unicode character set
- Automatic text normalization and cleaning
- Single-speaker optimization
- GPU acceleration with mixed precision
- TensorBoard monitoring
- Automatic checkpointing"
```

### Step 6: Push to GitHub

#### Option A: Using HTTPS (requires Personal Access Token)

```bash
git branch -M main
git push -u origin main
```

#### Option B: Using SSH (if SSH key is configured)

```bash
git remote set-url origin git@github.com:xinal88/finetune_KhmerViTS.git
git branch -M main
git push -u origin main
```

## 🔐 Authentication Setup

### Option 1: Personal Access Token (Recommended)

1. Go to GitHub → Settings → Developer settings → Personal access tokens
2. Generate new token with `repo` permissions
3. Use token as password when prompted during push

### Option 2: SSH Key Setup

```bash
# Generate SSH key (if you don't have one)
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add SSH key to ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Copy public key to clipboard
cat ~/.ssh/id_ed25519.pub
```

Then add the public key to GitHub → Settings → SSH and GPG keys

## 📁 Repository Structure After Push

```
finetune_KhmerViTS/
├── text/
│   ├── khmer.py                    # NEW: Khmer text processing
│   ├── cleaners.py                 # UPDATED: Added khmer_cleaners
│   └── symbols.py                  # UPDATED: Added Khmer symbols
├── configs/
│   └── khmer_finetune.json         # NEW: Khmer model configuration
├── preprocess_khmer_standalone.py  # NEW: Khmer preprocessing
├── train_khmer.py                  # NEW: Khmer training script
├── inference_khmer.py              # NEW: Khmer inference script
├── train_khmer_quickstart.bat      # NEW: Automated setup
├── KHMER_TTS_COMPLETE_GUIDE.md     # NEW: Complete guide
├── KHMER_TRAINING_GUIDE.md         # NEW: Training guide
├── GIT_SETUP_GUIDE.md              # NEW: This guide
├── .gitignore                      # NEW: Git ignore rules
└── README.md                       # UPDATED: With Khmer info
```

## 🔄 Future Updates

### To push additional changes:

```bash
# Make your changes, then:
git add .
git commit -m "Your commit message"
git push origin main
```

### To pull latest changes:

```bash
git pull origin main
```

## 🚨 Troubleshooting

### Issue: Authentication Failed
```bash
# Solution: Use Personal Access Token
git config --global credential.helper store
# Then push again and enter token when prompted
```

### Issue: Repository Already Exists
```bash
# Solution: Pull first, then push
git pull origin main --allow-unrelated-histories
git push origin main
```

### Issue: Large Files
```bash
# If dataset files are too large, use Git LFS
git lfs install
git lfs track "*.wav"
git add .gitattributes
git commit -m "Add Git LFS for audio files"
```

## 📝 Recommended Commit Messages

- `feat: add Khmer text processing module`
- `feat: implement Khmer TTS training pipeline`
- `docs: add comprehensive Khmer TTS guide`
- `fix: resolve text encoding issues`
- `refactor: optimize Khmer preprocessing`
- `test: add Khmer model inference tests`

## 🎯 Next Steps After Push

1. **Create README**: Update repository README with Khmer TTS information
2. **Add Issues**: Create GitHub issues for future improvements
3. **Documentation**: Ensure all guides are up-to-date
4. **Releases**: Tag stable versions for easy access
5. **Collaboration**: Invite collaborators if needed

---

**Your Khmer VITS TTS code is ready to be pushed to GitHub!** 🚀

Follow the steps above to share your implementation with the community.