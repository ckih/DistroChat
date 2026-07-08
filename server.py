"""
Distributed Chat System - Server
=================================
Run this on ONE laptop. Other laptops connect via browser using this laptop's IP address.

Usage:
    python server.py

Then open browser on any laptop on the same Wi-Fi:
    http://<this-laptop-ip>:5000
"""

from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit, join_room, leave_room
import datetime
import socket
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'distributed-chat-secret'
socketio = SocketIO(app, cors_allowed_origins="*", logger=False, engineio_logger=False)

# Store connected users and message history
connected_users = {}   # sid -> username
message_history = []   # list of messages
MAX_HISTORY = 100

def get_local_ip():
    """Get the local IP address of this machine on the network."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def handle_connect():
    print(f"[+] New connection: {request.sid}")

@socketio.on('disconnect')
def handle_disconnect():
    username = connected_users.pop(request.sid, None)
    if username:
        print(f"[-] {username} disconnected")
        system_msg = {
            'type': 'system',
            'text': f'{username} has left the chat.',
            'time': now()
        }
        message_history.append(system_msg)
        emit('system_message', system_msg, broadcast=True)
        emit('user_list', list(connected_users.values()), broadcast=True)

@socketio.on('join')
def handle_join(data):
    username = data.get('username', '').strip()
    if not username:
        emit('join_error', {'error': 'Please enter a valid username.'})
        return

    # Check for duplicate username
    if username in connected_users.values():
        emit('join_error', {'error': f'Username "{username}" is already taken. Choose another.'})
        return

    connected_users[request.sid] = username
    print(f"[+] {username} joined from {request.remote_addr}")

    # Send message history to the new user
    emit('message_history', message_history)

    # Announce to everyone
    system_msg = {
        'type': 'system',
        'text': f'{username} has joined the chat!',
        'time': now()
    }
    message_history.append(system_msg)
    emit('system_message', system_msg, broadcast=True)
    emit('user_list', list(connected_users.values()), broadcast=True)
    emit('join_success', {'username': username})

@socketio.on('send_message')
def handle_message(data):
    username = connected_users.get(request.sid)
    if not username:
        return

    text = data.get('text', '').strip()
    if not text:
        return

    msg = {
        'type': 'message',
        'username': username,
        'text': text,
        'time': now()
    }
    message_history.append(msg)
    if len(message_history) > MAX_HISTORY:
        message_history.pop(0)

    print(f"[MSG] {username}: {text}")
    emit('new_message', msg, broadcast=True, include_self=True)

def now():
    return datetime.datetime.now().strftime('%H:%M:%S')

if __name__ == '__main__':
    local_ip = get_local_ip()
    port = 5000
    print("=" * 55)
    print("   DISTRIBUTED CHAT SYSTEM - SERVER RUNNING")
    print("=" * 55)
    print(f"   Local:   http://localhost:{port}")
    print(f"   Network: http://{local_ip}:{port}")
    print()
    print("   Share the Network URL with other laptops")
    print("   on the same Wi-Fi to connect!")
    print("=" * 55)
    socketio.run(app, host='0.0.0.0', port=port, debug=True)