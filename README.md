# Quadratic Equation Solver

A simple and interactive console application written in Python for solving quadratic equations of the form ax² + bx + c = 0.

## Features

- **Live Equation Preview:** Dynamically updates and displays the equation with proper signs (`+` or `-`) as you enter each coefficient.
- **Full Case Coverage:** Correctly handles standard quadratic equations (D > 0, D = 0, D < 0) as well as degenerate cases (a = 0, b = 0, c = 0).
- **Floating-Point Support:** Accepts both integer and decimal coefficients, with built-in rounding to prevent floating-point precision errors.
- **Continuous Loop:** Allows solving multiple equations in a row until the user enters `q` to quit.

## Requirements

- Python 3.x (uses only built-in functions, no external libraries required)

## How to Run

1. Clone or download this repository.
2. Open your terminal in the project folder.
3. Run the script:
   ```bash
   python3 main.py
   ```
   *(Replace `main.py` with your actual filename if different).*

## Example Output

```text
a*x^2 + b*x + c = 0
Enter the coefficient of x^2: 1

1.0*x^2 + b*x + c = 0
Enter the coefficient of x: -5

1.0*x^2 - 5.0*x + c = 0
Enter the free term: 6

1.0*x^2 - 5.0*x + 6.0 = 0

First solution: 3.0
Second solution: 2.0

Enter -q- for quitting: q

Thanks for using the program
```
