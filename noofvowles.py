sum = 0
string = input("enter a string : ").lower()
n=len(string)

for i in range (0,n):
    if string[i] in 'aeiou':
        sum = sum+1
print (sum)
