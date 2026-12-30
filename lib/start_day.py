import sys

import requests

YEAR = 2026
day = sys.argv[1]

URL = f"https://adventofcode.com/{YEAR}/day/{day}/input"
with open("cookie.txt", "r") as f:
    cookie = f.read()

r = requests.get(URL, headers={"Cookie": cookie})

with open(f"inputs/day{day}.txt", "w") as f:
    f.write(r.text)

with open(f"inputs/test{day}.txt", "w") as f:
    pass # create empty file

with open("lib/template.py", "r") as f: 
    template = f.read()

with open(f"day{day}.py", "w") as f:
    f.write(template)