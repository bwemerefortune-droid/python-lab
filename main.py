from utils import calculate_square, calculate_cube, greet


def main():
    name = input("Enter your name: ")
    print(greet(name))

    number = float(input("Enter a number: "))

    square = calculate_square(number)
    cube = calculate_cube(number)

    print(f"Square: {square}")
    print(f"Cube: {cube}")


if __name__ == "__main__":
    main()