from Packages import auth, account, acc_pin, transactions, checks

print('======== ATM ========')

## AUTHENTICATION
pin= 1234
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

    try:
        choice = int(input("Enter choice:"))
    except ValueError :
        print("Enter a valid input")
        continue
    if choice <= 0 or choice > 6:
            print("Enter a valid input")
    else:

        if choice == 1:
            account.balance()

        elif choice == 2:
            amount = float(input("Enter amout to deposit:"))
            if checks.check_amount(amount):
                account.deposit(amount)
        
        elif choice == 3:
            amount = float(input("Enter amout to withdraw:"))
            if checks.check_amount(amount):
                account.withdraw(amount)
        
        elif choice == 4:
            acc_pin.change_pin(pin)
        
        elif choice == 5:
            transactions.show_trans_history()
        
        elif choice == 6:
            print("Exiting...")
            state = False