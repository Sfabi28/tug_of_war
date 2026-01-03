from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import StreamingResponse
import socket
from io import BytesIO
import qrcode
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

game_state = {
    "status": "LOBBY",
    "score": 50,
    "red_count": 0,
    "blue_count": 0
}

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except:
                pass

manager = ConnectionManager()

app.mount("/static", StaticFiles(directory="static", html=True), name="static")

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

def generate_image(data: str):
    img = qrcode.make(data)
    buffer = BytesIO()
    img.save(buffer)
    buffer.seek(0)
    return StreamingResponse(buffer, media_type="image/png")

@app.get("/connect-qr")
def connect_client():
    ip = get_local_ip()
    port = 8000
    url = f"http://{ip}:{port}/static/play.html"
    print(f"QR generato per: {url}")
    return generate_image(url)

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    await websocket.send_text(json.dumps(game_state))

    current_player_team = None 

    try:
        while True:
            data = await websocket.receive_text()
            data_json = json.loads(data)

            if "action" in data_json:
                action = data_json["action"]
                
                if action == "join_team":
                    team = data_json.get("team")
                    
                    if current_player_team == "red":
                        game_state["red_count"] -= 1
                    elif current_player_team == "blue":
                        game_state["blue_count"] -= 1

                    if team == "red":
                        game_state["red_count"] += 1
                        current_player_team = "red"
                    elif team == "blue":
                        game_state["blue_count"] += 1
                        current_player_team = "blue"
                
                elif action == "start_game":
                    game_state["status"] = "PLAYING"
                
                elif action == "click":
                    team = data_json.get("team")
                    if team == "red":
                        game_state["score"] = min(100, game_state["score"] + 1)
                    elif team == "blue":
                        game_state["score"] = max(0, game_state["score"] - 1)
                    
                    if game_state["score"] >= 100 or game_state["score"] <= 0:
                        game_state["status"] = "GAME_OVER"

                elif action == "reset":
                    game_state["status"] = "LOBBY"
                    game_state["score"] = 50
                    game_state["red_count"] = 0
                    game_state["blue_count"] = 0

            await manager.broadcast(json.dumps(game_state))

    except WebSocketDisconnect:
        manager.disconnect(websocket)
        print("Un client si è disconnesso")
        
        if current_player_team == "red":
            game_state["red_count"] = max(0, game_state["red_count"] - 1)
        elif current_player_team == "blue":
            game_state["blue_count"] = max(0, game_state["blue_count"] - 1)
        
        await manager.broadcast(json.dumps(game_state))