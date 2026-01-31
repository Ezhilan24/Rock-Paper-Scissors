from rps_game.interface import (
    normalize_choice,
    get_computer_choice,
    choice_name,
    determine_winner,
    play_round,
)

print("🎮 Rock Paper Scissors Game (Emoji Edition)")
print("Choose one (you may type emoji or word):")
print("🪨  Rock  (or type 'rock' or 'r')")
print("📄  Paper (or type 'paper' or 'p')")
print("✂️  Scissors (or type 'scissors' or 's')")

def main():
    while True:
        try:
            user_input = input("Enter your choice: ")
        except EOFError:
            print()
            break
        user_emoji = normalize_choice(user_input)
        if user_emoji is None:
            print("Invalid choice. Use emoji or words like 'rock', 'paper', or 'scissors'.")
            continue

        computer_emoji = get_computer_choice()
        result = determine_winner(user_emoji, computer_emoji)

        print(f"You chose: {user_emoji} ({choice_name(user_emoji)})")
        print(f"Computer chose: {computer_emoji} ({choice_name(computer_emoji)})")

        if result == "tie":
            print("😐 It's a Tie!")
        elif result == "user":
            print("🎉 You Win!")
        else:
            print("💻 Computer Wins!")

        try:
            again = input("Play again? (y/n): ").strip().lower()
        except EOFError:
            print()
            break

        if again not in ("y", "yes"):
            break


if __name__ == "__main__":
    main()
