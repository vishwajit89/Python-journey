# Raising and Creating Custom Exceptions

class InvalidAgeError(Exception):
    pass


def check_age(age):

    if age < 0:
        raise InvalidAgeError("Age cannot be negative.")

    if age < 18:
        print("You are under 18.")

    else:
        print("You are 18 or above.")


try:
    age = int(input("Enter your age: "))
    check_age(age)

except ValueError:
    print("Enter a valid integer.")

except InvalidAgeError as e:
    print("Custom Error:", e)
