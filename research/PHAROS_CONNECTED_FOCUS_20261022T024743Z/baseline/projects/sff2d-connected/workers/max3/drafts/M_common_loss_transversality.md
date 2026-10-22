# Common singular loss and the two individual source rows

Author candidate, 2026-10-21. **UNVERIFIED.** Current TASK authorizes no
fact submission. Proposed native predecessors: **e4c1af8963ee1d40**
and **f783607d295976c1**.
None of the new conclusions may be used as a fact before acceptance.

## Statement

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

Let S be the given connected normalization of the irreducible determinant
component selected by the hypothetical second complete zero-wall germ,
and mathfrak n=(z,w):S->G x Gstar its nonconstant coordinate map. Assume the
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

## Proof

### 1. Exact inputs and external results

Fact **e4c1af8963ee1d40**, with Ek,Ekc naming its entire kernels E,Ec,
gives the specified holomorphic R and logarithms and

                     sigma_z^s=sigma_w^s=:sigma.                 (1)

Fact **f783607d295976c1**, accepted while this draft was being developed,
supplies its part (3)'s exact identification of the complete source factors
on every integer sheet. Only that identity is used; neither its product
roots nor any endpoint conclusion is used. The larger-sector estimates,
parameter derivatives and two-row transversality below are proved here.

We use two boundary-measure results in these precise positive scopes.

(P) A. G. Poltoratskii, *The Boundary Behavior of Pseudocontinuable
Functions*, author English manuscript dated 24 April 1992, Lemmas 1.2
and 1.3; Algebra i Analiz 5:2 (1993), 189-210; English translation,
St. Petersburg Math. J. 5:2 (1994), 389-406. Paper id
poltoratski-1993-boundary-author; no arXiv id. Source:
https://people.math.wisc.edu/~poltoratski/CLARK.dvi .
For finite positive mutually singular measures mu,nu on T, nu nonzero,
Pmu/Pnu tends non-tangentially to zero nu-almost everywhere, where

    Pnu(zeta)=integral_T (1-|zeta|^2)/|xi-zeta|^2 dnu(xi).

This is Lemma 1.3's positive case. Lemma 1.2 states that
P(f nu)/Pnu tends non-tangentially to f nu-almost everywhere for
f in L1(nu). Its proof differentiates measures and uses positive harmonic
Harnack comparison to pass from radii to cones; Lemma 1.3 follows by
applying that result to dnu/d(mu+nu). Definitions and proofs were read.

(JP) P. W. Jones and A. G. Poltoratski, *Asymptotic growth of Cauchy
transforms*, Ann. Acad. Sci. Fenn. Math. 29 (2004), 99-120,
Theorem 1.2 with n=2. Paper id jones-poltoratski-2004-asymptotic;
no arXiv id. Source: https://www.acadsci.fi/mathematica/Vol29/jones.pdf .
For a positive Borel nu on R with
integral (1+|t|)^(-1)dnu(t)<infinity, define

    Pnu(x+iy)=integral y/[(x-t)^2+y^2] dnu(t),
    Qnu(x+iy)=integral (x-t)/[(x-t)^2+y^2] dnu(t), y>0.

If Qnu/Pnu tends to zero non-tangentially nu-almost everywhere on a
Borel set A, the restriction of nu to A is absolutely continuous.
This is the cone theorem, not radial-only Theorem 1.1. Definitions and
the full Section 3 proof have been read. We localize it to compact
real-line supports before applying it to the original circle.

The definition of R and the determinant imply, first off the discrete
zero set of H and then by continuity,

    V=HR/(4pi),              Vsharp=Hsharp R/(4pi).

The logarithm relation, followed by surjectivity of pi, implies
exp R=(z-a0)(w-conjugate(a0)). Hence on this same S,

    p=integral [Ek(t_a)-J(t_a)(R+l_a+lstar_a)/(4pi)]q ds,
    p^(-1)=integral [Ekc(t_a)-J(t_a)(R+l_a+lstar_a)/(4pi)]
                                               conjugate(q) ds. (2)

