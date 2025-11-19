r=int(input("enter no of rows in matrix:"))
c=int(input("enter no of columns in matrix:"))
matrix=[]
for i in range(r):
    rows=[]
    for j in range(c):
       value=int(input("enter the element: "))
       rows.append(value)
    matrix.append(rows)
for row in matrix:
    print(row)
