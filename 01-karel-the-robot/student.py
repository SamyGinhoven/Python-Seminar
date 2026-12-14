"""Edit only the commands inside main(), then run this file for testing"""

from stanfordkarel import *

# YOUR NAME

def main():
    # Replace this starter move with your route to the green square.
    move()
    turn_left()



if __name__ == "__main__":
    import runpy
    from pathlib import Path
    runpy.run_path(str(Path(__file__).with_name("run_world.py")), run_name="__main__")