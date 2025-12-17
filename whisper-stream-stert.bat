chcp 65001

set "dir=debateapp\whisper.cpp\whisper.cpp"
cd %dir%

.\build\bin\Release\whisper-stream.exe -m .\models\ggml-base.bin -l ja -mt 64 --step 1500 --length 10000 --keep 1000 
