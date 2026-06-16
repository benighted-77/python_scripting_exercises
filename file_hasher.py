import hashlib
from pathlib import Path

paths = Path("~/Documents/random").expanduser()


hash_list = {}

for file in paths.rglob("*.txt"):
    if file.is_file():
        hash_tool1 = hashlib.sha256()

        with open(file, "rb") as f:
            a = f.read()

            hash_tool1.update(a)

            h1 = hash_tool1.hexdigest()

            if h1 in hash_list:
                hash_list[h1].append(str(file))

                print(f"there is a duplicate hash for the path : {str(file)}")

            else:
                hash_list[h1] = [str(file)]

                print(f"hash appended to {str(file)}")

print(hash_list)
