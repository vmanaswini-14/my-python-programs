#include <stdio.h>
int n, visited[10]={0},adj[10][10];
void dfs(int v)
{
int i ;
visited[v]=1;
printf("%d",v);

for (i=0;i<n;i++)
if(adj[v][i]==1 && visited[i]==0)
{
dfs(i);
}
}
int main()
{
int n,i,start;
printf("enter no of elements "):
scanf("%d",&n);
printf("enter elements "):
for(i=0;i<n;i++)
scanf("%d",&n);
printf("DFS traversal = "):
dfs(start)
return 0;
}