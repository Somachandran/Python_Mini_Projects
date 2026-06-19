# Create a decorator called check_login
def decorator(func):
    def wrapper():
        print("Checking login..")
        func()
        print("Access Granted")
    return wrapper
@decorator
def welcome():
    print("Welcome User")
welcome()