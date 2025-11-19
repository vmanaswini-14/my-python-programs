n=int(input("no of elements in dict : "))
d={}
for i in range(n):
    key = input("enter key :")
    value = int (input("enter value :"))
    d[key]=value
print(d)
total=sum(d.values())
print(total)