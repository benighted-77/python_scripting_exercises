import re

while True:
    a = input("print your password here too check if it is a solid password :\n")

    if len(a) < 16:
        print("a strong password should have at least 16 characters")
    elif not re.search(r"[a-z]", a):
        print("you should at least have one lower case letter in your code ")
    elif not re.search(r"[A-Z]", a):
        print("there should be at least one upper case letter in the password ")
    elif not re.search(r"[0-9]", a):
        print("there should be at least a number in your password")
    elif not re.search(r"[\W_]", a):
        print("there are no symbol, all strong passwords have a symbol")
    else:
        print("nice, very strong indeed")
        break
