import customtkinter as ctk
import random

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class RPSGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.geometry("700x500")

        self.user_score = 0
        self.computer_score = 0

        ctk.CTkLabel(
            root,
            text="🎮 Rock Paper Scissors",
            font=("Segoe UI",28,"bold")
        ).pack(pady=20)

        self.score = ctk.CTkLabel(
            root,
            text="You: 0 | Computer: 0",
            font=("Segoe UI",18)
        )
        self.score.pack()

        self.result = ctk.CTkLabel(
            root,
            text="Choose an option",
            font=("Segoe UI",24,"bold")
        )
        self.result.pack(pady=30)

        frame = ctk.CTkFrame(root)
        frame.pack(pady=20)

        for choice in ["Rock","Paper","Scissors"]:
            ctk.CTkButton(
                frame,
                text=choice,
                width=150,
                command=lambda c=choice:self.play(c)
            ).pack(side="left",padx=10)

        ctk.CTkButton(
            root,
            text="Reset Score",
            command=self.reset
        ).pack(pady=20)

    def play(self,user):
        computer = random.choice(
            ["Rock","Paper","Scissors"]
        )

        if user == computer:
            result = "Draw"

        elif (
            (user=="Rock" and computer=="Scissors")
            or
            (user=="Paper" and computer=="Rock")
            or
            (user=="Scissors" and computer=="Paper")
        ):
            result = "You Win 🎉"
            self.user_score += 1

        else:
            result = "Computer Wins 🤖"
            self.computer_score += 1

        self.result.configure(
            text=f"{result}\nComputer: {computer}"
        )

        self.score.configure(
            text=f"You: {self.user_score} | Computer: {self.computer_score}"
        )

    def reset(self):
        self.user_score = 0
        self.computer_score = 0

        self.score.configure(
            text="You: 0 | Computer: 0"
        )

root = ctk.CTk()
RPSGame(root)
root.mainloop()