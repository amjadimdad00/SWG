import json
import random
from http.server import BaseHTTPRequestHandler

MOVES = {"snake", "water", "gun"}
BEATS = {"snake": "water", "water": "gun", "gun": "snake"}
LABELS = {"snake": "Snake", "water": "Water", "gun": "Gun"}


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


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        response = {
            "ok": True,
            "service": "snake-water-gun-api",
            "message": "Python game engine is online."
        }
        self.wfile.write(json.dumps(response).encode("utf-8"))

    def do_POST(self):
        try:
            content_length = int(self.headers.get("Content-Length", 0))
            if content_length <= 0:
                self.send_json_error(400, "Empty request body")
                return

            body = self.rfile.read(content_length)
            data = json.loads(body.decode("utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json_error(400, "Invalid JSON")
            return

        player_choice = data.get("choice")
        incoming_scores = data.get("scores", {})
        
        if player_choice not in MOVES:
            self.send_json_error(400, "Invalid move. Choose: snake, water, or gun.")
            return

        scores = {
            "player": int(incoming_scores.get("player", 0)) or 0,
            "computer": int(incoming_scores.get("computer", 0)) or 0,
            "draws": int(incoming_scores.get("draws", 0)) or 0,
        }

        computer_choice = random.choice(sorted(MOVES))
        result = determine_result(player_choice, computer_choice)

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

        response_data = {
            "player_choice": player_choice,
            "computer_choice": computer_choice,
            "result": result,
            "message": message,
            "explanation": make_explanation(result, player_choice, computer_choice),
            "scores": scores,
            "round": round_number,
        }

        self.send_json_response(response_data)

    def send_json_response(self, data, status=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_json_error(self, status, message):
        self.send_json_response({"error": message}, status)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def log_message(self, format, *args):
        return
