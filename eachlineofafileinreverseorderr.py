name=input("enter file name : ")
with open(name,'r') as f:
     for line in f:
         print(line.split()[::-1])