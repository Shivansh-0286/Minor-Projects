transactions = []

def record_transaction(trans_type, amount, user_balance):
    trans ={
        trans_type : amount,
        "Balance" : user_balance
    }
    transactions.append(trans)

def show_trans_history():
    print("=====TRANSACTION HISTORY=====")
    for trans in transactions:
        for keys in trans:
            print(f"{keys}: {trans[keys]}")
        
        print()