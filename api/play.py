import json
import random

# Game rules
MOVES = {"snake", "water", "gun"}
BEATS = {
    "snake": "water",
    "water": "gun",
    "gun": "snake",
}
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


def handler(event, context):
    try:
        body = json.loads(event.get("body", "{}"))
    except:
        return {
            "statusCode": 400,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"error": "Invalid JSON"})
        }

    player_choice = body.get("choice")
    incoming_scores = body.get("scores", {})
    
    if player_choice not in MOVES:
        return {
            "statusCode": 400,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"error": "Invalid move"})
        }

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

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({
            "player_choice": player_choice,
            "computer_choice": computer_choice,
            "result": result,
            "message": message,
            "explanation": make_explanation(result, player_choice, computer_choice),
            "scores": scores,
            "round": round_number,
        }),
    }


def get_handler(event, context):
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({
            "ok": True,
            "service": "snake-water-gun-api",
        }),
    }
