#reverse each word in a given sentence
#result=" ".join(word[::-1] for word in txt.split())
def reverse_sentence(s):
    words=s.split()
    result=[]
    for word in words:
        result.append(word[::-1])
    return " ".join(result)
        
    

txt=input("Enter any sentence:")
print(reverse_sentence(txt))