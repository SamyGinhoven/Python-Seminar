# Challenge 5: Karel Finds Home

Karel is traped inside a maze! Your task is to help him reach the **green square** by implementing a wall-following algorithm. 

## Start

1. Open `student.py`. Write your solution inside `main()`. You may also define additional functions.
2. From this folder, run `python student.py`.
3. In the Karel window, click **Run Program**. Change your code, then click **Reset World** and **Run Program** again.

If you use an editor with a Run button, click run while in the file `student.py`. Keep all files and folders together after extracting the ZIP.

While testing keep the file name `student.py`. This is necessary for the program to find the instructions. Only when finished, submit a copy with the correct filename.

## Your task

Karel start in the bottom left corner, facing east. His goal is to navigate through the maze and reach the green square.

However, **you are not allowed to hardcode a sequence of movements**. Your solutions must also work on other mazes with different layouts. 

Instead, you must implement a wall-following algorithm. You can assume that the maze is simply connected (and thus that this algorithm works on this maze).

Imagine walking through a maze while keeping your right (or left) hand against the wall. At every intersection or corner, you will continue to follow the wall on your right (or left). Next to the given template you can use conditional statements (`if`, `elif`, and `else`) and the following Karel commands:

- `move()` — move one square forward.
- `turn_left()` — rotate 90 degrees to the left.
- `right_is_clear()` — returns `True` only if there is no wall on the right side of Karel.
- `left_is_clear()` — returns `True` only if there is no wall on the left side of Karel.
- `front_is_clear()` — returns `True` only if there is no wall in front of Karel.

Change the name of your program from `student.py` to `05_solution_[your name].py` **before your submit it**. Here replace `[your_name]` with your own name where you replace all spaces by `_`. For example my name is Sam van Ginhoven, so my file name is `05_solution_Sam_van_Ginhoven.py`.

## Learning objectives

- Use conditional statements to make decisions.
- Implement an algorithm that works on different inputs.

## Hints

1. Think about what you would do if you were walking through a maze while keeping your right hand against the wall.
2. What should Karel do when he reaches a corner?
3. What happens when Karel reaches a dead end?
4. You can create additional functions to avoid repeating the same sequence of instructions. 