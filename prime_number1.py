while True:
    num=int(input("Enter any number:"))
    if num==0:
        print("Invalid number")
        break
    
    if num>1:
        for i in range(2,num):
            if num%i==0:
                print(num,"Not prime")
                break
        else:
            print(num,"is prime")
    