Define on S

    E=exp(R/2),       Psi=(z-a0)/E,
    z=a0+E Psi,       w=conjugate(a0)+E/Psi.                       (3)

These are nonzero, single-valued holomorphic functions. Their disk lifts
are denoted by the same letters. Put h=(Lz+Lw)/2 and g=(Lz-Lw)/2;
then E=rho exp h and Psi=exp g, with the already fixed logarithms.

### 2. One full-cone set and the actual sheet bound

Suppose sigma is nonzero. Write

    sigma_z=f_z m+sigma,       sigma_w=f_w m+sigma,
    f_z,f_w>=0,               f_z,f_w in L1(m).

Put A0=Lz+Lw. Since Re A0>0, chi=Log(1+A0), using the right-half-plane
logarithm, has Re chi>=0 and |Im chi|<pi/2. For
chi=c0+sum_(j>=1)c_j zeta^j, orthogonality on every centered circle gives

    integral |Re(chi(r xi)-c0)|^2 dm
      =integral |Im(chi(r xi)-c0)|^2 dm
      =(1/2)sum_(j>=1)|c_j|^2 r^(2j).

Thus the Taylor coefficients are square summable, chi has an L2 boundary
function, and Re chi=P(b0 m) for a nonnegative b0 in L2(m). The last
identity follows from its Fourier coefficients or the Poisson formula on
smaller circles. Since Rcal=A0+2log rho, a constant C0>0 yields

    log(1+|Rcal|)<=C0+Re chi=P(b m), b=C0+b0 in L2(m).             (4)

Use (P) with denominator sigma and numerators f_z m,f_w m,m,b m.
Choose one Borel sigma-full set X inside an m-null carrier of sigma on
which all limits hold in every cone

    Gamma_M(xi)={zeta in Delta:|zeta-xi|<M(1-|zeta|)}, M=2,3,... .

The countable intersection over apertures is still sigma-full. At each
xi in X, throughout each fixed cone, H0=P sigma satisfies

    H0->infinity,
    Re Lz=H0+o(H0),          Re Lw=H0+o(H0),
    Re h=H0+o(H0),           Re g=o(H0),
    log(1+|Rcal|)=o(H0).

In particular, throughout that cone,

    |E|->infinity,
    log(|Psi|+|Psi|^(-1))=o(log|E|),
    log(1+|Rcal|)=o(log|E|),
    |Z-a0|->infinity,       |W-conjugate(a0)|->infinity.           (5)

At each point choose epsilon=+1 or -1 so that

    r=epsilon E,        v=epsilon Psi,        |arg r|<=pi/2.

The reference Log r in a slightly wider sector fixes an integer n by

                       R/2=Log r+pi i n.                        (6)

Its parity is fixed by epsilon. On a sufficiently small neighborhood
epsilon is held fixed, Log r is holomorphic, and n is constant. Pointwise
|n|<=C(1+|R|), since |Im Log r|<=pi/2. Therefore (5) gives, eventually
throughout every fixed cone,

                       1+|n|<=|r|^(1/4).                        (7)

This is not a bounded-sheet assumption. All integers in (7) will be
handled uniformly.

### 3. Exact rows and holomorphic amplitude estimates

Fix a compact K in C*=C\{0} and a larger relatively compact open
v-neighborhood. For a in Gamma put delta_a=a-a0 and
b_a(v)=(delta_a/v+conjugate(delta_a)v)/2. For large |r| set

    xi_a=r exp((l_a(a0+rv)+lstar_a(conjugate(a0)+r/v))/2).

The source logarithms are their small Taylor branches. The root is
holomorphic for v in the neighborhood and in a wider r-sector, and

    xi_a^2=r^2-2r b_a(v)+|delta_a|^2,
    xi_a=r-b_a(v)+O_K(1/r),       xi_a/r=1+O_K(1/r).              (8)

All estimates are uniform in the COMPLETE source parameter a. Also
R+l_a+lstar_a=2Log xi_a+2pi i n. Part (3) of fact
**f783607d295976c1** identifies the EXACT two source kernels

    K_n^+=(i/4)[(1-n)H_0^(1)(k xi_a)-n H_0^(2)(k xi_a)],
    K_n^-=(-i/4)[n H_0^(1)(k xi_a)+(1+n)H_0^(2)(k xi_a)].        (9)

