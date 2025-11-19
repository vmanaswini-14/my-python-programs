n = int(input('enter number n : '))
for i in range (2,n):
    if n%i==0 :
        print("NOT A PRIME NUMBER!!")
        break
else:
    print("PRIME NUMBER")