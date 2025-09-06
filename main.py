"""
Higher Lower Game

A Python implementation of the popular Higher or Lower guessing game where players
compare the follower counts of famous personalities and brands on social media.

Author: Your Name
Date: September 2025
"""

from game_data import data
from random import choice
from art import logo, vs


def compare(a, b):
    """
    Compare follower counts between two data entries.
    
    Args:
        a (dict): First data entry with follower_count key
        b (dict): Second data entry with follower_count key
    
    Returns:
        str: 'A' if first entry has more followers, 'B' otherwise
    """
    if a["follower_count"] > b["follower_count"]:
        return "A"
    else:
        return "B"


def comparison(a, b, art):
    """
    Display the comparison between two entries with ASCII art.
    
    Args:
        a (dict): First entry to compare (contains name, description, country)
        b (dict): Second entry to compare (contains name, description, country)
        art (str): ASCII art to display between the comparisons
    """
    print(f"Compare A: {a['name']}, {a['description']}, from {a['country']}.")
    print(art)
    print(f"Against B: {b['name']}, {b['description']}, from {b['country']}.")


def game():
    """
    Main game function that handles the Higher Lower game logic.
    
    The game presents two options (A and B) and asks the player to guess
    which one has more followers. The game continues until the player
    makes an incorrect guess, keeping track of the score.
    
    Game Flow:
    - Display logo and initialize game variables
    - Present two random choices from the data
    - Get user input for their guess
    - Check if guess is correct and update score
    - Continue until wrong answer, then offer to play again
    """
    print(logo)
    B = choice(data)
    score = 0
    game_over = False
    while not game_over:
        A = B
        B = choice(data)

        while A == B:
            B = choice(data)
        # FOR DEBUG
        # print(f"Correct answer is: {compare(A, B)}")

        comparison(A, B, vs)
        user_guess = input("Who has more followers? Type 'A' or 'B': ").upper()

        if user_guess == compare(A, B):
            score += 1
            print(logo)
            print(f"You're right! Current score {score}")
        else:
            print(f"Sorry, that's wrong. Final score: {score}.")
            game_over = True
            again = input("Do you want to play again? a/n ")
            game() if again == "a" else print("Thanks for playing. Goodbye!")


if __name__ == "__main__":
    game()