The cited identity is first stated on closed subsectors of the open
right half-plane. For fixed large |r| and v in the present neighborhood,
both its entire-kernel side and its Hankel side are holomorphic on the
connected larger sector |arg r|<2pi/3, with their stated logarithms.
The identity theorem extends it to that sector. In particular the exact
-in J_0/2 correction in BOTH kernels remains present across the reference
imaginary axis; it is not an asymptotic error.

The special-function input is the following uniform estimate for fixed
k>0, large |u|, and |arg u|<=2pi/3, using compatible square roots:

    H_0^(1)(ku)=sqrt(2/(pi k))u^(-1/2)e^(i(ku-pi/4))(1+O(1/|u|)),
    H_0^(2)(ku)=sqrt(2/(pi k))u^(-1/2)e^(-i(ku-pi/4))(1+O(1/|u|)). (10)

Each remainder is relative to its OWN exponential, including a decaying
exponential. Source: Gergő Nemes, *Error bounds for the large-argument
asymptotic expansions of the Hankel and Bessel functions*, arXiv
**1606.07961v2**, 2 March 2017, Theorem **1.5**, Appendix A (A.1)-(A.2),
and Propositions **B.1,B.4**; paper id 1606.07961v2.

For clarity, the precise carrying theorem bounds the remainder in

    K_nu(u)=sqrt(pi/(2u))e^(-u)
             [sum_(j<N)a_j(nu)u^(-j)+R_N^K(u,nu)]

by |a_N(nu)||u|^(-N) sup_(s>=1)|Lambda_(N+max(0,1/2-|nu|))(2us)|
when nu is real, |nu|<N+1/2, and |arg u|<3pi/2.
Here Lambda_p(w)=w^p e^w Gamma(1-p,w), with continued branches.
Use N=1, nu=0, and the +/-pi/2 Hankel-to-K rotations in Appendix A.
For the sector in (10), the rotated arguments have |arg|<=7pi/6.
B.1 gives bounded terminants up to |arg|=pi, including the finite
bound there. B.4 bounds them beyond pi by a constant multiple of
|cos(arg)|^(-p) plus a continued term covered by B.1. These bounds
are uniform for |arg|<=7pi/6 and s>=1. The integral-remainder proof
of Theorem 1.5 and proofs of B.1/B.4 were read. This covers a
neighborhood of the imaginary r axis; no Stokes boundary is omitted.

Let c=exp(i pi/4)/sqrt(8pi k). Define FOUR EXACT amplitudes by

    (i/4)integral H_0^(1)(k xi_a)q ds
                             =c r^(-1/2)e^(ikr) A_r(v),
    (-i/4)integral H_0^(2)(k xi_a)q ds
                      =conjugate(c) r^(-1/2)e^(-ikr) B_r(v),
    (i/4)integral H_0^(1)(k xi_a)conjugate(q) ds
                             =c r^(-1/2)e^(ikr) C_r(v),
    (-i/4)integral H_0^(2)(k xi_a)conjugate(q) ds
                      =conjugate(c) r^(-1/2)e^(-ikr) D_r(v).

The subscript r is a parameter, not a derivative. These functions are
holomorphic in (r,v). Define the leading angular functions

    A(v)=integral exp(-ik b_a(v))q ds,
    B(v)=integral exp(+ik b_a(v))q ds,
    C(v)=integral exp(-ik b_a(v))conjugate(q) ds,
    Dhat(v)=integral exp(+ik b_a(v))conjugate(q) ds.

Substituting (8) in (10) and integrating over the fixed compact source
gives, uniformly on K and |arg r|<=pi/2,

    A_r=A+O_K(1/|r|), B_r=B+O_K(1/|r|),
    C_r=C+O_K(1/|r|), D_r=Dhat+O_K(1/|r|).                         (11)

