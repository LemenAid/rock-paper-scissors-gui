import tkinter as tk
from tkinter import messagebox
import random
from gui import GameGUI

class RockPaperScissorsApp:
    def __init__(self, root):
        self.root = root
        self.game_gui = GameGUI(self.root, self.play_game)

    def play_game(self, player_choice):
        choices = ["rock", "paper", "scissors"]
        computer_choice = random.choice(choices)
        self.game_gui.update_choices(player_choice, computer_choice)

        if player_choice == computer_choice:
            self.game_gui.display_result("It's a tie!")
            self.game_gui.update_score("tie")
        elif (player_choice == "rock" and computer_choice == "scissors") or \
             (player_choice == "paper" and computer_choice == "rock") or \
             (player_choice == "scissors" and computer_choice == "paper"):
            self.game_gui.display_result("You win this round!")
            self.game_gui.update_score("player")
        else:
            self.game_gui.display_result("Computer wins this round!")
            self.game_gui.update_score("computer")

if __name__ == "__main__":
    root = tk.Tk()
    app = RockPaperScissorsApp(root)
    root.mainloop()
