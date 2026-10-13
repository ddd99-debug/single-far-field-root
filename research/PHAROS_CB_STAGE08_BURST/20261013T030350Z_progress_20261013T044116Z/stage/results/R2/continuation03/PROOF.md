# R2 continuation03 — exposed reconstruction of the whole simple-zero theorem

Candidate mathematical audit, not a native verdict. Same Stage08 and native sub25 home; no submission, descendant, computation or publication. B1 continuation02 is the exposed target, not an accepted premise. Its PROOF SHA256 is `b5a6e3036a30aaa7d0e399fcf64cf7b38c3ab77e359d739034b00dfd84f63f84`. All old bodies are preserved. This file is being developed; completed statements and proof follow below.

## 1. Exact starting equation and first independently reconstructed formulas

Let L>0, zeta=sqrt(3)/2, n in {3,6,9,...}, nu=n+3/2 and g_n=(n+1)(n+2)/(3 zeta). Let P,F,C,H be REAL C-infinity L-periodic functions, independent of n. The scalar family is

    L_n A=(P A')'+nu(2F A'+F'A)+(C+g_n H)A=0.          (R1)

For the singular global theorem we require P to have at least one zero and EVERY zero to be simple. The local theorem requires only a specified simple zero s_j. Nothing below applies a simple-zero classification at a multiple, flat or interval zero. The regular P-nowhere-zero case is separate.

In a signed arclength coordinate x=s-s_j choose delta>0 with P(s_j+x)=x p(x) and p smooth and nonzero on [-delta,delta]. Put

    b(x)=[P'+2nu F](s_j+x)/p(x),
    c(x)=[C+nu F'+g_n H](s_j+x)/p(x),
    rho=1-b(0)=-2nu F(s_j)/P'(s_j).

Division by p, not by P, gives the equation x A''+b A'+c A=0 INCLUDING x=0. With a_r=A^(r)(0)/r!, b_l=b^(l)(0)/l!, c_l=c^(l)(0)/l!, its exact Taylor row at x^(r-1), r>=1, is

    r(r-rho)a_r
      +sum_(l=1)^(r-1) b_l(r-l)a_(r-l)
      +sum_(l=0)^(r-1) c_l a_(r-1-l)=0.                (R2)

For rho=m a positive integer, set t_0=1 and determine t_r from (R2) for 1<=r<m using a_0=1. Then

    O_m=sum_(l=1)^(m-1)b_l(m-l)t_(m-l)
            +sum_(l=0)^(m-1)c_l t_(m-1-l),
    O_m a_0=0; a_m is FREE.                            (R3)

This obstruction uses the actual degree-dependent b,c, including nu F' and g_n H. For other rho, a_0 uniquely determines every Taylor coefficient. Smooth realization and no-flat uniqueness, rather than the formal recurrence alone, are required to identify these jets with two-sided germs.

For a prospective flat correction w of a jet realization with flat residual f, the exact system is

    v=(w,xw')^T,
    x v'=M(x)v+g(x),
    M=[[0,1],[-x c,1-b]], g=(0,-x f)^T.               (R4)

On 0<t<=x<delta a fundamental matrix U(x,t) satisfies ||U(x,t)||<=(x/t)^K for K>=sup||M|| in an induced matrix norm. Thus the candidate

    v(x)=integral_0^x U(x,t)g(t) dt/t                 (R5)

converges for flat g. On the negative side the correct reflected equation is t d[v(-t)]/dt=M(-t)v(-t)+g(-t), t>0. No sign or independent high-order parameter is discarded by this reflection.
