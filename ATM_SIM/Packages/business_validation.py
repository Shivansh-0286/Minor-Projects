def val_choice(choice):
    if choice == None:
        return
    if choice <= 0 or choice > 6:
        print("Enter a valid input: ")
    return choice