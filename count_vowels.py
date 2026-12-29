txt=input("Enter any text:")
count_v=0
count_c=0
for ch in txt:
    if ch in "aeiou":
        count_v+=1
    else:
        count_c+=1
        
print("Total vowels in txt:",count_v)
print("Total consonants in text:",count_c)
