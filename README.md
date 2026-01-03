# 🏆 Tug of War - Real-Time Multiplayer Game

A massive multiplayer game where the audience competes in two teams (Red vs. Blue) to pull a digital rope.
Everything happens in **real-time** using WebSockets, with a central display (Wall) and mobile controllers for the players.

![Status](https://img.shields.io/badge/Status-Complete-success)
![Tech](https://img.shields.io/badge/Backend-FastAPI-green)
![Protocol](https://img.shields.io/badge/Protocol-WebSockets-blue)
![UI](https://img.shields.io/badge/Style-TailwindCSS-06B6D4)

## 🎮 How It Works

1.  **The Lobby:** The main screen displays a QR Code. Players scan it to join.
2.  **Team Selection:** Players choose their side (🔴 Red or 🔵 Blue) on their smartphones.
3.  **The Battle:** The Admin starts the game. Players tap their buttons as fast as possible.
4.  **Real-Time Sync:** Every tap updates the global server state, moving the rope instantly on the main screen.

## ✨ Key Features

* **⚡ Zero Latency:** Powered by **WebSockets** for instant feedback (millisecond precision).
* **📱 Mobile-First Controller:** Responsive UI for players with haptic feedback (vibration) on tap.
* **🛡️ Admin Dashboard:** A dedicated control panel to start the game, monitor lobby stats, and reset the match.
* **🧠 Global State Management:** The server maintains the "Game Truth" (score, player counts, game status) and broadcasts it to all connected clients via JSON.
* **🎨 Dynamic UI:** The Wall interface reacts to game states (Lobby -> Game -> Victory) with smooth CSS transitions.

## 🛠️ Tech Stack

* **Backend:** Python 3.10+, FastAPI (WebSocket endpoint & Static file serving).
* **Frontend:** Vanilla JavaScript (No heavy frameworks), HTML5.
* **Styling:** Tailwind CSS (via CDN).
* **Utilities:** `python-qrcode` (In-memory QR generation), `uvicorn` (ASGI Server).

## 📂 Project Structure

```text
tug_of_war/
├── main.py            # The Brain: WebSocket logic, State Machine, & IP Discovery
├── requirements.txt   # Python Dependencies
└── static/            # Frontend Files
    ├── index.html     # The Wall (Projector view with progress bar)
    ├── play.html      # The Player Controller (Mobile view)
    └── admin.html     # The Control Panel (Start/Reset game)