// Inherited scalar/mode utilities only. No inherited research main is executed.
// NEW mixed-state finite Schur generator. BINARY128 APPROXIMATION, NOT PDE CERTIFICATE.
#include <quadmath.h>
#include <vector>
#include <string>
#include <fstream>
#include <iostream>
#include <algorithm>
#include <stdexcept>
#include <chrono>
#ifdef USE_BINARY64
using Q=double;
#else
using Q=__float128;
#endif
struct C{Q r=0,i=0;C(){} C(Q a):r(a){} C(Q a,Q b):r(a),i(b){} C operator-()const{return C(-r,-i);} C& operator+=(C b){r+=b.r;i+=b.i;return *this;} C& operator-=(C b){r-=b.r;i-=b.i;return *this;}};
C operator+(C a,C b){return C(a.r+b.r,a.i+b.i);} C operator-(C a,C b){return C(a.r-b.r,a.i-b.i);} C operator*(C a,C b){return C(a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r);} C operator/(C a,C b){Q d=b.r*b.r+b.i*b.i;return C((a.r*b.r+a.i*b.i)/d,(a.i*b.r-a.r*b.i)/d);} C conj(C a){return C(a.r,-a.i);} Q sq(C a){return a.r*a.r+a.i*a.i;} Q ab(C a){return sqrtq(sq(a));} C ex(C a){Q s=expq(a.r);return C(s*cosq(a.i),s*sinq(a.i));}
Q qr(const std::string&s){return strtoflt128(s.c_str(),nullptr);}std::string qs(Q x){char b[160];quadmath_snprintf(b,sizeof b,"%.38Qe",(__float128)x);return b;}
using Vec=std::vector<C>;struct Mat{int m,n;Vec x;Mat(int a=0,int b=0):m(a),n(b),x((size_t)a*b){} C&operator()(int i,int j){return x[(size_t)i*n+j];}C operator()(int i,int j)const{return x[(size_t)i*n+j];}};
Mat solve(Mat A,Mat B){int n=A.n;if(A.m!=n||B.m!=n)throw std::runtime_error("shape");for(int j=0;j<n;j++){int k=j;for(int i=j+1;i<n;i++)if(sq(A(i,j))>sq(A(k,j)))k=i;if(sq(A(k,j))==0)throw std::runtime_error("zero pivot");if(k!=j){for(int l=0;l<n;l++)std::swap(A(j,l),A(k,l));for(int l=0;l<B.n;l++)std::swap(B(j,l),B(k,l));}for(int i=j+1;i<n;i++){C f=A(i,j)/A(j,j);A(i,j)=C();for(int l=j+1;l<n;l++)A(i,l)-=f*A(j,l);for(int l=0;l<B.n;l++)B(i,l)-=f*B(j,l);}}for(int i=n-1;i>=0;i--)for(int l=0;l<B.n;l++){C s=B(i,l);for(int k=i+1;k<n;k++)s-=A(i,k)*B(k,l);B(i,l)=s/A(i,i);}return B;}
Mat mul(const Mat&A,const Mat&B){if(A.n!=B.m)throw std::runtime_error("mul shape");Mat R(A.m,B.n);for(int i=0;i<A.m;i++)for(int k=0;k<A.n;k++){C a=A(i,k);for(int j=0;j<B.n;j++)R(i,j)+=a*B(k,j);}return R;}
Mat transpose(Mat A){Mat B(A.n,A.m);for(int i=0;i<A.m;i++)for(int j=0;j<A.n;j++)B(j,i)=A(i,j);return B;}
void fft(Vec&x){int n=x.size();for(int i=1,j=0;i<n;i++){int b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j)std::swap(x[i],x[j]);}Q pi=acosq(-1);for(int len=2;len<=n;len*=2){C wlen=ex(C(0,-2*pi/len));for(int i=0;i<n;i+=len){C w(1);for(int j=0;j<len/2;j++){C u=x[i+j],v=w*x[i+j+len/2];x[i+j]=u+v;x[i+j+len/2]=u-v;w=w*wlen;}}}}
Mat fourier(const Mat&A,int rows){Mat B(rows,A.n);Vec col(A.m);for(int j=0;j<A.n;j++){for(int i=0;i<A.m;i++)col[i]=A(i,j);fft(col);for(int i=0;i<rows;i++)B(i,j)=col[i]/Q(A.m);}return B;}
Q a,b,al,be,u,v=qr(".1"),uc=qr("1.545345"),aa=qr("1.0003"),K;C z,c;std::vector<Q> kap;Q pi;
C legval(C mu){C p0(1),p1=mu,y=kap[0]+kap[1]*mu;for(int n=1;n<(int)kap.size()-1;n++){C p2=((2*n+1)*mu*p1-n*p0)/(n+1);y+=kap[n+1]*p2;p0=p1;p1=p2;}return y;}
C legprime(C mu){C p0(1),p1=mu,d0(0),d1(1),y=kap[1];for(int n=1;n<(int)kap.size()-1;n++){C p2=((2*n+1)*mu*p1-n*p0)/(n+1);C d2=((2*n+1)*(p1+mu*d1)-n*d0)/(n+1);y+=kap[n+1]*d2;p0=p1;p1=p2;d0=d1;d1=d2;}return y;}
struct Ph{C x,d,d2;};
Ph phi(int l,Q r0,C d){Q cf[26]={};cf[1]=r0==a?-1/(a*a):(l==0?al:be);for(int n=0;n<24;n++)cf[n+2]=-(2*r0*(n+1)*(n+1)*cf[n+1]+(n*(n+1)+r0*r0-l*(l+1))*cf[n]+(n>=1?2*r0*cf[n-1]:0)+(n>=2?cf[n-2]:0))/(r0*r0*(n+2)*(n+1));C x=cf[25],dd=25*cf[25],dd2=25*24*cf[25];for(int n=24;n>=0;n--)x=x*d+cf[n];for(int n=24;n>=1;n--)dd=dd*d+n*cf[n];for(int n=24;n>=2;n--)dd2=dd2*d+n*(n-1)*cf[n];return{x,dd,dd2};}
struct Modes{Mat x,dr,dm;};
Modes modes(const Vec&R,const Vec&W,int M){int sz=W.size();Modes O{Mat(sz,M),Mat(sz,M),Mat(sz,M)};Vec sa(M);sa[0]=ex(C(0,a));sa[1]=sa[0]*C(1,-a);for(int n=1;n<M-1;n++)sa[n+1]=sa[n]-a*a/((2*n-1)*(2*n+1))*sa[n-1];std::vector<Q>root(M);for(int n=0;n<M;n++)root[n]=sqrtq(n+Q(.5));for(int i=0;i<sz;i++){Vec sr(M),lp(M),ld(M);C r=R[i],w=W[i],invw=C(1)/w,w2=invw*invw,muw=(C(1)+w2)/2;sr[0]=ex(C(0,1)*r);sr[1]=sr[0]*(C(1)-C(0,1)*r);lp[0]=1;lp[1]=muw;ld[1]=invw;for(int n=1;n<M-1;n++){sr[n+1]=sr[n]-r*r/Q((2*n-1)*(2*n+1))*sr[n-1];lp[n+1]=Q(2*n+1)/(n+1)*muw*lp[n]-Q(n)/(n+1)*w2*lp[n-1];ld[n+1]=Q(2*n+1)/(n+1)*(invw*lp[n]+muw*ld[n])-Q(n)/(n+1)*w2*ld[n-1];}C pow(1),step=a*w/(aa*r);for(int n=0;n<M;n++){C fac=(a/r)*pow*root[n]/sa[n];O.x(i,n)=fac*sr[n]*lp[n];C srder=n? r/Q(2*n-1)*sr[n-1]:C(0,1)*sr[0];O.dr(i,n)=fac*(srder-Q(n+1)/r*sr[n])*lp[n];O.dm(i,n)=fac*sr[n]*ld[n];pow=pow*step;}}return O;}
Mat cr(const Mat&A){Mat B(A.m,A.n);for(int i=0;i<A.m;i++)for(int j=0;j<A.n;j++)B(i,j)=(A(i,j)+conj(A((A.m-i)%A.m,j)))/2;return B;}
Mat ci(const Mat&A){Mat B(A.m,A.n);for(int i=0;i<A.m;i++)for(int j=0;j<A.n;j++)B(i,j)=(A(i,j)-conj(A((A.m-i)%A.m,j)))/C(0,2);return B;}
Mat pu(const Mat&A){Mat R=cr(A),I=ci(A);for(size_t i=0;i<R.x.size();i++)R.x[i]=(R.x[i]-u/v*I.x[i])/al;return R;}
void save(const std::string&file,const Mat&A){std::ofstream f(file);if(!f)throw std::runtime_error("cannot open output "+file);f<<A.m<<" "<<A.n<<"\n";for(int i=0;i<A.m;i++){for(int j=0;j<A.n;j++)f<<qs(A(i,j).r)<<" "<<qs(A(i,j).i)<<" ";f<<"\n";}}

