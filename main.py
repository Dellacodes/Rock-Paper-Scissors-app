import random
import tkinter as tk
from tkinter import ttk

# /c:/Della/Rock Paper Scissors app/main.py
# A simple Rock-Paper-Scissors GUI using Tkinter


OPTIONS = ("Rock", "Paper", "Scissors")
WIN_MAP = {
    "Rock": "Scissors",     # Rock beats Scissors
    "Paper": "Rock",        # Paper beats Rock
    "Scissors": "Paper"     # Scissors beats Paper
}


class RPSApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rock Paper Scissors")
        self.resizable(False, False)
        self.configure(padx=16, pady=12)

        # Scores
        self.user_score = 0
        self.comp_score = 0
        self.ties = 0

        # UI elements
        self.create_widgets()
        # keyboard shortcuts
        self.bind_all("<r>", lambda e: self.play("Rock"))
        self.bind_all("<p>", lambda e: self.play("Paper"))
        self.bind_all("<s>", lambda e: self.play("Scissors"))

    def create_widgets(self):
        heading = ttk.Label(self, text="Rock · Paper · Scissors", font=("Segoe UI", 16, "bold"))
        heading.grid(row=0, column=0, columnspan=3, pady=(0, 8))

        # Choice buttons
        btn_rock = ttk.Button(self, text="Rock", width=12, command=lambda: self.play("Rock"))
        btn_paper = ttk.Button(self, text="Paper", width=12, command=lambda: self.play("Paper"))
        btn_scissors = ttk.Button(self, text="Scissors", width=12, command=lambda: self.play("Scissors"))

        btn_rock.grid(row=1, column=0, padx=6, pady=6)
        btn_paper.grid(row=1, column=1, padx=6, pady=6)
        btn_scissors.grid(row=1, column=2, padx=6, pady=6)

        # Result display
        self.info_label = ttk.Label(self, text="Make your move!", font=("Segoe UI", 11))
        self.info_label.grid(row=2, column=0, columnspan=3, pady=(8, 6))

        self.choice_label = ttk.Label(self, text="", font=("Segoe UI", 10))
        self.choice_label.grid(row=3, column=0, columnspan=3, pady=(0, 6))

        # Scoreboard
        score_frame = ttk.LabelFrame(self, text="Score")
        score_frame.grid(row=4, column=0, columnspan=3, sticky="ew", pady=(6, 6))
        score_frame.columnconfigure((0, 1, 2), weight=1)

        self.user_score_label = ttk.Label(score_frame, text="You: 0", anchor="center")
        self.ties_label = ttk.Label(score_frame, text="Ties: 0", anchor="center")
        self.comp_score_label = ttk.Label(score_frame, text="Computer: 0", anchor="center")
        self.user_score_label.grid(row=0, column=0, padx=8, pady=8, sticky="ew")
        self.ties_label.grid(row=0, column=1, padx=8, pady=8, sticky="ew")
        self.comp_score_label.grid(row=0, column=2, padx=8, pady=8, sticky="ew")

        # Control buttons
        reset_btn = ttk.Button(self, text="Reset", command=self.reset_scores)
        quit_btn = ttk.Button(self, text="Quit", command=self.quit)
        reset_btn.grid(row=5, column=0, columnspan=1, pady=(4, 0))
        quit_btn.grid(row=5, column=2, columnspan=1, pady=(4, 0))

        # Hint
        hint = ttk.Label(self, text="Shortcuts: R = Rock, P = Paper, S = Scissors", font=("Segoe UI", 8))
        hint.grid(row=6, column=0, columnspan=3, pady=(6, 0))

    def play(self, user_choice: str):
        comp_choice = random.choice(OPTIONS)
        result = self.decide_winner(user_choice, comp_choice)
        self.update_ui(user_choice, comp_choice, result)
        self.update_scores(result)

    def decide_winner(self, user: str, comp: str) -> str:
        if user == comp:
            return "Tie"
        if WIN_MAP[user] == comp:
            return "Win"
        return "Lose"

    def update_ui(self, user: str, comp: str, result: str):
        self.choice_label.config(text=f"You chose: {user}    Computer chose: {comp}")
        if result == "Win":
            self.info_label.config(text="You win!", foreground="green")
        elif result == "Lose":
            self.info_label.config(text="You lose.", foreground="red")
        else:
            self.info_label.config(text="It's a tie.", foreground="black")

    def update_scores(self, result: str):
        if result == "Win":
            self.user_score += 1
            self.user_score_label.config(text=f"You: {self.user_score}")
        elif result == "Lose":
            self.comp_score += 1
            self.comp_score_label.config(text=f"Computer: {self.comp_score}")
        else:
            self.ties += 1
            self.ties_label.config(text=f"Ties: {self.ties}")

    def reset_scores(self):
        self.user_score = 0
        self.comp_score = 0
        self.ties = 0
        self.user_score_label.config(text="You: 0")
        self.comp_score_label.config(text="Computer: 0")
        self.ties_label.config(text="Ties: 0")
        self.info_label.config(text="Make your move!", foreground="black")
        self.choice_label.config(text="")


if __name__ == "__main__":
    app = RPSApp()
    app.mainloop()