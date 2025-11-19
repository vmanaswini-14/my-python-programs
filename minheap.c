#include <stdio.h>
# define MAX 100
int heap[MAX];
int size=0;
void swap(int *a, int *b)
{ 
int t=*a;
*a=*b;
*b=t;
}
void heapifup(int index)
{
int parent = (index-1)/2;
while(index>0 && heap[parent]>heap[index])
{
swap(&heap[index],heap[parent])
index=parent;
parent=(index-1)/2;
}
}
void insert(int value)
{
heap[size] = value;
heapifup(size);
size++;
print("inserted = ",value;
}
void heapifdown(int index)
{
int smallest = index;
int left = 2*index +1;
int right = 2*index+2;
if(left<size && heap[left] < heap[smallest])
smallest = left;
if(right<size && heap[right] < heap[smallest])
smallest = right;
if(smallest != index)
{
swap (&heap[index],&heap[smallest])
heapifdown(smallest);
}
int extractmin()
{
if(size==0)
print("heap is empty"):
return -1;

int root = heap[0];
heap[0]=heap[size-1];
size--;
heapifup(0);
return root;
}
void display()
{
if(size==0)
printf("heap is empty");

else
print("min heap")
for ( int i=0;i<size;i++)
printf("%d",heap[i]);
printf("\n");
}
int main()
{
int ch,value;
while(1)
{
printf("1.insert\n2.extractmin\n3.display\n4.exit\n");
printf("enter choice"):
scanf("%d",&ch);
switch(ch)
{
case1;
printf("enter value ");
scanf("%d",&value);
insert(value);
break;
case2:
value=extractmin();
if(value!=-1)
print("extracted element = ",value);
break;
case3:
display();
break;
case4:
return 0;
default: print("invalid choice");
}
}
}