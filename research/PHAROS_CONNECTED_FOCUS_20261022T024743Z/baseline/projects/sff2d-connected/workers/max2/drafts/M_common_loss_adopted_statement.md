Let D be the bounded interior of a C-infinity embedded Jordan curve Gamma
in C. Set G=C\closure(D) and Gstar={conjugate(z):z in G}. Fix k>0 and
alpha in R, and put d=(cos alpha,sin alpha). Let
U(x)=exp(ik d.x)+s(x) be the actual sound-soft total field: it solves
(Delta+k^2)U=0 in G, vanishes on the complete Gamma, and s satisfies the
outgoing two-dimensional Sommerfeld condition. Let q=partial_nu U on
Gamma, with nu pointing from D into G. This actual smooth density is
fixed throughout; every source integral is over the COMPLETE Gamma with
positive arclength ds.

Choose a0 in D and rho>0 with the closed rho-disk about a0 contained in D.
Set lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha), and
p(z,w)=exp(lambda z+eta w) on G x Gstar. For a in Gamma let l_a(z) be
the holomorphic logarithm of (z-a)/(z-a0) on G normalized to zero at
infinity, and put lstar_a(w)=conjugate(l_a(conjugate(w))). Define
h_j=sum_(ell=1)^j 1/ell for j>=1, let gamma_E be Euler's constant, and set

    J(t)=sum_(j>=0)(-k^2t/4)^j/(j!)^2,
    Ek(t)=[i/4-(log(k/2)+gamma_E)/(2pi)]J(t)
          -(1/(2pi))sum_(j>=1)(-1)^(j+1)h_j(k^2t/4)^j/(j!)^2,
    Ekc(t)=Ek(t)-(i/2)J(t),       t_a=(z-a)(w-conjugate(a)),
    H=-integral_Gamma J(t_a)q ds,
    Hsharp=-integral_Gamma J(t_a)conjugate(q) ds,
    V=p-integral_Gamma Ek(t_a)q ds
        +(1/(4pi))integral_Gamma J(t_a)(l_a+lstar_a)q ds,
    Vsharp=p^(-1)-integral_Gamma Ekc(t_a)conjugate(q) ds
        +(1/(4pi))integral_Gamma J(t_a)(l_a+lstar_a)conjugate(q) ds.

Let S be the connected Riemann surface given as the normalization of the
irreducible determinant component selected by the hypothetical second
complete zero-wall germ, and mathfrak n=(z,w):S->G x Gstar its nonconstant
holomorphic coordinate map. Assume the
source-normalization interface in the following explicit form:

1. (VHsharp-Vsharp H) composed with mathfrak n vanishes identically,
   and H composed with mathfrak n does not vanish identically.
2. There are s0 in S, a connected open neighborhood O of s0, and a
   holomorphic ell on O such that

       w(s0)=conjugate(z(s0)),
       exp ell=(z-a0)(w-conjugate(a0)),
       ell(s0)=log|z(s0)-a0|^2,
       V composed with mathfrak n=(H composed with mathfrak n)ell/(4pi),
       Vsharp composed with mathfrak n=(Hsharp composed with mathfrak n)ell/(4pi)

   on O. This is the supplied physical common-zero germ on its original
   sheet; no other component or freely chosen map replaces it.
3. pi:Delta->S, pi(0)=s0, is the original based universal cover, where
   Delta is the unit disk.

Let R be the removable holomorphic extension of
4pi(V composed with mathfrak n)/(H composed with mathfrak n). Put Z=z composed with pi,
W=w composed with pi, and Rcal=R composed with pi. Choose beta in R
with exp(i beta)=(Z(0)-a0)/|Z(0)-a0|. Define holomorphic logarithms by

    exp Lz=(Z-a0)/rho,           exp Lw=(W-conjugate(a0))/rho,
    Lz(0)=log(|Z(0)-a0|/rho)+i beta,
    Lw(0)=log(|Z(0)-a0|/rho)-i beta.

Fact e4c1af8963ee1d40 supplies the existence of R, Re Lz,Re Lw>0,
and Lz+Lw=Rcal-2log rho. Let sigma_z,sigma_w be their positive finite
Herglotz measures on T=boundary(Delta):

    L_j(zeta)=i Im L_j(0)
       +integral_T (xi+zeta)/(xi-zeta) d sigma_j(xi), j in {z,w}.

For m=dtheta/(2pi), let sigma_j^s denote the singular part relative to m.
Then on this SAME original circle,

                       sigma_z^s=sigma_w^s=0.

This includes atoms and continuous singular parts. No original endpoint
moment, zero Mixed mass, source-interface existence theorem, or original
obstacle uniqueness conclusion is asserted.
