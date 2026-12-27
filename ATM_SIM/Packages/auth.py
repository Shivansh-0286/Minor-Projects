def authenticate_user(pin):
    attempts = 3
    while attempts:
        user_pin = int(input("Enter pin: "))
        if user_pin == pin:
            print()
            print("PIN VERIFIED!")
            print("Access Granted...")
            return
        else:
            print("Incorrect Pin")
            print(f"Attempts left:{attempts-1}")
            attempts = attempts-1

    if attempts == 0:
        print("Access Denied...")
        print("Exiting")