# Handles flow: load problem, get answer, check result

import random
import importlib

def load_level(level_number):
    """Dynamically import the specified level module."""
    try:
        module_name = f"problems.level{level_number}"
        level_module = importlib.import_module(module_name)
        return level_module.problems
    except ModuleNotFoundError:
        print(f"Level {level_number} not found.")
        return []
              
def play_game(level_number):
    problems = load_level(level_number)
    
    if not problems:
        print("No problems found. Exiting game.")
        return
    
    score = 0
    total = len(problems)
    
      print(f"\nStarting Level {level_number} - {total} problems:\n")

    for i, problem in enumerate(problems, 1):
        print(f"Problem {i}: {problem['question']}")
        answer = input("Your answer: ")

        if answer.strip() == str(problem['answer']):
            print("🎉 Congratulations, you are correct!\n")
            score += 1
        else:
            print("❌ Not yet. Try Again.\n")

    print(f"\n🎯 You completed Level {level_number} with a score of {score}/{total}.")

    # Ask if user wants to continue
    choice = input("\nWould you like to continue to another level? (yes/no): ").strip().lower()
    if choice in ['yes', 'y']:
        next_level = input("Enter the next level number (1–20): ")
        if next_level.isdigit():
            play_game(int(next_level))
        else:
            print("Invalid input. Exiting game.")
    else:
        print("Thanks for playing Story Problem Mastery! Goodbye.\n")
        
    