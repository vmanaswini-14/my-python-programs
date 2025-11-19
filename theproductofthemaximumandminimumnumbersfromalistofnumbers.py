def num(n):
   a=max(n)
   b=min(n)
   return a,b

n=list(map(int,input("enter numbers:").split()))
a,b=num(n)
print (a)
print(b)
print("product of max and min value in list is : ",(a*b))