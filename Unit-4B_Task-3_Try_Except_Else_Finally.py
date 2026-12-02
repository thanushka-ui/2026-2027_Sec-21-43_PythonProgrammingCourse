try:
    text = input("Enter a number: ")  # e.g. input("Enter a number: ")
    number = int(text)
except ValueError:  # ValueError
    print("That is not a valid integer.")
else:
    print("Square:", number * number)  # e.g. number * number
finally:
    print("Program finished.")  # e.g. "Program finished."