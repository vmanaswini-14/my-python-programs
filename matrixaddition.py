r1,c1=map(int,input("enter row and colum :").split())
m1=[]
for i in range (r1):
    row1=[]
    for j in range (c1):
         value = int(input("enter element 1st matrix :"))
         row1.append(value)
    m1.append(row1)
for row1 in m1:
    print(row1)
m2=[]
for i in range (r1):
    row1=[]
    for j in range (c1):
         value = int(input("enter element 2nd matrix  :"))
         row1.append(value)
    m2.append(row1)
for row1 in m2:
   print(row1)

result=[]
for i in range (r1):
    ro=[]
    for j in range (c1):
        ro.append(m1[i][j]+m2[i][j])
    result.append(ro)
print("addition = :")
for ro in result:
   print(ro)
