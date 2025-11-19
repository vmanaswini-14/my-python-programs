n=int(input("Enter no of elements in dict:"))
d={}
for i in range (n):
    key=input("enter key:")
    value=int(input("enter value:"))
    d[key]=value
print(d)
sorting = sorted(d.values())
print(sorting)