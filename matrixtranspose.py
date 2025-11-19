r=int(input("enter no of rows in matrix:"))
c=int(input("enter no of columns in matrix:"))
matrix=[]
for i in range(r):
    rows=[]
    for j in range(c):
       value=int(input("enter the element: "))
       rows.append(value)
    matrix.append(rows)
print("matrix = ")
for row in matrix:
    print(row)


m1=[]
for i in range(c):
    rows=[]
    for j in range(r):
         rows.append(matrix[j][i])
    m1.append(rows)
print("matrix transpose = ")
for row in m1:
    print(row)

