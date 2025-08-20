@echo off
echo ========================================
echo Push Khmer VITS to GitHub Repository
echo ========================================

echo.
echo Repository: https://github.com/xinal88/finetune_KhmerViTS
echo.

echo Step 1: Initialize Git repository...
git init
if %errorlevel% neq 0 (
    echo Git init failed. Make sure Git is installed.
    pause
    exit /b 1
)

echo.
echo Step 2: Add remote repository...
git remote add origin https://github.com/xinal88/finetune_KhmerViTS.git
if %errorlevel% neq 0 (
    echo Remote already exists, updating...
    git remote set-url origin https://github.com/xinal88/finetune_KhmerViTS.git
)

echo.
echo Step 3: Adding Khmer VITS files...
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
git add push_to_github.bat
git add .gitignore

echo Adding other essential files...
git add requirements.txt
git add README.md
git add *.py
git add *.json

echo.
echo Step 4: Committing changes...
git commit -m "Add Khmer VITS TTS implementation

- Add Khmer text processing module (text/khmer.py)
- Update text cleaners with khmer_cleaners function  
- Add Khmer Unicode symbols support
- Create Khmer-specific configuration file
- Add standalone preprocessing script for Khmer dataset
- Add training script optimized for Khmer TTS
- Add inference script for testing Khmer models
- Add comprehensive documentation and guides
- Add automated setup scripts

Features:
- Support for 2906+ Khmer audio-text pairs
- Full Khmer Unicode character set
- Automatic text normalization and cleaning
- Single-speaker optimization
- GPU acceleration with mixed precision
- TensorBoard monitoring
- Automatic checkpointing

Dataset processed: 2612 training samples, 291 validation samples"

if %errorlevel% neq 0 (
    echo Commit failed. Check if there are changes to commit.
    pause
    exit /b 1
)

echo.
echo Step 5: Setting main branch...
git branch -M main

echo.
echo Step 6: Pushing to GitHub...
echo.
echo IMPORTANT: You will be prompted for your GitHub credentials.
echo Use your GitHub username and Personal Access Token (not password).
echo.
echo To create a Personal Access Token:
echo 1. Go to GitHub.com → Settings → Developer settings → Personal access tokens
echo 2. Generate new token with 'repo' permissions
echo 3. Use the token as your password when prompted
echo.
pause

git push -u origin main

if %errorlevel% equ 0 (
    echo.
    echo ========================================
    echo SUCCESS! Your Khmer VITS code has been pushed to GitHub!
    echo.
    echo Repository URL: https://github.com/xinal88/finetune_KhmerViTS
    echo.
    echo Next steps:
    echo 1. Visit the repository to verify all files are uploaded
    echo 2. Update the README.md with Khmer TTS information
    echo 3. Create releases for stable versions
    echo 4. Share with the community!
    echo ========================================
) else (
    echo.
    echo Push failed. Common solutions:
    echo 1. Check your internet connection
    echo 2. Verify GitHub credentials (use Personal Access Token)
    echo 3. Make sure you have access to the repository
    echo 4. Try: git pull origin main --allow-unrelated-histories
    echo    Then: git push origin main
)

echo.
pause