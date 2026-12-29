from Packages import auth, account, acc_pin, transactions, checks
from Packages.business_validation import val_choice, val_amount

print('======== ATM ========')

## AUTHENTICATION
pin = 1234
auth.authenticate_user(pin)

#new file for these options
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
 
    choice = val_choice(checks.check_input(input("Enter a choice: "), int))
    
    if choice is not None:

        if choice == 1:
            account.balance()
        
        elif choice == 2:
            amount = val_amount(checks.check_input(input("Enter amount to deposit:"), float))
            if amount is not None:
                account.deposit(amount)
        
        elif choice == 3:
            amount = val_amount(checks.check_input(input("Enter amount to withdraw:"), float))
            if amount is not None:
                account.withdraw(amount)
        
        elif choice == 4:
            acc_pin.change_pin(pin)
        
        elif choice == 5:
            transactions.show_trans_history()
        
        elif choice == 6:
            print("Exiting...")
            state = False
