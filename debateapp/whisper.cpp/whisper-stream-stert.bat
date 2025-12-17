REM call "%~dp0venv\Scripts\activate.bat"
chcp 65001
cd .\whisper.cpp

.\build\bin\Release\whisper-stream.exe -m .\models\ggml-base.bin -l ja --step 1500 --length 10000 --keep 1000 
