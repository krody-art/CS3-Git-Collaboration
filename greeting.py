while True:
    try:
        user = str(input("Please enter your username: "))
        print(f"Welcome ,{user}. What can I do for you?")
        break
    except ValueError:
        print("Sorry this username is invalid.")
