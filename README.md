# DistroChat — Distributed Real-Time Chat System
### Distributed Systems Project | 200 Level

---

## What This Is
A peer-to-peer chat application that runs across multiple laptops on the same Wi-Fi network.
Demonstrates: message passing, real-time communication, fault tolerance, and node discovery.

---

## Requirements
- Python 3.8 or higher
- All laptops on the **same Wi-Fi network**

---

## Setup (Do This Once)

Install the required libraries:
```bash
pip install flask flask-socketio
```

---

## Running the App

### Step 1 — Start the Server (on ONE laptop only)
```bash
python server.py
```

You will see something like:
```
=======================================================
   DISTRIBUTED CHAT SYSTEM - SERVER RUNNING
=======================================================
   Local:   http://localhost:5000
   Network: http://192.168.1.105:5000
   
   Share the Network URL with other laptops
   on the same Wi-Fi to connect!
=======================================================
```

### Step 2 — Connect Other Laptops
On every other laptop, open a **web browser** and go to:
```
http://<server-laptop-ip>:5000
```
(Use the Network URL shown in the terminal above)

### Step 3 — Start Chatting!
Each person enters a username and joins the chat. Messages appear in real time on all connected laptops.

---

## Demo Scenarios (For Your Presentation)

1. **Normal messaging** — Type messages and show them appearing on all laptops instantly
2. **Fault tolerance** — Close one laptop's browser tab, show others keep working, show the system announces the disconnection
3. **Message history** — Reconnect a laptop and show it receives the recent chat history
4. **Multiple users** — Show the online users list updating as people join and leave

---

## Distributed Systems Concepts Demonstrated
- **Message Passing** — WebSocket messages sent between nodes
- **Real-time synchronization** — All clients stay in sync instantly
- **Fault Tolerance** — System handles disconnections gracefully
- **Node Discovery** — Clients connect to the network via IP address
- **Broadcast** — One message reaches all connected nodes

---

## Project Structure
```
distributed-chat/
├── server.py          ← Main server (run this)
├── templates/
│   └── index.html     ← Web UI (auto-served)
└── README.md          ← This file
```
