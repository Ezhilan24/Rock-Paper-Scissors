from flask import Flask, render_template, request
from rps_game.interface import (
    normalize_choice,
    get_computer_choice,
    choice_name,
    determine_winner
)

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/api/play", methods=["POST"])
def play():
    data = request.get_json()
    user_input = data.get("choice")
    user_emoji = normalize_choice(user_input)
    
    if not user_emoji:
        return {"error": "Invalid choice"}, 400
        
    computer_emoji = get_computer_choice()
    result_code = determine_winner(user_emoji, computer_emoji)
    
    # Map result codes to friendly text
    result_text = ""
    result_class = ""
    if result_code == "tie":
        result_text = "It's a Tie!"
        result_class = "tie"
    elif result_code == "user":
        result_text = "You Win!"
        result_class = "win"
    else:
        result_text = "Computer Wins!"
        result_class = "lose"
    
    return {
        "user_emoji": user_emoji,
        "user_name": choice_name(user_emoji),
        "computer_emoji": computer_emoji,
        "computer_name": choice_name(computer_emoji),
        "result_text": result_text,
        "result_class": result_class,
        "result_code": result_code
    }

if __name__ == "__main__":
    app.run(debug=True, port=5000)
