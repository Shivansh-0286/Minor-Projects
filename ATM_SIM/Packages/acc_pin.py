def change_pin(pin):
    set_pin = False
    while not set_pin:
        old_pin = int(input("Enter current pin:"))
        if old_pin == pin:
            print()
            print("NOTE: PIN can only be 4 numeric digits -")

            new_pin = int(input("Enter new pin:"))
            if(new_pin == int(input("Confirm new pin:"))):
                pin = new_pin
                print("PIN Updated Successfully.")
                set_pin = True
            else: 
                print("PIN doesn't match")
        else:
            print("Incorrect PIN")
            print("Try again")