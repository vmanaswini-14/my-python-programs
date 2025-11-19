#include <stdio.h>
int main()
{
int visisted[10]={0];
int i,j,n,start;
int queue[10],front = 0;rear = 0;
int adj[10][10];
printf("enter no of elements = "):
scanf("%d",&n);
printf("enter elements = "):
for(i=0;i<n;i++)
scanf("%d",&a[i]);
printf("enter starting vertex from 0 to %d",n-1);
scanf("%d",&start);
queue[rear++]=start;
visited[start]=1;
print("BFS traversal = ");
while(front<rear)
{
int node = queue[front++];
printf("%d",node);
for(i=0;i<n;i++)
{
if(adj[node][i]==1 && visited[i])
{
queue[rear++]=i;
visited[i]=1;
}
}
}
return 0 ;
}