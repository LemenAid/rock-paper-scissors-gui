"""
A GUI class for the Rock Paper Scissors game using Tkinter.

    Attributes:
        root (Tk): The root Tkinter window.
        play_callback (callable): Callback function to handle player's move.
        player_score (int): The player's current score.
        computer_score (int): The computer's current score.
        tie_score (int): The number of tied rounds.
        label (Label): Label prompting the user to choose a move.
        rock_button (Button): Button for selecting "Rock".
        paper_button (Button): Button for selecting "Paper".
        scissors_button (Button): Button for selecting "Scissors".
        choices_label (Label): Label displaying the choices made by player and computer.
        result_label (Label): Label displaying the result of the round.
        score_label (Label): Label displaying the current scores.
        score_label (Label): Label displaying the current scores.

    Methods:
        update_choices(player_choice, computer_choice):
            Updates the label to show the choices made by the player and the computer.

        display_result(result_text):
            Updates the label to display the result of the round.

        update_score(winner):
            Updates the scores and the score label based on the winner ("player", "computer", or other).
"""
from tkinter import Label, Button

class GameGUI:
    
    def __init__(self, root, play_callback):
        self.root = root
        self.play_callback = play_callback
        root.title("Rock Paper Scissors")

        self.player_score = 0
        self.computer_score = 0
        self.tie_score = 0

        self.label = Label(root, text="Choose your move:")
        self.label.pack()

        self.rock_button = Button(root, text="Rock", command=lambda: self.play_callback("rock"))
        self.rock_button.pack()

        self.paper_button = Button(root, text="Paper", command=lambda: self.play_callback("paper"))
        self.paper_button.pack()

        self.scissors_button = Button(root, text="Scissors", command=lambda: self.play_callback("scissors"))
        self.scissors_button.pack()

        self.choices_label = Label(root, text="")
        self.choices_label.pack()

        self.result_label = Label(root, text="")
        self.result_label.pack()

        self.score_label = Label(root, text=f"Score - You: {self.player_score}, Computer: {self.computer_score}, Ties: {self.tie_score}")
        self.score_label.pack()

    def update_choices(self, player_choice, computer_choice):
        self.choices_label.config(text=f"You chose: {player_choice} | Computer chose: {computer_choice}")

    def display_result(self, result_text):
        self.result_label.config(text=result_text)

    def update_score(self, winner):
        if winner == "player":
            self.player_score += 1
        elif winner == "computer":
            self.computer_score += 1
        elif winner == "tie":
            self.tie_score += 1
        self.score_label.config(text=f"Score - You: {self.player_score}, Computer: {self.computer_score}, Ties: {self.tie_score}")