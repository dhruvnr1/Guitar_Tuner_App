from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse
import backend  # adjust if needed

app = FastAPI()

@app.get("/")
async def get_index():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(f.read())

@app.websocket("/tuner")
async def tuner_ws(websocket: WebSocket):
    await websocket.accept()
    print("Client connected")
    try:
        while True:
            data = await websocket.receive_bytes()
            
            # Convert bytes -> float32 numpy array
            import numpy as np
            samples = np.frombuffer(data, dtype=np.float32)
            
            freq = backend.detect_pitch(samples)
            await websocket.send_json({"frequency": float(freq)})
    except Exception as e:
        print("WebSocket closed:", e)