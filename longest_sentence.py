def myfunction(arr):
    largest=smallest=arr[0]
    for num in arr:
        if num>largest:
            largest=num
        if num<smallest:
            smallest=num
    print("largest number",largest)
    print("smallest number",smallest)
        
arr = [10, 50, 20, 80, 30]
myfunction(arr)