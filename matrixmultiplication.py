r1,c1=map(int , input("enter no of rows and coloums  in 1st matrix:").split())
m1=[]
for i in range (r1):
     row1=[]
     for j in range (c1):
         value=int(input("enter elements in 1st matric:"))
         row1.append(value)
     m1.append(row1)
print("matrix1=")
for row1 in m1:
    print(row1)


r2,c2=map(int , input("enter no of rows in 2nd matrix:").split())
m2=[]
for i in range (r2):
     row2=[]
     for j in range (c2):
         value=int(input("enter elements in 2nd matric:"))
         row2.append(value)
     m2.append(row2)
print("matrix2=")
for row2 in m2:
    print(row2)

result=[]
if c1==r2 :
   for i in range (r1):
       r=[]
       for j in range (c2):
           s=0
           for k in range(c1):
               s=s+m1[i][k]*m2[k][j]
           r.append(s)
       result.append(r)
print("result = ")
for r in result:
    print(r)