The same O_K(1/|r|) bound holds for one partial r- or v-derivative
of each error. Specifically, first obtain (11) on the larger compact
v-neighborhood and |arg r|<=pi/2+delta with 0<delta<pi/6.
Cauchy's formula on fixed-radius r- and v-disks around the smaller
domain gives the derivative estimates; for large r these disks stay
in the larger sector. This differentiates holomorphic exact errors,
not a formal asymptotic symbol.

Let P_n,M_n be the integrals of (9) against q and conjugate(q).
Their exact expressions are

    P_n=r^(-1/2)[(1-n)c e^(ikr)A_r+n conjugate(c)e^(-ikr)B_r],
    M_n=r^(-1/2)[-n c e^(ikr)C_r+(1+n)conjugate(c)e^(-ikr)D_r]. (12)

On S the two individual equations, with the original incident factor,
are

    P_n=p0 exp(ik r h_d(v)),   M_n=p0^(-1)exp(-ik r h_d(v)),
    p0=exp(ik d.a0), |p0|=1,
    h_d(v)=(exp(-i alpha)v+exp(i alpha)/v)/2.                    (13)

### 4. Discrete exceptional directions and two-row transversality

A,B,C,Dhat are holomorphic on C* and none vanishes identically. To prove
this without an extra physical assumption, angular integration of the
absolutely convergent exponential series gives

    J((z-a)(w-conjugate(a)))
      =(1/(2pi))integral_0^(2pi)
         exp((ik/2)[e^(-it)(z-a)+e^(it)(w-conjugate(a))]) dt.

If A were identically zero, substituting its source integral and
interchanging the two compact integrals would give H identically
zero. This contradicts H composed with mathfrak n not identically zero. Also

    B(v)=A(-v),
    C(v)=conjugate(B(1/conjugate(v))),
    Dhat(v)=conjugate(A(1/conjugate(v))).

