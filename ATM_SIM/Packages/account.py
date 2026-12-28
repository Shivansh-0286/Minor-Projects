from Packages import transactions

user_balance = 2000

def balance():
    print(f"Current Balance:{user_balance}")

def check (amount):
    if amount <= 0:
        print("Enter a valid amount")
    else : return True
    
def deposit(amount):
    global user_balance
    user_balance += amount
    print("Deposit successful.")
    balance()
    transactions.record_transaction("Deposit", amount, user_balance)

def withdraw(amount):
    global user_balance
    user_balance -= amount
    print("Withdrawl successful.")
    balance()
    transactions.record_transaction("Withdrawal", amount, user_balance)
