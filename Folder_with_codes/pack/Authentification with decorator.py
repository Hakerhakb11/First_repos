def is_user_auth(a):
    if int(a) == 123:
        return True
    else:
        return False


def profile_auth(fn):
    def wrapper(*arg, **kwarg):
        a = input("Enter the password:")
        if is_user_auth(a):
            print("Authintication is passed succesfully")
            return fn(*arg, **kwarg)
        else:
            raise Exception("Password is incorrect")
    return wrapper


@profile_auth
def do():
    print("Somethink, what need to do after cheking...")


try:
    do()
except Exception as e:
    print(e)
