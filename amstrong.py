num=int(input("Enter any number:"))
temp=num
s=0
power=len(str(num))

while temp>0:
    r=temp%10
    s=s+r**power
    temp=temp//10
    
if s==num:
    print("Amstrong")
else:
    print("Not Amstrong")