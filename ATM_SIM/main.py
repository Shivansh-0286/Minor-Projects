from Packages.auth import authenticate_user

print('======== ATM ========')

## AUTHENTICATION
pin = 1234
authenticate_user(pin)

# ###
# while attempts:
#     if user_pin == pin:
#         print("PIN VERIFIED!")
#         print("Access Granted...")
#         give_access = True
#     else:
#         print("Incorrect Pin")
#         print(f"Attempts left:{attempts-1}")
#         attempts = attempts-1

# if attempts == 0:
#     print("Access Denied...")
#     print("Exiting")