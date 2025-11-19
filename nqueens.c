#include <stdio.h>
#include <math.h>
int i,j,n,board[100];
void issafe(int row,int col)
{
for(i=0;i<row;i+)
{
if(board[i]==col || abs(board[i]-col)==abs(i-row))
{
return 1;
}
return 0;
}
void printboard()
{
for(i=1;i<n;i++)
{
for(j=1;j<n;j++)
{
if(board[i]=j)
{
print("1 ");
}
else
{
print("0 ");
}
printf("\n");
}
printf("\n");
}
void slove(int row)
{
if(row>n)
printboard();
return;
}
for(int col=1;col<=n;col++)
{
if(issafe(row,col)
{
board[row]=col;
slove(row+1);
}
int main()
{
printf("enter N value = ");
scanf("%d",&n);
slove(1);
return 0 ;
}

