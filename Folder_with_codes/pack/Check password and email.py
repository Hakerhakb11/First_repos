import re


def check_all():
    first = check_email(email)
    second = check_password(password)
    if first[0] and second[0]:
        return (True, "Entire allowed")
    else:
        if first[0] == False:
            print(first[1])
            return (False, "Entire blocked")
        if second[0] == False:
            print(second[1])
            return (False, "Entire blocked")


def check_email(email):
    email_regular = r"^[a-zA-Z0-9_.]+@[a-z]+\.[a-z]+$"
    email_pattern = re.compile(email_regular)
    if email_pattern.fullmatch(email):
        return (True, (f'Email:({email}) is valid'))
    else:
        return (False, (f'Email:({email}) is not correct'))


def check_password(password):
    password_pattern1 = re.compile(r"^\S*$")
    password_pattern2 = re.compile(r"\S{8,}")
    password_pattern3 = re.compile(r"^.*[a-z]+.*$")
    password_pattern4 = re.compile(r"^.*[A-Z]+.*$")
    password_pattern5 = re.compile(r"^.*[0-9]+.*$")
    password_pattern6 = re.compile(r"^.*[!@#$%^&*()\.]+.*$")
    if not re.fullmatch(password_pattern1, password):
        return (False, "Don't write whitespase")
    if not re.fullmatch(password_pattern2, password):
        return (False, 'Password must be more than 8 symbols')
    if not re.fullmatch(password_pattern3, password):
        return (False, "Password don't have lovercase simbols")
    if not re.fullmatch(password_pattern4, password):
        return (False, "Password don't have uppercase simbols")
    if not re.fullmatch(password_pattern5, password):
        return (False, "Password don't have integer simbols")
    if not re.fullmatch(password_pattern6, password):
        return (False, "Password don't have special simbols")
    return (True, (f'Password ({password}) is valid'))


while True:
    email = input("Enter the Email:")
    password = input("Enter the Password:")
    result = check_all()
    if result[0]:
        print(result[1])
        break
