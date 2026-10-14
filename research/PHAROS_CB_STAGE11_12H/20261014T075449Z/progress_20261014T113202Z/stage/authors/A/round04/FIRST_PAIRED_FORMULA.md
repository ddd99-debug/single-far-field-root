# A04 first complete paired formula

2026-10-14. AUTHOR_UNVERIFIED; zero native submission authority.
This is an internal step of the whole A04 argument, not a fact to cite.

Fix one original obstacle with material-outward normal nu, complete
own exterior G, physical field U=p+s, p=exp(ik d.x), and q=partial_nu U.
All maps below are the full outgoing maps of G. The boundary inner
product is conjugate-linear in its first slot. Put

    Lambda=H+iJ, H=(Lambda+Lambda*)/2, J=(Lambda-Lambda*)/(2i),
    D rho=grad_Gamma rho-Hcurv nu rho, Hcurv=div_Gamma nu,
    C_R rho=D rho-H(nu rho), K rho=k d rho+J(nu rho), C=C_R-iK.

Outgoing bilinear Green gives Lambda^t=Lambda. Therefore H,J preserve
real functions and are real symmetric operators H^(1/2)->H^(-1/2).
Complete sesquilinear Green (fact edce6d1507222d53, part 1) gives

    <f,Jg>=k/(16pi^2) <F_(P f),F_(P g)>_(S^2).

No angular mode is truncated. On smooth inputs all formulas are ordinary
smooth boundary identities; vector maps act on Cartesian components.
The actual outgoing vector (grad-ikd)U has trace nu q and normal trace
Dq-ikd q. Consequently Cq=0. After the same constant phase rotation
as the actual two-phase entrance, write exp(-i phi)q=a+i b. Then

    C_R a=-K b,                 C_R b=K a.                 (1)

For every real smooth multiplier h, the complete weighted equations are

    C_R(ha)+K(hb)=a grad_Gamma h-[H,h](nu a)+[J,h](nu b),
    C_R(hb)-K(ha)=b grad_Gamma h-[H,h](nu b)-[J,h](nu a). (2)

In particular Cb=K a-iK b, not zero. This is the conjugate-incident
normal correction retained in A03, expressed in real operators.

Here is the full Green matrix, including Cartesian off-diagonal entries.
Let r_R=a,r_I=b and s_R=b,s_I=-a. For real weights h,g, phases
alpha,beta in {R,I}, and constant orthonormal vectors e_l,e_m, set
f_(alpha,l)=(e_l.nu)r_alpha and

    R^(hg)_(alpha l,beta m)=int h f_(alpha,l) H(g f_(beta,m)),
    Q^(hg)_(alpha l,beta m)=int h f_(alpha,l) J(g f_(beta,m)).

The complete block R+iQ is the full outgoing DtN matrix. R and Q on
all weighted columns are real symmetric, and Q is positive semidefinite.
Writing D_m=e_m.D, its paired formula is

 R^(hg)_(alpha l,beta m)
 =int hg f_(alpha,l)[D_m r_beta+k(d.e_m)s_beta]
  +int h f_(alpha,l) J(g(e_m.nu)s_beta)
  +int h f_(alpha,l){[H,g]((e_m.nu)r_beta)
                              -[J,g]((e_m.nu)s_beta)}.     (3)

Thus the full tangential, curvature, incidence, H-commutator and
J-commutator terms remain. For the trace in l=m and beta=I,
the local first line is symmetric under h<->g. The J term in line 2
is minus the same-phase Q_RR block, also symmetric under that swap.
The skew of the J-commutator in line 3 is zero. Hence

 sum_l [R^(hg)_(Rl,Il)-R^(gh)_(Rl,Il)]
 =sum_l int {h nu_l a[H,g](nu_l b)
                           -g nu_l a[H,h](nu_l b)}.        (4)

Expanding the remaining commutators gives the left side itself.
Using the other equation in (1) gives the same row by transpose
symmetry. This paired test has not gained a radiation absorption term.

For the complete cross-wall consumer, let S_R and S_I be convolution
with cos(k|x|)/(4pi|x|) and sin(k|x|)/(4pi|x|), respectively. If rho is
any real smooth density on this actual wall and Z_rho=-P(nu rho), zero
extended through its own material, distributional Green gives

    (grad-ikd)S(rho delta)=Z_rho^0+S(C rho delta).

Separating the entire real and imaginary parts, with every source kept,

 grad S_R(rho delta)=Re Z_rho^0+S_R(C_R rho delta)
                                      +S_I(J(nu rho)delta), (5)
 grad S_I(rho delta)=Im Z_rho^0+S_I(C_R rho delta)
                                      -S_R(J(nu rho)delta). (6)

The k d S_I and k d S_R terms cancel exactly between the two sides;
no conjugate phase was declared outgoing. Taking rho=h b gives the
complete phase source of A03. The full H commutator in (2) survives
in (5). In the two-wall formula use signs (1,-lambda), lambda=-sigma_n
sigma_m. At lambda=-1 these are SUM columns in every term of (5)-(6),
independently of the own-wall trace signs (1,lambda).

The whole manuscript will quantify the S_I J contribution and test a
different real-resolvent spectral comparison of the SAME fixed source
densities. No bound on the complete A03(5.1), p_nm, or R_nm is claimed
by this first formula.
