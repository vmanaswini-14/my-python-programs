n = int(input('enter number n : '))
a=0 #taking initial values
b=1
for i in range (0,n):
    print(a  , end = " ")
    c = a+b #first adding a,b the storing in b
    a=b #now changing a and b values to next values
    b=c


