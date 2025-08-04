import string


# takes password, and character length requirement.
# Returns a bool indicating whether password meets length requirement
def checklength(password: str, req: int):
    return len(password) == req


# takes password, and number of uppercase characters required.
# returns a bool indicating whether password meets upper case number requirements
def uppercase(password: str, req: int):
    upper = 0
    for item in password:
        if item.isupper():
            upper += 1

    return upper == req


# takes password, and number of lowercase characters required.
# returns a bool indicating whether password meets lower case number requirements
def lowercase(password: str, req: int):
    lower = 0
    for item in password:
        if item.islower():
            lower += 1
    return lower == req


# takes password, and number of numerical characters required.
# returns a bool indicating whether password meets numeric character number requirements
def numcheck(password: str, req: int):
    numbers = 0
    for item in password:
        if item.isdigit():
            numbers += 1
    return numbers == req


# takes password, and number of special characters required.
# returns a bool indicating whether password meets special character number requirements
def specialcheck(password: str, req: int):
    specials = 0
    for item in password:
        if item in string.punctuation:
            specials += 1
    return specials == req


# takes password and compares it to the list of most common used passwords in common.txt
# returns a bool indicating whether the password is in the list
def checkcommon(password: str, ):
    with open("common.txt", "r") as f:
        common_passwords = set(f.read().splitlines())
    return password in common_passwords


def main():
    fail = False

    while not fail:
        password = " '\n'"
        if checkcommon(password):
            print("Your password is common and can't be used.")
            fail = True
        else:
            print("Your password is not commonly used.")

            fail = True


main()

