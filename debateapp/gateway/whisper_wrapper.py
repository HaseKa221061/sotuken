import asyncio
import os

# debateapp ディレクトリ
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# whisper.cpp ディレクトリ
WHISPER_DIR = os.path.join(BASE_DIR, "whisper.cpp")

async def start_whisper():
    return await asyncio.create_subprocess_exec(
        os.path.join(
            WHISPER_DIR,
            "build", "bin", "Release", "whisper-stream.exe"
        ),

        # === 個別実行時と同じオプション ===
        "-m", os.path.join(WHISPER_DIR, "models", "ggml-base.bin"),
        "-l", "ja",
        "--step", "1500",
        "--length", "10000",
        "--keep", "1000",

        # === 重要 ===
        cwd=WHISPER_DIR,  # cd .\whisper.cpp と同じ

        stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )
