import random

ascii_art = {
    "rock":     "🪨 ROCK",
    "paper":    "📄 PAPER",
    "scissors": "✂️ SCISSORS"
}

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def get_user_choice():
    choice = input("Enter your choice (rock, paper, scissors): ").lower()
    while choice not in ["rock", "paper", "scissors"]:
        print("❌ Invalid choice. Try again.")
        choice = input("Enter your choice (rock, paper, scissors): ").lower()
    return choice

def determine_winner(user, computer):
    if user == computer:
        return "🤝 It's a draw!"
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        return "🎉 You win!"
    else:
        return "💻 Computer wins!"

def play():
    print("=== 🎮 Rock Paper Scissors Game ===")

    while True:
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()

        print(f"\nYou chose:      {ascii_art[user_choice]}")
        print(f"Computer chose: {ascii_art[computer_choice]}\n")

        print(determine_winner(user_choice, computer_choice))

        again = input("\nPlay again? (y/n): ").lower()
        if again != 'y':
            print("Thanks for playing! 👋")
            break

if __name__ == "__main__":
    play()
