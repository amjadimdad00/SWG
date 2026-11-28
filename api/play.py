import json
import random

# Game rules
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


def json_response(data, status=200):
    body = json.dumps(data)
    return {
        "statusCode": status,
        "headers": {
            "Content-Type": "application/json",
            "Cache-Control": "no-store",
            "Access-Control-Allow-Origin": "*"
        },
        "body": body,
        "isBase64Encoded": False
    }


def handler(event, context):
    http_method = event.get("httpMethod", "")
    
    if http_method == "OPTIONS":
        return {
            "statusCode": 200,
            "headers": {
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
                "Access-Control-Allow-Headers": "Content-Type"
            },
            "body": "",
            "isBase64Encoded": False
        }
    
    if http_method == "GET":
        return json_response({
            "ok": True,
            "service": "snake-water-gun-api",
            "message": "Python game engine is online."
        })
    
    if http_method == "POST":
        body = event.get("body", "{}")
        if not body:
            return json_response({"error": "Empty request body"}, 400)
        
        try:
            data = json.loads(body)
        except (json.JSONDecodeError, TypeError):
            return json_response({"error": "Invalid JSON"}, 400)

        player_choice = data.get("choice")
        incoming_scores = data.get("scores", {})
        
        if player_choice not in MOVES:
            return json_response({"error": "Invalid move. Choose: snake, water, or gun."}, 400)

        scores = {
            "player": int(incoming_scores.get("player", 0)) if incoming_scores.get("player", 0) else 0,
            "computer": int(incoming_scores.get("computer", 0)) if incoming_scores.get("computer", 0) else 0,
            "draws": int(incoming_scores.get("draws", 0)) if incoming_scores.get("draws", 0) else 0,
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

        return json_response({
            "player_choice": player_choice,
            "computer_choice": computer_choice,
            "result": result,
            "message": message,
            "explanation": make_explanation(result, player_choice, computer_choice),
            "scores": scores,
            "round": round_number,
        })
    
    return json_response({"error": "Method not allowed"}, 405)


# Vercel entry point
def app(event, context):
    return handler(event, context)
