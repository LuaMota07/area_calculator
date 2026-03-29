import math

def main():
    while True:
        print("==================")
        print("Area Calculator 📐")
        print("==================\n")
        print("1) Triangle")
        print("2) Rectangle")
        print("3) Square")
        print("4) Circle")
        print("5) Quit\n")

        choice = input("Which shape: ")

        if choice == "1":
            base = float(input("\nBase: "))
            height = float(input("Height: "))
            area = (base * height) / 2
            print(f"\nThe area is {area}\n")

        elif choice == "2":
            length = float(input("\nLength: "))
            width = float(input("Width: "))
            area = length * width
            print(f"\nThe area is {area}\n")

        elif choice == "3":
            side = float(input("\nSide: "))
            area = side ** 2
            print(f"\nThe area is {area}\n")

        elif choice == "4":
            radius = float(input("\nRadius: "))
            area = math.pi * radius ** 2
            print(f"\nThe area is {area}\n")

        elif choice == "5":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid choice, please try again.\n")

if __name__ == "__main__":
    main()