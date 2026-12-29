#non repeated character in a given string
txt="aabbccddefg"

for ch in txt:
    if txt.count(ch)==1:
        print(ch)
        break
    