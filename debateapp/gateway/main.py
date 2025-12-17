from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import asyncio
from whisper_wrapper import start_whisper

app = FastAPI()


@app.websocket("/ws/stream")
async def websocket_stt(ws: WebSocket):
    await ws.accept()
    print("WebSocket connected")

    # whisper-stream 起動
    proc = await start_whisper()
    print("whisper-stream started, pid =", proc.pid)

    async def read_whisper_stdout():
        """
        whisper-stream の stdout を読み取り、
        認識結果をそのままブラウザへ返す
        """
        try:
            while True:
                line = await proc.stdout.readline()
                if not line:
                    break

                text = line.decode("utf-8", errors="ignore").strip()
                if text:
                    await ws.send_text(text)
        except Exception as e:
            print("stdout read error:", e)

    # stdout 読み取りを別タスクで開始
    stdout_task = asyncio.create_task(read_whisper_stdout())

    try:
        # ブラウザ → whisper-stream（音声）
        while True:
            audio = await ws.receive_bytes()
            proc.stdin.write(audio)
            await proc.stdin.drain()

    except WebSocketDisconnect:
        print("WebSocket disconnected")

    except Exception as e:
        print("WebSocket error:", e)

    finally:
        # 後始末（重要）
        stdout_task.cancel()

        if proc.stdin:
            proc.stdin.close()

        proc.kill()
        await ws.close()
        print("Cleaned up whisper-stream")
