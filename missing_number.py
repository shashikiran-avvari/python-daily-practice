arr=[1,2,3,4,5,6,8,9]
n=9

expected=n*(n+1)//2
actual=sum(arr)
missing=expected-actual
print("The missing number is",missing)
arr.append(missing)
print("updated list:",sorted(arr))
