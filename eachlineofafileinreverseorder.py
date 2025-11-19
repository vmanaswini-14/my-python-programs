n=input("Enter file name:")

with open(n,'r') ass f:
     for line in f:
         print(line[::-1].split())