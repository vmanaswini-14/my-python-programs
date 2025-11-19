string = input("Enter a string: ")
n=len(string)
for i in range (0,n):
    if i%2==0:
        print(string[i].upper(),end="")
    else:
        print(string[i].lower(),end="")