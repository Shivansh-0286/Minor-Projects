from Packages.auth import authenticate_user

print('======== ATM ========')

## AUTHENTICATION
pin = 1234
authenticate_user(pin)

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

choice = int(input("Enter choice:"))