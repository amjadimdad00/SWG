import json
import random
from http.server import BaseHTTPRequestHandler

MOVES = {"snake", "water", "gun"}
BEATS = {
    "snake": "water",
    "water": "gun",
    "gun": "snake",
}
LABELS = {"snake": "Snake", "water": "Water", "gun": "Gun"}


def json_response(handler, status, payload):
    body = json.dumps(payload).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Cache-Control", "no-store")
    handler.send_header("Content-Length", str(len(body)))
    handler.end_headers()
    handler.wfile.write(body)


def determine_result(player_choice, computer_choice):
    """All winner-determination logic lives on the Python backend."""
    if player_choice == computer_choice:
        return "draw"
    if BEATS[player_choice] == computer_choice:
        return "win"
    return "loss"


def make_explanation(result, player_choice, computer_choice):
    if result == "draw":
        return f"Both sides picked {LABELS[player_choice]}. Nobody takes this round."
    if result == "win":
        return f"{LABELS[player_choice]} beats {LABELS[computer_choice]}. This round is yours."
    return f"{LABELS[computer_choice]} beats {LABELS[player_choice]}. The computer takes this round."


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        json_response(self, 200, {
            "ok": True,
            "service": "snake-water-gun-python-api",
            "message": "Python game engine is online."
        })

    def do_POST(self):
        try:
            content_length = int(self.headers.get("Content-Length", "0"))
            if content_length <= 0 or content_length > 10_000:
                return json_response(self, 400, {"error": "Please send a valid game request."})

            payload = json.loads(self.rfile.read(content_length).decode("utf-8"))
            player_choice = payload.get("choice")

            if not isinstance(player_choice, str) or player_choice not in MOVES:
                return json_response(self, 400, {
                    "error": "Invalid move. Choose snake, water, or gun."
                })

            # The browser sends its current scoreboard; Python validates and updates it.
            incoming_scores = payload.get("scores", {})
            scores = {
                "player": self._safe_score(incoming_scores.get("player", 0)),
                "computer": self._safe_score(incoming_scores.get("computer", 0)),
                "draws": self._safe_score(incoming_scores.get("draws", 0)),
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

            # Round number is also calculated by the backend from the submitted scores.
            round_number = sum(scores.values())

            return json_response(self, 200, {
                "player_choice": player_choice,
                "computer_choice": computer_choice,
                "result": result,
                "message": message,
                "explanation": make_explanation(result, player_choice, computer_choice),
                "scores": scores,
                "round": round_number,
            })

        except (json.JSONDecodeError, UnicodeDecodeError, AttributeError, TypeError, ValueError):
            return json_response(self, 400, {"error": "Malformed request. Please try again."})

    @staticmethod
    def _safe_score(value):
        if isinstance(value, bool) or not isinstance(value, int) or value < 0 or value > 1_000_000:
            return 0
        return value

    def log_message(self, format, *args):
        # Keep routine request logs quiet; Vercel still captures runtime errors.
        return
