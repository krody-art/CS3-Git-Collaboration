while True:                                       #Loops the second line until the user enters a valid name
    username =    input("Please enter your name: ")                 #Requests the user to enter their username

    if not username:                                            #Determines if the username is empty
      print("Username cannot be empty.")
    else:                                                            #Executes if first condition is false
      print(f"Welcome {username}, What can I do for you today?")
      break                                                          #Stops the programming from repeating