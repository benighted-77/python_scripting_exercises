def choice():
    while True:
        choice = input("print 1 if you want to encrypt or 2 if you want to decrypt : ")

        if choice == "1" or choice == "2":
            break
        else:
            print("the choice must absolutely be 1 or 2")

    if choice == "1":
        return print(encrypt())

    elif choice == "2":
        return print(decrypt())


def encrypt():
    message = list(input("what is the message that you want encrypted with caeser : "))

    k = int(input("choose the key for the cypher(it must be a number !) "))
    c = 0
    final_cypher = ""
    for i in message:
        if i == i.upper() and i.isalpha():
            c = ((ord(i) - 65) + k) % 26 + 65
            final_cypher += chr(c)

        elif i == i.lower() and i.isalpha():
            c = ((ord(i) - 97) + k) % 26 + 97
            final_cypher += chr(c)
        else:
            final_cypher += i

    return final_cypher


def decrypt():
    message = list(input("what is the message that you want to decrypt with caeser : "))

    k = int(input("choose the key for the decypher(it must be a number !) "))
    c = 0
    final_decypher = ""

    for i in message:
        if i == i.upper() and i.isalpha():
            c = ((ord(i) - 65) - k) % 26 + 65
            final_decypher += chr(c)

        elif i == i.lower() and i.isalpha():
            c = ((ord(i) - 97) - k) % 26 + 97
            final_decypher += chr(c)
        else:
            final_decypher += i
    return final_decypher


choice()
