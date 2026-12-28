a = "a"
b = "b"
c = "c"
d = ''
sqrt_of_d = ''
first_sol = ''
second_sol = ''
variety_of_solutions = ''
cont = ''

def show_info():
    if b != "b" and b < 0 and c != "c" and c < 0:
        print(a, "*x^2", " - ", -(b), "*x", " - ", -(c), " = 0", sep="")
    elif b != "b" and b < 0:
        print(a, "*x^2", " - ", -(b), "*x", " + ", c, " = 0", sep="")
    elif c != "c" and c < 0:
        print(a, "*x^2", " + ", b, "*x", " - ", -(c), " = 0", sep="")
    else:
        print(a, "*x^2", " + ", b, "*x", " + ", c, " = 0", sep="")
def user_input():
    global a, b, c
    show_info()
    a = float(input("Enter the coefficient of x^2: "))
    print()
    show_info()
    b = float(input("Enter the coefficient of x: "))
    print()
    show_info()
    c = float(input("Enter the free term: "))
    print()
    show_info()
def calculations():
    global d, sqrt_of_d, first_sol, second_sol, variety_of_solutions
    d = b*b - 4*a*c
    d = round(d, 9)
    if a == 0:
        if b == 0:
            if c == 0:
                variety_of_solutions = 3
            else:
                variety_of_solutions = 0
        else:
            first_sol = (-(c)) / b
            variety_of_solutions = 1
    else:
        if d > 0 :
            sqrt_of_d = d ** 0.5
            first_sol = (-(b) + sqrt_of_d) / (2 * a)
            second_sol = (-(b) - sqrt_of_d) / (2 * a)
            variety_of_solutions = 2
        elif d == 0:
            first_sol = (-(b)) / (2 * a)
            variety_of_solutions = 1
        else:
            variety_of_solutions = 0
    if first_sol == 0:
        first_sol = 0.0
    if second_sol == 0:
        second_sol = 0.0
def show_solutions():
    if variety_of_solutions == 0:
        print()
        print("No real solutions")
    if variety_of_solutions == 1:
        print()
        print("The only solution: ", first_sol)
    if variety_of_solutions == 2:
        print()
        print("First solution: ", first_sol)
        print("Second solution: ", second_sol)
    if variety_of_solutions == 3:
        print()
        print("There are infinitely many solutions")
def reset_variables():
    global a, b, c
    a = "a"
    b = "b"
    c = "c"

while cont != "q":
    print("")
    user_input()
    calculations()
    show_solutions()
    reset_variables()
    cont = input("\n" "Enter -q- for quitting: ")

print("\n" "Thanks for using the program")