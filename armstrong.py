sum = 0
n=int(input('Enter number : '))
order = len(str(n))
temp = n
while n>0:
    last_digit = n%10
    sum = sum + last_digit ** order 
    n=n//10
if sum == temp :
    print('IS ARMSTRONG')
else:
    print('NOT A ARMSTRONG')