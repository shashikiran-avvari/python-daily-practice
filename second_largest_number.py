def second_largest(arr):
    largest=second_largest=float('-inf')
    for num in arr:
        if num>largest:
            second_largest=largest
            largest=num
            
        elif num>second_largest and num!=largest:
            second_largest=num
    print("second largest number in a given list",second_largest)

arr = [10, 50, 20, 80, 30]
second_largest(arr)