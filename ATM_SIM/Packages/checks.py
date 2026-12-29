
# def check_choice(choice):
#     try:
#         choice = int(choice)
#     except (ValueError, TypeError):
#         print("Enter a valid input")
#         return None
    
#     if choice <= 0 or choice > 6:
#         print("Enter a valid input")
#         return None

#     return choice

# def check_amount(amount):
#     try:
#         amount = float(amount)
#     except (ValueError, TypeError):
#         print("Enter a valid amount")
#         return None
    
#     if amount <= 0:
#         print("Enter a valid amount")
#         return None
    
#     return amount    

def check_input(user_input, datatype):
        try:
            value = datatype(user_input)
        except (ValueError, TypeError):
            print("Enter a valid input")
            return None
        
        # if choice <= 0 or choice > 6:
        #     print("Enter a valid input")
        #     return None
    
        return value
