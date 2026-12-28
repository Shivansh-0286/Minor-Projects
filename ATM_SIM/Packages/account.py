from Packages import transactions

user_balance = 2000

def balance():
    print(f"Current Balance:{user_balance}")
    
def deposit(amount):
    global user_balance
    amount = float(amount)
    user_balance += amount
    print("Deposit successful.")
    balance()
    transactions.record_transaction("Deposit", amount, user_balance)

def withdraw(amount):
    global user_balance
    amount = float(amount)
    if amount > user_balance:
        print("Insufficient bank balance")
    else:
        user_balance -= amount
        print("Withdrawl successful.")
        balance()
        transactions.record_transaction("Withdrawal", amount, user_balance)
