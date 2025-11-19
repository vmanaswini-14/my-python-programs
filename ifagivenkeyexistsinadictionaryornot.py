n=int(input("Enter no of elements in dict:"))
d={}
for i in range (n):
    key=input("enter key:")
    value=input("enter value:")
    d[key]=value
print(d)
element=input("enter value to check :")
if element in d.values() :
    print("found")
else:
    print("not found")