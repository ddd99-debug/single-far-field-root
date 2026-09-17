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
int main(int argc,char**argv){if(argc!=6){std::cerr<<"matrix rhs N R outprefix\n";return 1;}Mat M=read(argv[1]),f=read(argv[2]);int T=(M.n-3)/2,N=atoi(argv[3]),R=atoi(argv[4]);std::string pre=argv[5];if(M.m!=M.n||f.m!=M.m||N<1||R<=N||R>T)throw std::runtime_error("dim");
std::vector<int> lr,lc,hr,hc,sr,sc;for(int n=0;n<N;n++){lr.push_back(n);lc.push_back(n);}for(int n=0;n<N+2;n++)lr.push_back(T+n);lr.push_back(2*T+2);for(int n=0;n<N;n++)lc.push_back(T+n);for(int j=0;j<3;j++)lc.push_back(2*T+j);
for(int n=N;n<R;n++){hr.push_back(n);hc.push_back(n);}for(int n=N+3;n<R+3;n++)hr.push_back(T+n-1);for(int n=N;n<R;n++)hc.push_back(T+n);
for(int n=R;n<T;n++){sr.push_back(n);sc.push_back(n);}for(int n=R+3;n<T+3;n++)sr.push_back(T+n-1);for(int n=R;n<T;n++)sc.push_back(T+n);
Mat A=sub(M,hr,hc),B=sub(M,lr,hc),C=sub(M,hr,lc),L=sub(M,lr,lc),fL=sub(f,lr,{0}),fH=sub(f,hr,{0});int d=lc.size(),h=hc.size();Mat Cf(h,d+1);for(int i=0;i<h;i++){for(int j=0;j<d;j++)Cf(i,j)=C(i,j);Cf(i,d)=fH(i,0);}std::cerr<<"solve high "<<h<<" with "<<d+1<<" right-hand sides\n";Mat Xf=solve(A,Cf);Mat X(h,d),xf(h,1);for(int i=0;i<h;i++){for(int j=0;j<d;j++)X(i,j)=Xf(i,j);xf(i,0)=Xf(i,d);}std::cerr<<"solve adjoint\n";Mat Y=solve(transpose(A),transpose(B));Mat feedback=mul(B,X),backrhs=mul(B,xf),S=L,rhs=fL;for(size_t i=0;i<S.a.size();i++)S.a[i]-=feedback.a[i];for(int i=0;i<d;i++)rhs(i,0)-=backrhs(i,0);
std::cerr<<"finite Schur inverse "<<d<<"\n";Mat I(d,d);for(int i=0;i<d;i++)I(i,i)=1;Mat inv=solve(S,I),step=mul(inv,rhs);Mat pc=mul(A,Xf);for(size_t i=0;i<pc.a.size();i++)pc.a[i]=Cf.a[i]-pc.a[i];Mat dc=mul(transpose(A),Y),BT=transpose(B);for(size_t i=0;i<dc.a.size();i++)dc.a[i]=BT.a[i]-dc.a[i];
Mat primal=sub(M,sr,lc),px=mul(sub(M,sr,hc),X),rf=sub(f,sr,{0}),pf=mul(sub(M,sr,hc),xf);for(size_t i=0;i<primal.a.size();i++)primal.a[i]-=px.a[i];for(size_t i=0;i<rf.a.size();i++)rf.a[i]-=pf.a[i];Mat dual=transpose(sub(M,lr,sc)),dy=mul(transpose(sub(M,hr,sc)),Y);for(size_t i=0;i<dual.a.size();i++)dual.a[i]-=dy.a[i];
save(pre+"_A.txt",A);save(pre+"_B.txt",B);save(pre+"_C.txt",C);save(pre+"_L.txt",L);save(pre+"_fL.txt",fL);save(pre+"_fH.txt",fH);save(pre+"_X.txt",X);save(pre+"_xf.txt",xf);save(pre+"_Y.txt",Y);save(pre+"_feedback.txt",feedback);save(pre+"_feedback_rhs.txt",backrhs);save(pre+"_S.txt",S);save(pre+"_rhs.txt",rhs);save(pre+"_inverse.txt",inv);save(pre+"_step.txt",step);save(pre+"_primal_retained_residual.txt",pc);save(pre+"_dual_retained_residual.txt",dc);save(pre+"_primal_shell.txt",primal);save(pre+"_dual_shell.txt",dual);save(pre+"_rhs_shell.txt",rf);
std::ofstream meta(pre+"_meta.txt");meta<<"FINITE_SCHUR_ARRAY_CANDIDATE_ONLY\nN "<<N<<" R "<<R<<" sampled_modes "<<T<<"\n";meta<<"inverse_inf "<<qs(infnorm(inv))<<"\nfeedback_inf "<<qs(infnorm(feedback))<<"\nretained_primal_residual "<<qs(infnorm(pc))<<"\nretained_dual_residual "<<qs(infnorm(dc))<<"\ndu "<<qs(step(d-3,0))<<"\ndx "<<qs(step(d-2,0)/qr("1e17"))<<"\ndy "<<qs(step(d-1,0)/qr("1e17"))<<"\n";std::cerr<<"done source du="<<qs(step(d-3,0))<<" dx="<<qs(step(d-2,0)/qr("1e17"))<<" dy="<<qs(step(d-1,0)/qr("1e17"))<<" inv="<<qs(infnorm(inv))<<"\n";
}
