sum = 0
n = int(input("enter the number : "))
while n > 0:
    lastdigit = n%10
    sum = lastdigit +sum
    n=n//10
print(sum)
