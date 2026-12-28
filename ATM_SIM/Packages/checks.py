def check_amount(amount):
    try:
        amount = float(amount)
    except ValueError or TypeError:
        print("Enter a valid amount")
        return
    if amount <= 0:
        print("Enter a valid amount")
    else : return True

def check_choice(choice):
    try:
        choice = int(choice)
    except ValueError or TypeError:
        print("Enter a valid input")
        return
    if choice <= 0 or choice > 6:
        print("Enter a valid input")
    else: return True    