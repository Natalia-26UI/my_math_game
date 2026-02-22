import tkinter as tk
from tkinter import messagebox
import random


class MathQuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Math Quiz")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f4f8")

        self.a = 0
        self.b = 0
        self.c = 0

        self.score = 0
        self.attempts = 0

        self._build_ui()
        self._new_question()

    def _build_ui(self):
        # Title
        title_label = tk.Label(
            self.root,
            text="🧮 Math Quiz",
            font=("Helvetica", 22, "bold"),
            bg="#f0f4f8",
            fg="#2d3748",
        )
        title_label.grid(row=0, column=0, columnspan=5, pady=(20, 10))

        # Score display
        self.score_label = tk.Label(
            self.root,
            text="Score: 0 / 0",
            font=("Helvetica", 12),
            bg="#f0f4f8",
            fg="#718096",
        )
        self.score_label.grid(row=1, column=0, columnspan=5, pady=(0, 15))

        # Question row: a + b = [textbox]
        self.label_a = tk.Label(
            self.root,
            text="0",
            font=("Helvetica", 35, "bold"),
            width=4,
            anchor="center",
            bg="#f0f4f8",
            fg="#2b6cb0",
        )
        self.label_a.grid(row=2, column=0, padx=10, pady=10)

        tk.Label(
            self.root,
            text="+",
            font=("Helvetica", 35, "bold"),
            bg="#f0f4f8",
            fg="#2d3748",
        ).grid(row=2, column=1, padx=5)

        self.label_b = tk.Label(
            self.root,
            text="0",
            font=("Helvetica", 35, "bold"),
            width=4,
            anchor="center",
            bg="#f0f4f8",
            fg="#2b6cb0",
        )
        self.label_b.grid(row=2, column=2, padx=10)

        tk.Label(
            self.root,
            text="=",
            font=("Helvetica", 35, "bold"),
            bg="#f0f4f8",
            fg="#2d3748",
        ).grid(row=2, column=3, padx=5)

        self.answer_var = tk.StringVar()
        self.entry = tk.Entry(
            self.root,
            textvariable=self.answer_var,
            font=("Helvetica", 28, "bold"),
            width=6,
            justify="center",
            bd=2,
            relief="solid",
            highlightthickness=2,
            highlightcolor="#63b3ed",
        )
        self.entry.grid(row=2, column=4, padx=10)
        self.entry.bind("<Return>", lambda event: self._check_answer())

        # Submit button
        self.button = tk.Button(
            self.root,
            text="Check Answer",
            font=("Helvetica", 14, "bold"),
            bg="#3182ce",
            fg="white",
            activebackground="#2b6cb0",
            activeforeground="white",
            relief="flat",
            padx=20,
            pady=8,
            cursor="hand2",
            command=self._check_answer,
        )
        self.button.grid(row=3, column=0, columnspan=5, pady=20)

        # Hint label
        hint = tk.Label(
            self.root,
            text="Tip: Press Enter to submit your answer",
            font=("Helvetica", 10),
            bg="#f0f4f8",
            fg="#a0aec0",
        )
        hint.grid(row=4, column=0, columnspan=5, pady=(0, 15))

    def _new_question(self):
        """Generate a new addition question."""
        self.a = random.randint(1, 100)
        self.b = random.randint(1, 100)
        self.c = self.a + self.b

        self.label_a.config(text=str(self.a))
        self.label_b.config(text=str(self.b))
        self.answer_var.set("")
        self.entry.focus()

    def _check_answer(self):
        """Check the user's answer and show a dialog."""
        user_input = self.answer_var.get().strip()

        if not user_input:
            messagebox.showwarning("No Answer", "Please enter your answer first!")
            self.entry.focus()
            return

        try:
            user_answer = int(user_input)
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid whole number.")
            self.answer_var.set("")
            self.entry.focus()
            return

        self.attempts += 1

        if user_answer == self.c:
            self.score += 1
            self._update_score()
            messagebox.showinfo("CORRECT ✅", f"{self.a} + {self.b} = {self.c}\nWell done! Try more!")
            self._new_question()
        else:
            self._update_score()
            messagebox.showwarning("INCORRECT ❌", f"That's not right. Try again!")
            self.answer_var.set("")
            self.entry.focus()

    def _update_score(self):
        self.score_label.config(text=f"Score: {self.score} / {self.attempts}")


def main():
    root = tk.Tk()
    app = MathQuizApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
