#!/usr/bin/env python3
"""
Simple local development server for Snake Water Gun game.
Run: python server.py
Then open: http://localhost:8080
"""

import http.server
import json
import random
import os
from urllib.parse import urlparse

# Game rules
MOVES = {"snake", "water", "gun"}
BEATS = {"snake": "water", "water": "gun", "gun": "snake"}
LABELS = {"snake": "Snake", "water": "Water", "gun": "Gun"}

# In-memory scores
scores = {"player": 0, "computer": 0, "draws": 0}


def determine_result(player_choice, computer_choice):
    if player_choice == computer_choice:
        return "draw"
    if BEATS[player_choice] == computer_choice:
        return "win"
    return "loss"


def make_explanation(result, player_choice, computer_choice):
    if result == "draw":
        return f"Both picked {LABELS[player_choice]}. It's a draw!"
    if result == "win":
        return f"{LABELS[player_choice]} beats {LABELS[computer_choice]}. You win!"
    return f"{LABELS[computer_choice]} beats {LABELS[player_choice]}. Computer wins!"


class GameHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        
        # Serve static files
        if parsed.path == "/" or parsed.path == "/index.html":
            self.serve_file("index.html", "text/html")
        elif parsed.path.startswith("/assets/"):
            self.serve_static_file(parsed.path)
        elif parsed.path == "/api/play":
            # API health check
            self.send_json({"ok": True, "service": "snake-water-gun-api"})
        else:
            self.send_error(404, "Not Found")

    def do_POST(self):
        if self.path == "/api/play":
            self.handle_game()
        else:
            self.send_error(404, "Not Found")

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def handle_game(self):
        global scores
        
        content_length = int(self.headers.get("Content-Length", 0))
        if content_length <= 0:
            self.send_error(400, "Empty request body")
            return

        try:
            body = json.loads(self.rfile.read(content_length).decode("utf-8"))
        except json.JSONDecodeError:
            self.send_error(400, "Invalid JSON")
            return

        player_choice = body.get("choice")
        incoming_scores = body.get("scores", {})

        if player_choice not in MOVES:
            self.send_json({"error": "Invalid move. Choose: snake, water, or gun."}, status=400)
            return

        # Update scores from client
        scores["player"] = int(incoming_scores.get("player", 0)) or 0
        scores["computer"] = int(incoming_scores.get("computer", 0)) or 0
        scores["draws"] = int(incoming_scores.get("draws", 0)) or 0

        # Computer makes random choice
        computer_choice = random.choice(sorted(MOVES))
        result = determine_result(player_choice, computer_choice)

        # Update scores
        if result == "win":
            scores["player"] += 1
            message = "You win this round!"
        elif result == "loss":
            scores["computer"] += 1
            message = "Computer wins this round."
        else:
            scores["draws"] += 1
            message = "It's a draw!"

        round_number = sum(scores.values())

        self.send_json({
            "player_choice": player_choice,
            "computer_choice": computer_choice,
            "result": result,
            "message": message,
            "explanation": make_explanation(result, player_choice, computer_choice),
            "scores": scores,
            "round": round_number,
        })

    def serve_file(self, filename, content_type):
        try:
            with open(filename, "r", encoding="utf-8") as f:
                content = f.read()
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.send_header("Cache-Control", "no-cache")
            self.end_headers()
            self.wfile.write(content.encode("utf-8"))
        except FileNotFoundError:
            self.send_error(404, "File not found")

    def serve_static_file(self, path):
        # Remove leading /assets/
        filename = path[8:]  # len("/assets/") = 8
        
        # Determine content type
        if filename.endswith(".css"):
            content_type = "text/css"
        elif filename.endswith(".js"):
            content_type = "application/javascript"
        else:
            content_type = "application/octet-stream"
        
        try:
            with open("assets/" + filename, "rb") as f:
                content = f.read()
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.send_header("Cache-Control", "no-cache")
            self.end_headers()
            self.wfile.write(content)
        except FileNotFoundError:
            self.send_error(404, "File not found")

    def send_json(self, data, status=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    port = 8080
    server = http.server.HTTPServer(("", port), GameHandler)
    print(f"Snake Water Gun Game")
    print(f"Server running at: http://localhost:{port}")
    print(f"Press Ctrl+C to stop")
    print()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped")


if __name__ == "__main__":
    main()
