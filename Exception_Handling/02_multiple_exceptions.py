# Handling Multiple Exceptions

numbers = [10, 20, 30]

try:
    index = int(input("Enter an index: "))
    print("Value:", numbers[index])

except ValueError:
    print("Please enter an integer.")

except IndexError:
    print("Index does not exist.")

except TypeError:
    print("Invalid data type.")

except Exception as e:
    print("Unexpected error:", e)
