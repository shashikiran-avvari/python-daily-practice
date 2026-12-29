arr = [1, 2, 3, 2, 4, 3, 5]
# result=[]

# for num in arr:
#     if num not in result:
#         result.append(num)
# print("the updated list are:",result)

result=list(dict.fromkeys(arr))
print(result)