Mat loadmat(const std::string& name){std::ifstream f(name); int m,n; if(!(f>>m>>n))throw std::runtime_error("read matrix"); Mat a(m,n);std::string x,y;for(auto &z:a.x){if(!(f>>x>>y))throw std::runtime_error("short matrix");z=C(qr(x),qr(y));}return a;}
C p3(C x){return (5*x*x*x-3*x)/2;}
C p3d(C x){return (15*x*x-3)/2;}
void real_save(const std::string& path,const Mat& a){std::ofstream f(path);if(!f)throw std::runtime_error("save");f<<a.m<<" "<<a.n<<"\n";for(int i=0;i<a.m;i++){for(int j=0;j<a.n;j++)f<<qs(a(i,j).r)<<" ";f<<"\n";}}
std::pair<Vec,Vec> gauss(int n){Vec nodes(n),weights(n);for(int j=0;j<(n+1)/2;j++){Q x=cosq(pi*(Q(j)+qr(".75"))/(Q(n)+qr(".5"))),pp=0;for(int it=0;it<30;it++){Q p0=1,p1=x;for(int k=1;k<n;k++){Q p2=((2*k+1)*x*p1-k*p0)/(k+1);p0=p1;p1=p2;}pp=n*(x*p1-p0)/(x*x-1);Q dx=p1/pp;x-=dx;if(fabsq(dx)<qr("1e-33"))break;}Q wt=2/((1-x*x)*pp*pp);nodes[j]=x;nodes[n-1-j]=-x;weights[j]=wt;weights[n-1-j]=wt;}return {nodes,weights};}
int main(int argc,char**argv){
 if(argc!=6){std::cerr<<"input source_array M grid output_prefix\n";return 1;}
 const int M=atoi(argv[3]),Qn=atoi(argv[4]),D=2*M+3; if(M<128||Qn<2*M||(Qn&(Qn-1)))throw std::runtime_error("sizes");std::string pref=argv[5];
 std::ifstream inp(argv[1]);std::string ss;std::vector<Q> in;while(inp>>ss)in.push_back(qr(ss));if(in.size()!=519)throw std::runtime_error("input size");a=in[0];b=in[1];al=in[2];be=in[3];u=in[4];z=C(in[5],in[6]);c=C(u,v);kap.assign(in.begin()+7,in.end());K=aa/a;pi=acosq(-1);
 Mat sc=loadmat(argv[2]);const int F=sc.m; if(sc.n!=3||M<F)throw std::runtime_error("field size");Mat tot(M,1);for(int n=0;n<F;n++)tot(n,0)=sc(n,0)+c*sc(n,1)+z*sc(n,2);
 Mat saved_i=loadmat(std::string(argv[1]).substr(0,std::string(argv[1]).find_last_of('/'))+"/head128_inner_contour_diagnostics.txt");
 Mat saved_o=loadmat(std::string(argv[1]).substr(0,std::string(argv[1]).find_last_of('/'))+"/head128_outer_contour_diagnostics.txt");
 if(Qn!=1024||saved_i.m!=Qn||saved_o.m!=Qn)throw std::runtime_error("saved contour size");
 Vec zet(Qn),wi(Qn),mui(Qn),ri(Qn);for(int i=0;i<Qn;i++){zet[i]=ex(C(0,2*pi*i/Qn));ri[i]=saved_i(i,0);wi[i]=saved_i(i,1);mui[i]=saved_i(i,2);}
 std::cerr<<"mixed inner traces\n";auto Ti=modes(ri,wi,M);Mat bir=mul(Ti.dr,tot),ur=mul(Ti.x,tot),Vi(Qn,D);
 for(int i=0;i<Qn;i++){C pe=ex(C(0,1)*ri[i]*mui[i]);Ph f0=phi(0,a,ri[i]-a),f3=phi(3,a,ri[i]-a);bir(i,0)+=f0.d+c*f3.d*p3(mui[i])+z*C(0,1)*mui[i]*pe;ur(i,0)+=f0.x+c*f3.x*p3(mui[i])+z*pe;for(int n=0;n<M;n++){Vi(i,n)=c*Ti.x(i,n);Vi(i,M+n)=Ti.x(i,n);}Vi(i,2*M)=f3.x*p3(mui[i]);Vi(i,2*M+1)=pe/qr("1e17");Vi(i,2*M+2)=C(0,1)*pe/qr("1e17");}
 Mat br=cr(bir),bi=ci(bir),vr=cr(Vi),vi=ci(Vi),Ivals(Qn,D);for(int i=0;i<Qn;i++)for(int j=0;j<D;j++)Ivals(i,j)=(br(i,0)*vi(i,j)-bi(i,0)*vr(i,j))/v;
 Mat If=fourier(Ivals,M),imat=fourier(ur,M);Q rawinner=0;for(auto zz:ur.x)rawinner=std::max(rawinner,ab(zz));std::cerr<<"finite whole-grid inner residual "<<qs(rawinner)<<"\n";
 Vec delta(Qn),ro(Qn),wo(Qn),mu(Qn);std::vector<Ph> f0(Qn),f3(Qn);Q rootlast=0;
 for(int i=0;i<Qn;i++){ro[i]=saved_o(i,0);wo[i]=saved_o(i,1);mu[i]=(wo[i]+C(1)/wo[i])/2;delta[i]=ro[i]-b;f0[i]=phi(0,b,delta[i]);f3[i]=phi(3,b,delta[i]);}
 std::cerr<<"reuse saved outer nodes; no root solve\n";auto To=modes(ro,wo,M);auto rem=mul(To.x,tot),remr=mul(To.dr,tot),remm=mul(To.dm,tot);
 for(int i=0;i<Qn;i++){C pe=z*ex(C(0,1)*ro[i]*mu[i]);rem(i,0)+=pe;remr(i,0)+=C(0,1)*mu[i]*pe;remm(i,0)+=C(0,1)*ro[i]*pe;}
 auto rr=pu(remr),rm=pu(remm),rp=pu(rem),im=ci(rem),irm=ci(remm),ir=ci(remr);Vec den(Qn),mval(Qn),mr(Qn),hc(Qn),transport(Qn),eval(Qn);Mat gv(Qn,1),Vo(Qn,D),odata(Qn,8);
 for(int i=0;i<Qn;i++){C p=p3(mu[i]),pd=p3d(mu[i]);den[i]=f0[i].d/al+rr(i,0);mval[i]=p*(f3[i].x-be/al*f0[i].x)+im(i,0)/v-be*p*rp(i,0);mr[i]=p*(f3[i].d-be/al*f0[i].d)+ir(i,0)/v-be*p*rr(i,0);hc[i]=al*v+be*v*(uc-u)*p;C hm=-rm(i,0)/den[i];C mmu=pd*(f3[i].x-be/al*f0[i].x)+irm(i,0)/v-be*pd*rp(i,0)-be*p*rm(i,0)+mr[i]*hm;C gp=be*v*(uc-u)*pd*mval[i]+hc[i]*mmu;C sm=(wo[i]-C(1)/wo[i])/2;transport[i]=gp*sm/(ro[i]-sm*hm);eval[i]=hc[i]*mr[i]+transport[i];gv(i,0)=hc[i]*mval[i];for(int n=0;n<M;n++){Vo(i,n)=c*To.x(i,n);Vo(i,M+n)=To.x(i,n);}C pe=ex(C(0,1)*ro[i]*mu[i]);Vo(i,2*M)=f3[i].x*p;Vo(i,2*M+1)=pe/qr("1e17");Vo(i,2*M+2)=C(0,1)*pe/qr("1e17");odata(i,0)=ro[i];odata(i,1)=wo[i];odata(i,2)=mval[i];odata(i,3)=den[i];odata(i,4)=hc[i];odata(i,5)=mr[i];odata(i,6)=transport[i];odata(i,7)=gv(i,0);}
 std::cerr<<"mixed outer columns and Fourier\n";auto pv=pu(Vo),iv=ci(Vo);Mat Gvals(Qn,D);for(int i=0;i<Qn;i++)for(int j=0;j<D;j++){C p=p3(mu[i]),hp=-pv(i,j)/den[i];if(j==2*M)hp+=mval[i]/(al*den[i]);Gvals(i,j)=hc[i]*(iv(i,j)/v-be*p*pv(i,j))+eval[i]*hp;if(j==2*M)Gvals(i,j)+=be*p*mval[i]*(hc[i]/al-v);}
 Mat Gf=fourier(Gvals,M+3),gf=fourier(gv,M+3),Full(D,D),rhs(D,1);Q leakage=0;for(int i=0;i<M;i++)for(int j=0;j<D;j++){Full(i,j)=If(i,j).r;leakage=std::max(leakage,fabsq(If(i,j).i));}for(int i=0;i<M+2;i++){rhs(M+i,0)=-gf(i+1,0).r;for(int j=0;j<D;j++){Full(M+i,j)=Gf(i+1,j).r;leakage=std::max(leakage,fabsq(Gf(i+1,j).i));}}
 real_save(pref+"_matrix_before_amplitude.txt",Full);real_save(pref+"_rhs.txt",rhs);save(pref+"_inner_residual_modes.txt",imat);save(pref+"_outer_data.txt",odata);
 std::cerr<<"entire retained amplitude row, 512 Gauss nodes\n";auto nodesweights=gauss(512);Vec ng=nodesweights.first,weights=nodesweights.second,rg(512),wg(512);for(int i=0;i<512;i++){rg[i]=a+legval(ng[i]);wg[i]=C(ng[i].r,sqrtq(1-ng[i].r*ng[i].r));}auto Tg=modes(rg,wg,M);auto dg=mul(Tg.dr,tot);Mat qdata(512,3);
 for(int i=0;i<512;i++){C pe=ex(C(0,1)*rg[i]*ng[i]);Ph g0=phi(0,a,rg[i]-a),g3=phi(3,a,rg[i]-a);C bj=dg(i,0)+g0.d+c*g3.d*p3(ng[i])+z*C(0,1)*ng[i]*pe;Q dr=(bj.r-u/v*bj.i)/al;Q pp0=1,pp1=ng[i].r;for(int n=1;n<36;n++){Q pp2=((2*n+1)*ng[i].r*pp1-n*pp0)/(n+1);pp0=pp1;pp1=pp2;}Q factor=Q(73)/2*weights[i].r*pp1;for(int j=0;j<D;j++){C vv;if(j<M)vv=c*Tg.x(i,j);else if(j<2*M)vv=Tg.x(i,j-M);else if(j==2*M)vv=g3.x*p3(ng[i]);else if(j==2*M+1)vv=pe/qr("1e17");else vv=C(0,1)*pe/qr("1e17");Q hp=-(vv.r-u/v*vv.i)/(al*dr);Full(D-1,j)+=factor*hp;}qdata(i,0)=ng[i];qdata(i,1)=weights[i];qdata(i,2)=dr;}
 real_save(pref+"_matrix.txt",Full);real_save(pref+"_rhs.txt",rhs);save(pref+"_inner_residual_modes.txt",imat);save(pref+"_outer_data.txt",odata);save(pref+"_amplitude_quadrature.txt",qdata);
 std::ofstream meta(pref+"_meta.txt");meta<<"FINITE_BINARY128_MIXED_PROJECTION_NOT_A_PHYSICAL_CERTIFICATE\n"<<"outgoing_modes "<<M<<" grid "<<Qn<<" stored_base_field_modes "<<F<<"\nsource_particular phi3P3 (low outgoing source shear, source coordinates unchanged)\namplitude -Pu(Vminus)/Pu(bminus), equivalent when all inner reality rows vanish\ninner_sample_residual "<<qs(rawinner)<<"\nouter_root_nodes_reused_NOT_RECOMPUTED"<<"\nreal_structure_leakage "<<qs(leakage)<<"\n";std::cerr<<"saved full mixed array "<<D<<" by "<<D<<", leakage "<<qs(leakage)<<"\n";
}
