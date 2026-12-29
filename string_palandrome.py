#python program whether string is palandrome or not

txt=input("Enter any text:")
rev=""
for ch in txt:
    rev=ch+rev
if txt==rev:
    print("palandrom")
else:
    print("Not palandrome")