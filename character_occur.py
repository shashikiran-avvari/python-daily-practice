#python code to find character occurance in a text

txt=input("Enter any text:")

for ch in set(txt):
    print(ch,txt.count(ch))