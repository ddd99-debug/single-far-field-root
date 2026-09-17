// Candidate finite Schur feedback in binary128. This is NOT a PDE acceptance program.
#include <quadmath.h>
#include <vector>
#include <fstream>
#include <iostream>
#include <string>
#include <stdexcept>
#include <algorithm>
using Q=__float128;
Q qr(const std::string&s){return strtoflt128(s.c_str(),nullptr);}std::string qs(Q x){char b[160];quadmath_snprintf(b,sizeof b,"%.38Qe",x);return b;}
struct Mat{int m,n;std::vector<Q>a;Mat(int r=0,int c=0):m(r),n(c),a((size_t)r*c){} Q&operator()(int i,int j){return a[(size_t)i*n+j];}Q operator()(int i,int j)const{return a[(size_t)i*n+j];}};
Mat read(const std::string&name){std::ifstream f(name);int m,n;if(!(f>>m>>n))throw std::runtime_error("read");Mat A(m,n);std::string s;for(auto &v:A.a){if(!(f>>s))throw std::runtime_error("short");v=qr(s);}return A;}
void save(const std::string&name,const Mat&A){std::ofstream f(name);if(!f)throw std::runtime_error("save");f<<A.m<<" "<<A.n<<"\n";for(int i=0;i<A.m;i++){for(int j=0;j<A.n;j++)f<<qs(A(i,j))<<" ";f<<"\n";}}
Mat sub(const Mat&A,const std::vector<int>&rows,const std::vector<int>&cols){Mat B(rows.size(),cols.size());for(int i=0;i<B.m;i++)for(int j=0;j<B.n;j++)B(i,j)=A(rows[i],cols[j]);return B;}
Mat transpose(const Mat&A){Mat B(A.n,A.m);for(int i=0;i<A.m;i++)for(int j=0;j<A.n;j++)B(j,i)=A(i,j);return B;}
Mat mul(const Mat&A,const Mat&B){if(A.n!=B.m)throw std::runtime_error("mul");Mat C(A.m,B.n);for(int i=0;i<A.m;i++)for(int k=0;k<A.n;k++){Q a=A(i,k);for(int j=0;j<B.n;j++)C(i,j)+=a*B(k,j);}return C;}
Mat solve(Mat A,Mat B){int n=A.n;if(A.m!=n||B.m!=n)throw std::runtime_error("solve"); // row equilibration is applied equally to A and B
for(int i=0;i<n;i++){Q w=0;for(int j=0;j<n;j++)w=std::max(w,fabsq(A(i,j)));if(w==0)throw std::runtime_error("zero row");for(int j=0;j<n;j++)A(i,j)/=w;for(int j=0;j<B.n;j++)B(i,j)/=w;}
for(int j=0;j<n;j++){int p=j;for(int i=j+1;i<n;i++)if(fabsq(A(i,j))>fabsq(A(p,j)))p=i;if(A(p,j)==0)throw std::runtime_error("zero pivot");if(p!=j){for(int k=0;k<n;k++)std::swap(A(p,k),A(j,k));for(int k=0;k<B.n;k++)std::swap(B(p,k),B(j,k));}for(int i=j+1;i<n;i++){Q t=A(i,j)/A(j,j);A(i,j)=0;for(int k=j+1;k<n;k++)A(i,k)-=t*A(j,k);for(int k=0;k<B.n;k++)B(i,k)-=t*B(j,k);}}
for(int i=n-1;i>=0;i--)for(int j=0;j<B.n;j++){Q x=B(i,j);for(int k=i+1;k<n;k++)x-=A(i,k)*B(k,j);B(i,j)=x/A(i,i);}return B;}
Q infnorm(const Mat&A){Q z=0;for(int i=0;i<A.m;i++){Q s=0;for(int j=0;j<A.n;j++)s+=fabsq(A(i,j));z=std::max(z,s);}return z;}
int main(int argc,char**argv){if(argc!=3)return 1;Mat A=read(argv[1]),I(A.n,A.n);for(int i=0;i<A.n;i++)I(i,i)=1;save(argv[2],solve(A,I));}
