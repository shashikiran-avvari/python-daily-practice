#Python program to find duplicate characters in a string
txt="programming"
for ch in set(txt):
    if txt.count(ch)>1:
        print(ch)