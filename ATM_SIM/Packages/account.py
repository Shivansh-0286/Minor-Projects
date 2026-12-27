user_balance = 2000

def balance():
    print(f"Current Balance:{user_balance}")

def deposit(money):
    global user_balance
    user_balance += money
    print("Deposit successful.")
    balance()

def withdraw(money):
    global user_balance
    user_balance -= money
    print("Withdrawl successful.")
    balance()

