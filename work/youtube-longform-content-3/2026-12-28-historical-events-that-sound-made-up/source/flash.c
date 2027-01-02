// same rules as flash.py (WCAG 2.3.1), much faster. usage: ffmpeg ... rgb24 | flash w h  -> one line "general red" per frame
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned char u8;typedef unsigned int u32;
static int w,h,ww,wh;static double lut[256];
typedef struct{double*e;signed char*d;u32*H;}C;
static u32*S;static u8*K;
static int level(C*c){int n=w*h,mx=0;for(int i=0;i<n;i++){int k=__builtin_popcount(c->H[i])/2;K[i]=k;if(k>mx)mx=k;}
 int k=0;while(mx>k){int W=w+1;for(int y=0;y<h;y++){u32 a=0;for(int x=0;x<w;x++){a+=K[y*w+x]>=k+1;S[(y+1)*W+x+1]=S[y*W+x+1]+a;}}
  u32 b=0;for(int y=wh;y<=h;y++)for(int x=ww;x<=w;x++){u32 v=S[y*W+x]-S[(y-wh)*W+x]-S[y*W+x-ww]+S[(y-wh)*W+x-ww];if(v>b)b=v;}
  if((double)b/((double)ww*wh)>=.25)k++;else break;}return k;}
static void step(C*c,double*X,int red,u8*sr,u8*ps){int n=w*h;for(int i=0;i<n;i++){double x=X[i],e=c->e[i],q=x-e;int g=(q>0)-(q<0);
  int ok=red?(fabs(q)>20&&(sr[i]|ps[i])):(fabs(q)>=.1&&(x<e?x:e)<.8);int o=ok&&g!=c->d[i],m=g==c->d[i]&&q!=0;
  if(o)c->d[i]=g;if(o||m)c->e[i]=x;c->H[i]=((c->H[i]<<1)|o)&0xFFFFFF;}}
int main(int a,char**v){w=atoi(v[1]);h=atoi(v[2]);ww=(int)rint(w/3.);wh=(int)rint(h*4/9.);int n=w*h;for(int i=0;i<256;i++){double c=i/255.;lut[i]=c<=.04045?c/12.92:pow((c+.055)/1.055,2.4);}
 u8*b=malloc(3*n),*sr=malloc(n),*ps=malloc(n);K=malloc(n);S=calloc((size_t)(w+1)*(h+1),4);double*L=malloc(8L*n),*R=malloc(8L*n);C A,B;C*t[2]={&A,&B};for(int j=0;j<2;j++){t[j]->e=malloc(8L*n);t[j]->d=calloc(n,1);t[j]->H=calloc(n,4);}
 int f=0;while(fread(b,3,n,stdin)==(size_t)n){for(int i=0;i<n;i++){double r=lut[b[3*i]],g=lut[b[3*i+1]],l=lut[b[3*i+2]],s=r+g+l;L[i]=r*.2126+g*.7152+l*.0722;sr[i]=r/(s>1e-6?s:1e-6)>=.8&&r>.02;double z=(r-g-l)*320;R[i]=z>0?z:0;}
  if(!f){memcpy(A.e,L,8L*n);memcpy(B.e,R,8L*n);memcpy(ps,sr,n);}
  step(&A,L,0,sr,ps);step(&B,R,1,sr,ps);memcpy(ps,sr,n);int x=level(&A),y=level(&B);printf("%d %d\n",x,y);f++;}
 return 0;}
