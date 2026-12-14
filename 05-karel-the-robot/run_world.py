"""Launch the local Karel window using student.py"""

import sys
import tkinter as tk
from pathlib import Path

from stanfordkarel.karel_application import KarelApplication
from stanfordkarel.karel_program import KarelProgram

HERE = Path(__file__).resolve().parent
GOAL = (2, 9)

class ChallengeApplication(KarelApplication):
    def run_program(self):
        super().run_program()
        if self.status_label.cget("text") != "Finished running.":
            return

        if (self.karel.avenue, self.karel.street) != GOAL:
            self.status_label.configure(text="Keep going: Karel has not reached the green square.", fg="dark orange")
        else:
            message = "Success! Karel reached the green square."
            self.status_label.configure(text=message, fg="green")

if __name__ == "__main__":
    code = HERE / "student.py"
    world = HERE / "worlds" / "find_home.w"
    root = tk.Tk()
    app = ChallengeApplication(KarelProgram(str(world)), code, master=root)
    app.mainloop()
