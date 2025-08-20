@echo off
echo ========================================
echo Khmer VITS TTS Training - Quick Start
echo ========================================

echo.
echo Step 1: Setting up monotonic alignment...
cd monotonic_align
python setup.py build_ext --inplace
if %errorlevel% neq 0 (
    echo ERROR: Failed to build monotonic alignment
    pause
    exit /b 1
)
cd ..

echo.
echo Step 2: Preprocessing Khmer dataset...
python preprocess_khmer.py --dataset_path km_kh_male --config_path configs/khmer_finetune.json
if %errorlevel% neq 0 (
    echo ERROR: Failed to preprocess dataset
    pause
    exit /b 1
)

echo.
echo Step 3: Creating model directory...
mkdir logs\khmer_model 2>nul

echo.
echo Step 4: Starting training...
echo Training will begin now. You can monitor progress with TensorBoard:
echo   tensorboard --logdir logs/khmer_model
echo.
echo Press Ctrl+C to stop training at any time.
echo.

python train_khmer.py -c configs/khmer_finetune.json -m logs/khmer_model

echo.
echo Training completed! Check logs/khmer_model/ for your trained model.
echo.
echo To test your model, run:
echo   python inference_khmer.py -t "សួស្តី" -m logs/khmer_model/G_latest.pth -c logs/khmer_model/config.json
echo.
pause