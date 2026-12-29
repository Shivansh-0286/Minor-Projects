def val_choice(choice):
    if choice == None: return
    if choice <= 0 or choice > 6:
        print("Enter a valid input ")
        return None
    return choice

def val_amount(amount):
    if amount == None: return
    if amount <= 0:
        print("Enter a valid amount")
        return None
    return amount