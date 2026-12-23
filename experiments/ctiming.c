/* C versions of RDP (exactly K vertices) and CQ (p = 1/2, beta = 0, open, no corner pinning) for
   experiments/exploratory_cost.py. Checked there against the reference Python code. */
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double d;int k,i,j;}H;
static double best(const double*x,const double*y,int i,int j,int*k){ /* max perp distance to line i-j */
  double vx=x[j]-x[i],vy=y[j]-y[i],n=sqrt(vx*vx+vy*vy),ax=x[i],ay=y[i],m=-1; 
  if(n<1e-15){int b=-1;for(int q=i+1;q<j;q++){double a=x[q]-ax,c=y[q]-ay,d=a*a+c*c;if(d>m){m=d;b=q;}}*k=b;return sqrt(m<0?0:m);}
  double buf[256]; int b=-1;
  for(int s=i+1;s<j;s+=256){int e=s+256<j?s+256:j; double bm=0;
    for(int q=s;q<e;q++)buf[q-s]=fabs(vx*(ay-y[q])-vy*(ax-x[q]));
    for(int q=0;q<e-s;q++)bm=buf[q]>bm?buf[q]:bm;
    if(bm>m){m=bm;for(int q=0;q<e-s;q++)if(buf[q]==bm){b=s+q;break;}}}
  *k=b;return m/n;}
static void up(H*h,int n){while(n>0){int p=(n-1)/2;if(h[p].d>=h[n].d)break;H t=h[p];h[p]=h[n];h[n]=t;n=p;}}
static void dn(H*h,int n){int i=0;for(;;){int c=2*i+1;if(c>=n)break;if(c+1<n&&h[c+1].d>h[c].d)c++;if(h[i].d>=h[c].d)break;H t=h[i];h[i]=h[c];h[c]=t;i=c;}}
int rdp(const double*x,const double*y,int N,int K,int*out){
  char*keep=calloc(N,1);H*h=malloc(sizeof(H)*(2*K+4));int n=0,c=2;keep[0]=keep[N-1]=1;int k;
  double d=best(x,y,0,N-1,&k);h[n++]=(H){d,k,0,N-1};
  while(c<K&&n){H t=h[0];h[0]=h[--n];dn(h,n);keep[t.k]=1;c++;
    if(t.k>t.i+1){d=best(x,y,t.i,t.k,&k);h[n]=(H){d,k,t.i,t.k};up(h,n++);}
    if(t.j>t.k+1){d=best(x,y,t.k,t.j,&k);h[n]=(H){d,k,t.k,t.j};up(h,n++);}}
  int m=0;for(int i=0;i<N;i++)if(keep[i])out[m++]=i;free(keep);free(h);return m;}
/* CQ p=1/2, beta=0, open, unpinned */
void cq(const double*x,const double*y,int N,int K,double*ox,double*oy){
  int E=N-1;double*l=malloc(8*E),*s=malloc(8*N),*F=malloc(8*(E+2)),*U=malloc(8*(E+2)),*m=malloc(8*E),*cr=malloc(8*E),*dt=malloc(8*E);
  for(int i=0;i<E;i++){double a=x[i+1]-x[i],b=y[i+1]-y[i];l[i]=sqrt(a*a+b*b);}
  for(int i=0;i<E-1;i++){double a=x[i+1]-x[i],b=y[i+1]-y[i],c=x[i+2]-x[i+1],d=y[i+2]-y[i+1];cr[i]=fabs(a*d-b*c);dt[i]=a*c+b*d;}
  for(int i=0;i<E-1;i++)m[i]=sqrt(atan2(cr[i],dt[i])*0.5*(l[i]+l[i+1]));
  s[0]=0;for(int i=0;i<E;i++)s[i+1]=s[i]+l[i];
  U[0]=0;F[0]=0;double c=0;for(int i=0;i<E;i++){U[i+1]=s[i]+0.5*l[i];F[i+1]=c;if(i<E-1)c+=m[i];}U[E+1]=s[E];F[E+1]=c;
  int a=1,b=1,e=0;ox[0]=x[0];oy[0]=y[0];
  for(int k=1;k<K-1;k++){double q=c*k/(K-1),tol=1e-12*c;
    while(a<E+1&&F[a]<q-tol)a++; if(b<a)b=a; while(b<E+1&&F[b]<=q+tol)b++;
    double h=F[a]-F[a-1],t=h>0?(q-F[a-1])/h:0;t=t<0?0:t>1?1:t;double u1=U[a-1]+t*(U[a]-U[a-1]);
    h=F[b]-F[b-1];t=h>0?(q-F[b-1])/h:0;t=t<0?0:t>1?1:t;double u=0.5*(u1+U[b-1]+t*(U[b]-U[b-1]));
    while(e<E-1&&s[e+1]<u)e++; double f=l[e]>0?(u-s[e])/l[e]:0; ox[k]=x[e]+f*(x[e+1]-x[e]);oy[k]=y[e]+f*(y[e+1]-y[e]);}
  ox[K-1]=x[N-1];oy[K-1]=y[N-1];free(l);free(s);free(F);free(U);free(m);free(cr);free(dt);}
#include <time.h>
static double now(){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec*1e6+t.tv_nsec*1e-3;}
static int cmp(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return (x>y)-(x<y);}
double timeit(int w,const double*x,const double*y,int N,int K,int R){ /* median us over R */
  int*o=malloc(4*(K+5));double*a=malloc(8*K),*b=malloc(8*K),*T=malloc(8*R);
  int in=N<20000?20000/N+1:1; 
  for(int r=0;r<R;r++){double t=now();for(int i=0;i<in;i++){if(w)rdp(x,y,N,K,o);else cq(x,y,N,K,a,b);}T[r]=(now()-t)/in;}
  qsort(T,R,8,cmp);double m=T[R/2];free(o);free(a);free(b);free(T);return m;}
