a = int(input('enter number : '))
b = int(input('enter number : '))
c =  int(input('enter number : '))
if a>b and a>c:
    print("greatest numbers = ",a)
elif b>c and b>a:
    print("greatest numbers = ",b)
else:
    print("greatest numbers = ",c)