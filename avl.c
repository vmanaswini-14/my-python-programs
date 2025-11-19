#include <stdio.h>
#include <stdlib.h>
struct Node
{
int key,height;
struct Node *left,*right;
};
int max(int a, int b)
{
 return a>b?a:b;
}
int height(struct Node*n)
{
return n?n->height:0;
}
struct Node* newnode(int k)
{
struct Node*n=malloc(sizeof(struct Node));
n->key=k;
n->left=n->right=NULL;
n->height = 1;
return n;
}
struct Node*rightrotate(struct Node*y)
{
struct Node*x=y->left;
y->left = x->right;
x->right = y;
y->height = max(height(y->left),height(y->right))+1;
x->right = max(height(x->left),height(x->right))+1;
return x;
}
struct Node*leftrotate(struct Node*x)
{
struct Node*y=x->right;
x->right=y->left;
y->left = x;
y->height = max(height(y->left),height(y->right))+1;
x->right = max(height(x->left),height(x->right))+1;
return y;
}
int balance(struct Node *n)
{
return n ? height(n->left) - height(n->right) : 0;
}
struct Node*insert(struct Node*n,int k )
{
if (!n) return newnode(k);

if(k<n->key)
n->left=insert(n->left,k)
else if (k>n->key)
n->right=insert(n->right,k)
else
return n;

int b=balance(n);

if(b>1 && k<n->key->left)
return rightrotate(n);
if(b<-1 && k>n->key->right)
return leftrotate(n)
if(b>1 && k>n->key->left)
{
n->left=leftrotate(n->left)
return rightrotate(n);
}
if(b<-1 && k<n->key->right)
{
n->right = rightrotate(n->right)
retrn leftrotate(n);
}
return n;
}
