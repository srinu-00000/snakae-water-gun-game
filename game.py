"""
Snake-Water-Gun Game 🎮
Author: H Srinivas

Rules:
🐍 Snake drinks Water → Snake wins
💧 Water damages Gun → Water wins
🔫 Gun shoots Snake → Gun wins
"""

import random

# Mapping choices to numbers
youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

while True:
    # Computer randomly picks
    computer = random.choice([1, -1, 0])

    # User input
    youstr = input("\nEnter your choice (S for Snake, W for Water, G for Gun, Q to quit): ").lower()

    if youstr == "q":
        print("Thanks for playing! 👋")
        break

    # Convert user choice to number
    you = youDict.get(youstr)

    # Validate input
    if you is None:
        print("❌ Invalid choice! Please choose only S, W, G, or Q.")
        continue

    # Show choices
    print(f"You chose: {reverseDict[you]}")
    print(f"Computer chose: {reverseDict[computer]}")

    # Game logic
    if computer == you:
        print("🤝 It's a draw!")
    elif (computer == -1 and you == 1) or \
         (computer == 0 and you == -1) or \
         (computer == 1 and you == 0):
        print("🎉 You win!")
    else:
        print("💔 You lose!")
