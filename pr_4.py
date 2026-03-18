print("\nWelcome to the data analyzer and transformer program\n")


def total(data):
    return len(data)


def minimum(data):
    return min(data)


def maximum(data):
    return max(data)


def total_sum(data):
    return sum(data)


def avg(data):
    return sum(data)/len(data)


def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def ascending():
    return (f"Sorted data in ascending order: {sorted(data)}")


def descending():
    return (f"Sorted data in descending order: {sorted(data, reverse=True)}")


data = []

while True:
    print("\nMain menu:")
    print("1. Input data")
    print("2. Display data summary (Built-in functions)")
    print("3. Calculate factorial (Recursion)")
    print("4. Filter data by threshold (Lambda function)")
    print("5. Sort data")
    print("6. Display dataset statistics (Return multiple values)")
    print("7. Exit program")

    choice = int(input("\nPlease enter your choice : "))

    match choice:
        case 1:
            size = int(input("\nEnter size of 1D array: "))
            print("Enter data for 1D array :")

            for i in range(size):
                data.append(int(input("Enter elements: ")))
            print("Data has been stored successfully!")
            print()

        case 2:
            if not data:
                print("No data available. please enter data first.")
            else:
                print("Data summary:")
                print("- Total elements:", total(data))
                print("- Minimum value:", min(data))
                print("- Maximum value:", max(data))
                print("- Sum of all values:", total_sum(data))
                print("- Average values:", avg(data))

        case 3:
            n = int(input("Enter a number to calculate its factorial:"))
            print(f"Factorial of {n} is: {factorial(n)}")

        case 4:
            a = int(
                input("Enter a threshold value to filter out data above this value:"))
            t = []
            for i in data:
                if i >= a:
                    t.append(i)
            print(f"Filtered data (values >= {a}): {t}")

        case 5:
            if len(data) == 0:
                print("Data is empty, press 1 to input data")
            else:
                print("Choose sorting option:")
                print("1. Ascending")
                print("2. Descending")

                choice = int(input("Enter your choice:"))

                match choice:
                    case 1:
                        print(f"Sorted data in ascending order:", ascending())
                    case 2:
                        print(f"Sorted data in descending order:", descending())

        case 6:
            if len(data) == 0:
                print("Data is empty, press 1 for input data")
            else:
                print("Dataset statistics:")
                print("- Minimun value:", min(data))
                print("- Maximun value:", max(data))
                print("- Sum of all values:", sum(data))
                print("- Average value:", avg(data))

        case 7:
            print(
                "\nThank you for using the data analyzer and transformer program. Goodbye!\n")
            break
