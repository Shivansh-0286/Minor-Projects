user_balance = 2000

def balance():
    print(f"Current Balance:{user_balance}")

def deposit(amount):
    global user_balance
    user_balance += amount
    print("Deposit successful.")
    balance()

def withdraw(amount):
    global user_balance
    user_balance -= amount
    print("Withdrawl successful.")
    balance()
