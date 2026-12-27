from Packages import auth, account

print('======== ATM ========')

## AUTHENTICATION
pin = 1234
auth.authenticate_user(pin)

print(
'''
1. Check Balance:
2. Deposit Money:
3. Withdraw Money:
4. Change PIN:
5. Transaction History:
6. Exit:
'''
)

state = True
while state:
    print()
    choice = int(input("Enter choice:"))
    print()
    
    if choice == 1:
        account.balance()
    elif choice == 2:
        money = int(input("Enter amout to deposit:"))
        account.deposit(money)
    elif choice == 3:
        money = int(input("Enter amout to withdraw:"))
        account.withdraw(money)
    elif choice == 4:
        old_pin = int(input("Enter current pin:"))
        if old_pin == pin:
            new_pin = int(input("Enter new pin:"))
            if(new_pin == int(input("Confirm new pin:"))):
                pin = new_pin
                print("PIN Updated Successfully.")
        else:
            print("Incorrect PIN")
            print