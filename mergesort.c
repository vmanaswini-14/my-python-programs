include <stdio.h>
void merge(int a, int left , int right , int mid)
{
int temp[100];
int i = left;
int j = mid+1;
int k = 0;
while(i<=mid && i<=right)
{
if(a[i]<a[j])
{
temp[k++]=a[i++];
}
else
{
temp[k++]=a[j++]
}
if(a[i]<a[j]
{
temp[k++]=a[i++];
}
else
{
temp[k++]=a[j++];
}
}
for(i=left,k=0;i<=right;i++,k++)
{
a[i]=temp[k];
}
void mergesort(int a , int left , int right)
{
int mid = (left+right)/2;
merge(a,left,mid);
merge(a,mid+1,right)
mergesort(a,left,mid,right)
}
int main()
{
int a[100],n,i;
printf("enter no of elements "):
scanf("%d",&n);
printf("enter elements "):
for(i=0;i<n;i++)
scanf("%d",&n);
mergesort(a,0,n-1)
printf("sorted list ");
for ( i=0;i<n;i++)
printf("%d",a[i]);
return 0;
}
incle 
