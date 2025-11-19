n=input("enter file name:")
with open(n,'r') as f:
      lines=f.readlines()
lines.sort()
print("sorted file = ")
for line in lines:
     print(line)