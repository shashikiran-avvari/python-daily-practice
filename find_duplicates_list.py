def find_duplicates(arr):
    duplicates=[]
    for num in arr:
        if arr.count(num)>1 and num not in duplicates:
            duplicates.append(num)
    print("Duplicates are:",duplicates)
        
arr = [1, 2, 3, 4, 2, 5, 3]
find_duplicates(arr)