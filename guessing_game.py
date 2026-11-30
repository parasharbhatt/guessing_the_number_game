"""A desktop number-guessing game built with Python's Tkinter GUI toolkit."""

import random
import tkinter as tk
from tkinter import ttk


class GuessingGameApp:
    """Manage the number-guessing game and its desktop interface."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Number Guess Challenge")
        self.root.geometry("460x440")
        self.root.minsize(420, 400)
        self.root.configure(bg="#f3f6fb")

        self.secret_number: int | None = None
        self.guess_count = 0

        self.lower_var = tk.StringVar(value="1")
        self.upper_var = tk.StringVar(value="100")
        self.guess_var = tk.StringVar()
        self.status_var = tk.StringVar(value="Choose a range, then start a new game.")
        self.result_var = tk.StringVar(value="Your result will appear here.")
        self.attempts_var = tk.StringVar(value="Attempts: 0")

        self._configure_styles()
        self._build_interface()
        self.root.protocol("WM_DELETE_WINDOW", self.quit_game)
        self.root.bind("<Return>", self._submit_on_enter)

    def _configure_styles(self) -> None:
        style = ttk.Style()
        style.configure("App.TFrame", background="#f3f6fb")
        style.configure(
            "Title.TLabel",
            background="#f3f6fb",
            foreground="#172b4d",
            font=("Segoe UI", 22, "bold"),
        )
        style.configure(
            "Subtitle.TLabel",
            background="#f3f6fb",
            foreground="#526581",
            font=("Segoe UI", 10),
        )
        style.configure(
            "Card.TFrame",
            background="#ffffff",
            relief="solid",
            borderwidth=1,
        )
        style.configure(
            "Section.TLabel",
            background="#ffffff",
            foreground="#172b4d",
            font=("Segoe UI", 11, "bold"),
        )
        style.configure(
            "Body.TLabel",
            background="#ffffff",
            foreground="#526581",
            font=("Segoe UI", 10),
        )
        style.configure(
            "Status.TLabel",
            background="#ffffff",
            foreground="#334e68",
            font=("Segoe UI", 10),
        )
        style.configure(
            "Result.TLabel",
            background="#ffffff",
            foreground="#087f5b",
            font=("Segoe UI", 11, "bold"),
        )
        style.configure("TButton", font=("Segoe UI", 10), padding=(12, 7))
        style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"))

    def _build_interface(self) -> None:
        container = ttk.Frame(self.root, style="App.TFrame", padding=(28, 24))
        container.pack(fill="both", expand=True)

        ttk.Label(
            container, text="Number Guess Challenge", style="Title.TLabel"
        ).pack(anchor="w")
        ttk.Label(
            container,
            text="Pick a range, make your guess, and see how quickly you can win.",
            style="Subtitle.TLabel",
            wraplength=390,
        ).pack(anchor="w", pady=(5, 18))

        card = ttk.Frame(container, style="Card.TFrame", padding=20)
        card.pack(fill="both", expand=True)

        ttk.Label(card, text="Game range", style="Section.TLabel").pack(anchor="w")
        range_row = ttk.Frame(card, style="Card.TFrame")
        range_row.pack(fill="x", pady=(10, 16))

        ttk.Label(range_row, text="From", style="Body.TLabel").pack(side="left")
        self.lower_entry = ttk.Entry(
            range_row, textvariable=self.lower_var, width=9, justify="center"
        )
        self.lower_entry.pack(side="left", padx=(8, 18))
        ttk.Label(range_row, text="To", style="Body.TLabel").pack(side="left")
        self.upper_entry = ttk.Entry(
            range_row, textvariable=self.upper_var, width=9, justify="center"
        )
        self.upper_entry.pack(side="left", padx=8)
        ttk.Button(
            range_row,
            text="Start New Game",
            style="Accent.TButton",
            command=self.start_new_game,
        ).pack(side="right")

        ttk.Separator(card).pack(fill="x", pady=(0, 16))
        ttk.Label(card, text="Your guess", style="Section.TLabel").pack(anchor="w")

        guess_row = ttk.Frame(card, style="Card.TFrame")
        guess_row.pack(fill="x", pady=(9, 12))
        self.guess_entry = ttk.Entry(
            guess_row, textvariable=self.guess_var, justify="center"
        )
        self.guess_entry.pack(side="left", fill="x", expand=True, ipady=5)
        self.guess_button = ttk.Button(
            guess_row, text="Submit Guess", command=self.submit_guess
        )
        self.guess_button.pack(side="left", padx=(10, 0))
        self.guess_entry.state(["disabled"])
        self.guess_button.state(["disabled"])

        ttk.Label(
            card,
            textvariable=self.status_var,
            style="Status.TLabel",
            wraplength=360,
        ).pack(anchor="w", pady=(4, 8))
        ttk.Label(card, textvariable=self.attempts_var, style="Body.TLabel").pack(
            anchor="w"
        )
        ttk.Label(
            card,
            textvariable=self.result_var,
            style="Result.TLabel",
            wraplength=360,
        ).pack(anchor="w", pady=(12, 0))

        ttk.Button(
            container, text="Quit", command=self.quit_game
        ).pack(anchor="e", pady=(14, 0))

    def start_new_game(self) -> None:
        try:
            lower = int(self.lower_var.get())
            upper = int(self.upper_var.get())
        except ValueError:
            self.status_var.set("Enter whole numbers for both ends of the range.")
            return

        if lower > upper:
            self.status_var.set("The starting number must be less than or equal to the end.")
            return

        self.secret_number = random.randint(lower, upper)
        self.guess_count = 0
        self.guess_var.set("")
        self.attempts_var.set("Attempts: 0")
        self.result_var.set("Your result will appear here.")
        self.status_var.set(f"Game started. Guess a number from {lower} to {upper}.")
        self.guess_entry.state(["!disabled"])
        self.guess_button.state(["!disabled"])
        self.lower_entry.state(["disabled"])
        self.upper_entry.state(["disabled"])
        self.guess_entry.focus_set()

    def submit_guess(self) -> None:
        if self.secret_number is None:
            self.status_var.set("Start a new game before submitting a guess.")
            return

        try:
            guess = int(self.guess_var.get())
        except ValueError:
            self.status_var.set("Enter a whole number for your guess.")
            self.guess_entry.focus_set()
            return

        lower = int(self.lower_var.get())
        upper = int(self.upper_var.get())
        if not lower <= guess <= upper:
            self.status_var.set(f"Your guess must be between {lower} and {upper}.")
            self.guess_entry.focus_set()
            return

        self.guess_count += 1
        self.attempts_var.set(f"Attempts: {self.guess_count}")
        self.guess_var.set("")

        if guess < self.secret_number:
            self.status_var.set("Too low. Try a higher number.")
        elif guess > self.secret_number:
            self.status_var.set("Too high. Try a lower number.")
        else:
            self.status_var.set("Correct guess!")
            self.result_var.set(
                f"You found {self.secret_number} in {self.guess_count} "
                f"{'attempt' if self.guess_count == 1 else 'attempts'}."
            )
            self.guess_entry.state(["disabled"])
            self.guess_button.state(["disabled"])
            self.lower_entry.state(["!disabled"])
            self.upper_entry.state(["!disabled"])

    def _submit_on_enter(self, _event: tk.Event) -> None:
        if "disabled" not in self.guess_entry.state():
            self.submit_guess()

    def quit_game(self) -> None:
        self.root.destroy()


def main() -> None:
    root = tk.Tk()
    GuessingGameApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
