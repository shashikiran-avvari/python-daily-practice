arr = [0, 1, 0, 3, 12]

result=[x for x in arr if x!=0]
result=result+[0]*(len(arr)-len(result))
print(result)