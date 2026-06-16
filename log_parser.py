import pathlib as p

path = p.Path("~/Documents/server.log").expanduser()

warn = {}
error = {}
counter1 = 1
counter2 = 1
with open(path, "r") as f:
    for i in f:
        a = str.split(i)

        if a[2].casefold() == "warn":
            warn[a[3]] = counter1
            counter1 += 1

        elif a[2].casefold() == "error":
            error[a[3]] = counter2
            counter2 += 1

for ip, count in warn.items():
    if count > 2:
        print(
            f"this dude {ip} is definetly trying a brute force, failed attempts ({count})"
        )

for ip, count in error.items():
    if count >= 1:
        print(
            f"this mate {ip} is trying to access a sudo account without authorization, failed attempts ({count})"
        )
