def check_input(user_input, datatype):
        try:
            value = datatype(user_input)
        except (ValueError, TypeError):
            print("Enter a valid input")
            return None
    
        return value


