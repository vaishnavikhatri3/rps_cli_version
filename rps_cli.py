import random

print("Adaptive Rock–Paper–Scissors")
print("This game is about observing patterns, not winning.")
print("Type 'q' anytime to quit.\n")

player_moves = []
computer_moves = []
results = []

round_no = 1

def get_computer_move(player_history):
    if len(player_history) < 3:
        return random.choice(["rock", "paper", "scissors"])

    freq = {
        "rock": player_history.count("rock"),
        "paper": player_history.count("paper"),
        "scissors": player_history.count("scissors")
    }

    max_freq = max(freq.values())
    top_moves = [m for m, f in freq.items() if f == max_freq]

    predicted = random.choice(top_moves)

    counter = {
        "rock": "paper",
        "paper": "scissors",
        "scissors": "rock"
    }

    return counter[predicted]


def decide_winner(player, computer):
    if player == computer:
        return "Tie"
    if (
        (player == "rock" and computer == "scissors") or
        (player == "paper" and computer == "rock") or
        (player == "scissors" and computer == "paper")
    ):
        return "You win"
    return "Computer wins"


while True:
    print(f"\nRound {round_no}")
    user = input("Enter rock / paper / scissors: ").lower()

    if user == "q":
        break

    if user not in ["rock", "paper", "scissors"]:
        print("Invalid input. Try again.")
        continue

    computer = get_computer_move(player_moves)
    result = decide_winner(user, computer)

    player_moves.append(user)
    computer_moves.append(computer)
    results.append(result)

    print(f"You chose {user}, computer chose {computer} → {result}")

    round_no += 1



# Observations

print("\n--- Game Observations ---")

total = len(player_moves)

if total == 0:
    print("No rounds were played.")
else:
    print(f"Total rounds played: {total}")

    freq = {
        "rock": player_moves.count("rock"),
        "paper": player_moves.count("paper"),
        "scissors": player_moves.count("scissors")
    }

    print("Your move distribution:")
    for move, count in freq.items():
        print(f"{move}: {count}")

    print("\nThese are observations, not judgments.")
    
    # Optional deeper reflection
    if total >= 5:
        choice = input("\nDo you want deeper reflection? (y/n): ").lower()

        if choice == "y":
            dominant_move = max(freq, key=freq.get)
            ratio = freq[dominant_move] / total

            if ratio > 0.5:
                print(
                    f"\nYou leaned more towards '{dominant_move}'. "
                    "This suggests comfort-based decision making in this session."
                )
            else:
                print(
                    "\nYour choices were fairly balanced, "
                    "suggesting an exploratory approach."
                )

            print("This is not a personality assessment.")

