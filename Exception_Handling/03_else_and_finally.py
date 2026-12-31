# Using else and finally

try:
    num = int(input("Enter a number: "))

except ValueError:
    print("Invalid input!")

else:
    print("You entered:", num)

finally:
    print("Execution completed.")
