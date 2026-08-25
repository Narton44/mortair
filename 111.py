import math

def root_search(i):
    root = math.sqrt(i)
    return root


def fact_search(i):
    fact = math.factorial(i)
    return fact

def square_equation_solve(a,b,c):
    disc = b**2 - 4*a*c
    if disc > 0:
        x_1 = ((-1) * b + root_search(disc)) / 2 * a
        x_2 = ((-1) * b - root_search(disc)) / 2 * a
        return f'x_1 = {x_1}\nx_2 = {x_2}'
    elif disc == 0:
        x_1 = ((-1) * b) / 2 * a
        return f'single x = {x_1}'
    else:
        return 'The equation has no roots'

def graph_draw():
    pass

def main():

    while True:

        print('*'*40)
        print("choose action:")
        print("1 - find square root:")
        print("2 - find factorial:")
        print("3 - solve square equation")
        print("4 - graph drawing (reserved)")
        print("5 - exit program:")
        print('*'*40)
        action = input("enter the action: \n")

        if  action == '5':
            print("so-long!")
            return False
        elif action == '1':
            i = int(input("enter the number: "))
            print('square root = ', root_search(i))
        elif action == '2':
            i = int(input("enter the number: "))
            print('factorial = ', fact_search(i))
        elif action == '3':
            a = int(input("enter the 'a' from equation: "))
            b = int(input("enter the 'b' from equation: "))
            c = int(input("enter the 'c' from equation: "))
            print(square_equation_solve(a,b,c))
        else:
            print("enter correct number")

if __name__ == "__main__":
    main()