The other three functions therefore are not identically zero. Define

    Zexc={v in C*: A(v)B(v)C(v)Dhat(v)h_d'(v)=0}.                  (14)

It is discrete in C*, countable, and invariant under v->-v.
The two critical directions are v=+/-exp(i alpha). No lower amplitude
bound is assumed at Zexc or near 0 or infinity.

We prove an internal assertion. For each compact K in C*\Zexc, there
is T_K such that every common solution of (13) with

    v in K, |arg r|<=pi/2, |r|>T_K,
    N:=1+|n|<=|r|^(1/4)                                      (15)

has a nonzero two-row Jacobian in the ambient variables (r,v).

Choose a compact neighborhood of K avoiding Zexc. By (11) the four
exact amplitudes there are uniformly bounded above and away from zero
for large r. Their logarithmic v-derivatives are bounded, and their
logarithmic r-derivatives are O_K(1/|r|). Put

    F=P_n M_n-1,       G=P_n-p0 exp(ik r h_d(v)).
    
The exact product of (12) is

    F+1=r^(-1)[e^(2ikr)a_n+e^(-2ikr)b_n+m_n],
    a_n=n(n-1)c^2 A_r C_r,
    b_n=n(n+1)conjugate(c)^2 B_r D_r,
    m_n=|c|^2[(1-n^2)A_r D_r-n^2 B_r C_r].                    (16)

All three coefficients and their first v-derivatives are O_K(N^2);
their first r-derivatives are O_K(N^2/|r|). If its integer product
does not vanish, |a_n| or |b_n| is bounded below by c_K N^2, and
its logarithmic derivatives have the bounds just specified.
For example |n(n+1)|/N^2 has a positive uniform lower bound for
integers n outside {0,-1}.

Suppose first y=Im r>=0. If n=0 or -1 then b_n=0, so (16) gives
|P_n M_n|<=C_K N^2/|r|<1 for large r, impossible at a common zero.
Otherwise, since |e^(2ikr)|<=1, at a zero of F one has

    V_-:=r^(-1)e^(-2ikr)b_n=1+O_K(N^2/|r|).                   (17)

By (15), N^2/|r|<=|r|^(-1/2). Therefore

    e^(2ky) comparable to |r|/N^2,
    e^(-2ky)=O_K(N^2/|r|).                                   (18)

For partial derivatives the integer n is held fixed. The derivative
of V_- in r is V_-[-2ik-1/r+(partial_r b_n)/b_n]. The other terms
in (16) and their first r,v derivatives are O_K(N^2/|r|).
It follows that at the common zero

    partial_r F=-2ik+O_K(N^2/|r|),    partial_v F=O_K(1).        (19)

Factor the incoming term in the first row:

    P_n=n conjugate(c)r^(-1/2)e^(-ikr)B_r(1+delta_n),
    delta_n=((1-n)c A_r)/(n conjugate(c)B_r)e^(2ikr).

Since |1-n|/|n|<=2, (11) and (18) bound delta_n and each of its first
r,v derivatives by O_K(N^2/|r|). Thus |delta_n|<1/2 for large r and

    (partial_r P_n)/P_n=-ik+O_K(N^2/|r|),
    (partial_v P_n)/P_n=O_K(1).                               (20)

At G=0, P_n=p is nonzero, so

    (partial_r G)/P_n=O_K(1),
    (partial_v G)/P_n=-ik r h_d'(v)+O_K(1).

Combining these estimates gives

    det d(F,G)/P_n=-2k^2 r h_d'(v)+O_K(N^2+1).                 (21)

This is nonzero: |h_d'| is bounded below on K and N^2=o(|r|).

For y<=0 the potentially growing coefficient is a_n. If n=0 or 1,
it vanishes and (16) again implies |P_n M_n|<1. For the other
integers the same exact equation yields

    V_+:=r^(-1)e^(2ikr)a_n=1+O_K(N^2/|r|),
    e^(2ky)=O_K(N^2/|r|).

Now partial_r V_+=V_+[2ik-1/r+(partial_r a_n)/a_n], so
partial_r F=2ik+O_K(N^2/|r|) and partial_v F=O_K(1).
Factoring (1-n)c r^(-1/2)e^(ikr)A_r from P_n gives a relative
remainder with first derivatives O_K(N^2/|r|), since
|n/(1-n)|<=2. Hence
(partial_r P_n)/P_n=ik+O_K(N^2/|r|) and
(partial_v P_n)/P_n=O_K(1). The resulting determinant is

    det d(F,G)/P_n=2k^2 r h_d'(v)+O_K(N^2+1),                  (22)

also nonzero. For y=0, every term in (16) is O_K(N^2/|r|), so
there is no common zero for large r. The assertion is proved.

The inverse function theorem makes these common zeros isolated.
If an original point of S satisfied (15), epsilon in (6) could be
held fixed on a neighborhood; r,v would be holomorphic there and n
locally constant. Equations (2) would give F=G=0 identically on that
neighborhood. Its image would have to be the one isolated zero.
Thus r,v, hence z,w, would be constant on an open subset of S and,
by the identity theorem, on connected S. This contradicts nonconstancy
of its given coordinate map. We have proved the crucial consumer:

    The original S has NO points satisfying (15), for |r|>T_K. (23)

The large derivative -ik r h_d'(v) in (21)-(22) comes from the fixed
individual plane equation. The scalar product alone does not give
this exclusion of a nonconstant common component.

### 5. Connected full-cone cluster sets give one angular limit

Fix xi in X and an integer M>=2. If K is compact in C*\Zexc,
K union (-K) is also disjoint from Zexc. Equations (5)-(7) and (23)
show that Psi eventually avoids K throughout Gamma_M(xi).
Every spherical cluster value of Psi at xi within this cone therefore
belongs to

                         Zexc union {0,infinity}.              (24)

For t>0 put Omega_t=Gamma_M(xi) intersect B(xi,t). This is nonempty
and convex: the cone condition is
|zeta-xi|+M|zeta|<M, a strict convex sublevel condition. Its continuous
image Psi(Omega_t) is connected. The closures of these images in the
Riemann sphere are nonempty compact connected sets nested as t decreases.
Their intersection is the cluster set, and is nonempty and connected.

The set in (24) is countable, because Zexc is discrete in C*.
Any connected subset of the sphere containing two distinct points is
uncountable: a continuous real distance function maps it onto a set
containing a nondegenerate interval. Thus the cluster set is a singleton.
Psi has a spherical limit through the entire cone. The radial tail
belongs to every Gamma_M(xi), so all aperture limits agree. Consequently
Psi has a full non-tangential limit at every xi in X, equal to zero,
infinity, or a finite nonzero point of Zexc.

Call these Borel subsets X_0,X_infinity,X_f. Borel measurability follows
by testing the radial limits on a fixed sequence of radii tending to one.
They partition X. No rate of approach to any angular zero was assumed
or needed in this step.

### 6. All three limit cases force a small conjugate part

For the zero and infinite angular limits we need a growth bound only
where BOTH coordinates tend to infinity, as already guaranteed by (5).
Choose M0>=1 with |a-a0|<=M0 on Gamma, and put

    T0=(|z-a0|+M0)(|w-conjugate(a0)|+M0).

The exact kernel series and h_j<=j imply

    |J(t)|<=exp(k sqrt|t|),
    |Ek(t)|+|Ekc(t)|<=C(1+|t|)exp(k sqrt|t|).

Indeed sum_(j>=0)(x^2/4)^j/(j!)^2<=cosh x<=exp x, and
sum_(j>=1)j b^j/(j!)^2<=b sum_(j>=0)b^j/(j!)^2 for b>=0.
The normalized source logarithms are uniformly bounded in this joint
exterior region by their small Taylor expansions, and |t_a|<=T0.
The two complete integrals in (2) then give both signs of the bound

    |Re(lambda z+eta w)|
      <=k sqrt T0+C+log(1+T0)+log(1+|R|).                     (25)

In particular all actual R terms are retained.

At xi in X_infinity, throughout each cone |Psi|->infinity and
|E|/|Psi|->infinity, while log|Psi|=o(log|E|).
Isolate Re(lambda(z-a0)) in (25) and divide by
|lambda||E||Psi|. The eta w term is O(|Psi|^(-2)); the
square-root term is O(|Psi|^(-1)); the remaining terms vanish because
their numerator is O(log|E|)+o(log|E|). Therefore

                     cos(Im Lz+arg lambda)->0                 (26)

throughout each cone. On a sufficiently short connected cone tail,
the absolute value of that cosine is less than 1/2. Its continuous
phase lies in one interval (pi/3+j pi,2pi/3+j pi), j in Z.
Nested nonempty tails cannot change j. The limit in (26) forces the
phase to the unique cosine zero in that interval. The shared radial
tail identifies these finite limits for different apertures. Hence

                     Im Lz/Re Lz->0 on X_infinity,             (27)

since Re Lz tends to infinity.

At xi in X_0, isolate Re(eta(w-conjugate(a0))) in (25) and divide by
|eta||E|/|Psi|. The other coordinate term is O(|Psi|^2), the
square-root term is O(|Psi|), and the logarithmic terms tend to zero
by (5). This gives cos(Im Lw+arg eta)->0 throughout each cone.
The same connected-tail argument with its disjoint phase intervals
and common radial tail yields a finite limit of Im Lw. Thus

                         Im Lw/Re Lw->0 on X_0.               (28)

Now take xi in X_f. Psi and its inverse are bounded throughout every
sufficiently short cone tail. There is no lower bound assumption for
ANY angular amplitude at the finite limit. The exact rows (12) and
their upper amplitude bounds give on this compact directional region

    1=|P_n M_n|<=C(1+|n|)^2 exp(2k|Im r|)/|r|.                (29)

If E were real at a point on a sufficiently short tail, choose epsilon
so r=|E|>0. Equation (7) makes the right side of (29) at most
C|r|^(-1/2)<1. Therefore E is NEVER real on that entire tail.

Since E=exp(Rcal/2), the continuous real-valued Im(Rcal/2) must
then lie in the disjoint union of intervals (j pi,(j+1)pi), j in Z.
Connectedness of the tail places it in one fixed interval. It is
bounded there. As Im h=Im(Rcal/2) and Re h tends to infinity,

                            Im h/Re h->0 on X_f.              (30)

Existence of an imaginary limit is not needed here. A finite bound
for each cone suffices for the full non-tangential ratio limit.
This step also covers limits where several angular amplitudes vanish.

### 7. Localized Jones–Poltoratski on the original circle

Here is the precise circle consequence of (JP). Suppose F is
holomorphic on Delta with Re F>0 and Herglotz measure nu. If a Borel
set A lies in an m-null carrier of nu_s, and Re F tends to infinity
and Im F/Re F tends to zero non-tangentially there, then nu_s(A)=0.

Choose a closed arc I and a smaller closed arc J inside its relative
interior, and a Cayley pole outside I. Finitely many choices of the
smaller arcs J cover T. Rotate the pole to 1 and put

    phi(zeta)=i(1+zeta)/(1-zeta),
    tilde_nu=phi_*(nu restricted to I),
    d lambda0(t)=(1+t^2)d tilde_nu(t).

The support of lambda0 is compact, so it is finite positive and
satisfies the integrability hypothesis of (JP). The complementary
Herglotz integral, including the imaginary constant of F, is bounded
holomorphic near J. For z=x+iy=phi(zeta), t=phi(xi), substitution gives

    (xi+zeta)/(xi-zeta)=it+i(1+t^2)/(z-t).

Thus the integral over I, in the z variable, is

    P lambda0(z)+i Q lambda0(z)+i integral t d tilde_nu(t).

The omitted terms and last constant are bounded and do not affect
the ratio limit since Re F tends to infinity. At A intersect J we
therefore have Q lambda0/P lambda0->0. Cone correspondence follows
in both directions from

    Im phi(zeta)=(1-|zeta|^2)/|1-zeta|^2,
    |phi(zeta)-phi(xi)|=2|zeta-xi|/(|1-zeta||1-xi|);

near J the denominators have fixed positive lower and upper bounds.
The set phi(A intersect J) has Lebesgue measure zero because phi
is smooth on I. Applying (JP) proves
lambda0(phi(A intersect J))=0. The positive weight 1+t^2>=1 then
gives nu(A intersect J)=0. A finite covering proves the consequence.

Apply it first to F=Lz on X_infinity, then to F=Lw on X_0, using
(27)-(28) and the common singular part sigma. Their real parts diverge
by Section 2. We obtain sigma(X_infinity)=sigma(X_0)=0.
The Herglotz measure of h=(Lz+Lw)/2 is (sigma_z+sigma_w)/2; its
singular part is again sigma. Apply the consequence to h on X_f
using (30). It gives sigma(X_f)=0. Since these sets partition the
sigma-full X, sigma=0. Equation (1) gives the claimed conclusion.
This completes the author proof.

## Scope and author audit

The new step is uniform two-row transversality and its ORIGINAL
nonconstant-component consumer, followed by connected cone cluster
sets. Lower amplitude bounds are used only on each fixed compact
set avoiding the discrete zero set. Angular zeros remain possible
cluster values, and the finite-limit phase argument uses upper bounds
only. No minimum modulus bound on common-singular cones is assumed.

The actual sheet range 1+|n|<=|r|^(1/4) is derived on a common full
set for the singular measure, not imposed globally. Every integer in
that range is handled uniformly in the derivative estimates.
The -in J/2 monodromy is present in both rows; the reference sector
includes a neighborhood of its imaginary-axis boundary. The fixed
coefficient-one incident factor is differentiated without modification.

The component's nonconstancy is essential. Isolated ambient zeros,
including any zeros satisfying both individual rows, do not contradict
this argument. The prior scalar-product root construction is not duplicated. Only the
now-accepted exact kernel identification in f783607d295976c1 is a
predecessor input. Nondegeneracy of the angular functions already follows
from H composed with mathfrak n not identically zero, so no unreviewed extra
physicality hypothesis has entered.

If accepted, the theorem would remove common singular coordinate-log
denominators. It would NOT give boundary exponential integrability,
an original mu half-moment, decay of E_B, C010 source correlation,
zero Mixed mass, or a nonnested uniqueness conclusion.
