import numpy as np

def create_array():
    print("Select the type of array to create:")
    print("1. 1D Array")
    print("2. 2D Array")
    print("3. 3D Array")
    ch = int(input("Enter your choice: "))

    if ch == 1:
        size = int(input("Enter number of elements: "))
        arr = list(map(int, input("Enter elements separated by space: ").split()))
        return np.array(arr)

    elif ch == 2:
        r = int(input("Enter number of rows: "))
        c = int(input("Enter number of columns: "))
        elements = list(map(int, input("Enter elements: ").split()))
        return np.array(elements).reshape(r, c)

    elif ch == 3:
        d = int(input("Enter number of dimensions: "))
        r = int(input("Enter number of rows: "))
        c = int(input("Enter number of columns: "))
        elements = list(map(int, input("Enter elements: ").split()))
        return np.array(elements).reshape(d, r, c)

def math_operations(arr):
    print("Choose a mathematical operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    ch = int(input("Enter your choice: "))

    second = list(map(int, input("Enter same size array elements: ").split()))
    arr2 = np.array(second).reshape(arr.shape)

    if ch == 1:
        print("\nResult of Addition:")
        print(arr + arr2)
    elif ch == 2:
        print("\nResult of Subtraction:")
        print(arr - arr2)
    elif ch == 3:
        print("\nResult of Multiplication:")
        print(arr * arr2)
    elif ch == 4:
        print("\nResult of Division:")
        print(arr / arr2)

def combine_split(arr):
    print("Choose an option:")
    print("1. Combine arrays")
    print("2. Split array")
    ch = int(input("Enter your choice: "))

    if ch == 1:
        second = list(map(int, input(
            "Enter elements of another array to combine: ").split()))
        arr2 = np.array(second).reshape(arr.shape)
        print("Combined Array (Vertical Stack):")
        print(np.vstack((arr, arr2)))

    elif ch == 2:
        print("Splitted Arrays:")
        print(np.hsplit(arr, 2))

def sort_search(arr):
    print("Choose an option:")
    print("1. Search a value")
    print("2. Sort the array")
    print("3. Filter values")
    ch = int(input("Enter your choice: "))

    if ch == 1:
        x = int(input("Enter value to search: "))
        result = np.where(arr == x)
        print("Found at index/indices:", result)

    elif ch == 2:
        print("Sorted Array:")
        print(np.sort(arr, axis=None).reshape(arr.shape))

    elif ch == 3:
        val = int(input("Enter filter number: "))
        print("Filtered Values:")
        print(arr[arr > val])

def stats(arr):
    print("Choose an aggregate/statistics operation:")
    print("1. Sum")
    print("2. Mean")
    print("3. Median")
    print("4. Variance")
    print("5. Standard Deviation")
    ch = int(input("Enter your choice: "))

    if ch == 1:
        print("Sum :", np.sum(arr))
    elif ch == 2:
        print("Mean :", np.mean(arr))
    elif ch == 3:
        print("Median :", np.median(arr))
    elif ch == 4:
        print("Variance :", np.var(arr))
    elif ch == 5:
        print("Std. Dev. :", np.std(arr))


print("Welcome to the Numpy Analyzer!\n")

arr = None

while True:
    print("\nChoose an option:")
    print("1. Create a Numpy Array")
    print("2. Perform Mathematical operations")
    print("3. Combine or split Arrays")
    print("4. Search, Sort, or Filter Arrays")
    print("5. Compute Aggregates and Statistics")
    print("6. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        arr = create_array()
        print("Array created successfully:")
        print(arr)

    elif choice == 2:
        if arr is not None:
            math_operations(arr)
        else:
            print("Create an array first!")

    elif choice == 3:
        if arr is not None:
            combine_split(arr)
        else:
            print("Create an array first!")

    elif choice == 4:
        if arr is not None:
            sort_search(arr)
        else:
            print("Create an array first!")

    elif choice == 5:
        if arr is not None:
            stats(arr)
        else:
            print("Create an array first!")

    elif choice == 6:
        print("Thank you for using the Numpy Analyzer!\nGoodbye!")
        break
    else:
        print("Invalid option! Try again.")