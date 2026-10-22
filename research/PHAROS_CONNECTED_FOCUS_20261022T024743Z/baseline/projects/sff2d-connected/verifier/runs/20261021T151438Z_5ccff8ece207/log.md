started_at_utc: 2026-10-21T15:14:38.866701+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a15f07-5d04-7c53-9a8e-bbeff9c56a34
--------
user
Run_id: 20261021T151438Z_5ccff8ece207. Statement: Let D be the bounded interior of a C-infinity embedded Jordan curve Gamma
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
obstacle uniqueness conclusion is asserted.. Proof:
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
**f783607d295976c1** identifies the exact complete source factors with
the integrals, against q and conjugate(q), of the following kernels

    K_n^+=(i/4)[(1-n)H_0^(1)(k xi_a)-n H_0^(2)(k xi_a)],
    K_n^-=(-i/4)[n H_0^(1)(k xi_a)+(1+n)H_0^(2)(k xi_a)].        (9)

The cited equalities of the complete integrals are first stated on closed
subsectors of the open right half-plane. For each fixed v in the present
neighborhood, both sides are holomorphic in r on the connected domain
|r|>R_K, |arg r|<2pi/3, after increasing R_K uniformly in v if necessary.
The entire-kernel side uses R=2Log r+2pi i n there. The Hankel arguments
xi_a stay away from the negative real axis and zero, with the compatible
Log xi_a. The identity theorem extends the equalities of the complete
integrals to that larger domain. In particular the exact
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

In particular, interchanging the two compact integrals gives the identity

    H(z,w)=-(1/(2pi))integral_0^(2pi)
      exp((ik/2)[e^(-it)(z-a0)+e^(it)(w-conjugate(a0))]) A(e^(it)) dt.

Thus A identically zero would make H identically zero, contradicting
H composed with mathfrak n not identically zero. Also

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
Explicitly, |n(n+1)|/N^2>=2/9 for every integer n outside {0,-1},
and |n(n-1)|/N^2>=2/9 for every integer n outside {0,1}.
Thus these lower bounds are uniform even when the actual integer varies.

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

The inverse function theorem makes these common zeros isolated in the
ambient (r,v) domain. Here F=G=0 is equivalent to the two rows (13),
because G=0 gives P_n=p!=0 and F=0 then gives M_n=p^(-1).
If an original point of S satisfied (15), epsilon in (6) could be
held fixed on a neighborhood; r,v would be holomorphic there and n
locally constant. Equations (2) would give F=G=0 identically on that
neighborhood. After shrinking that neighborhood, continuity puts its image in the
ambient isolating neighborhood, so its image is the one isolated zero.
No nonvanishing derivative of the map S->C^2 is required at this step;
in particular it also applies at ramification points.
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

From (3), throughout the cones in (5),

    T0=|E|^2(1+M0/(|E||Psi|))(1+M0|Psi|/|E|)
       =|E|^2(1+o(1)).

Both error factors tend to one because both coordinate moduli tend to
infinity. In particular log(1+T0)=O(log|E|).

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
This completes the proof.

Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T151438Z_5ccff8ece207/verification.json.
codex
I’m using the three required verification skills to check the proof in order, verify its cited facts and papers, and write the verdict JSON to the specified path.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat ../fact_graph/facts/e4c1af8963ee1d40.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: e4c1af8963ee1d40
problem_id: sff2d-connected
author: max3
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "Poltoratskii1993_relative_Poisson", "authors": ["A. G. Poltoratskii"], "title": "The Boundary Behavior of Pseudocontinuable Functions", "year": 1993, "cited_for": "Positive-measure relative non-tangential Poisson limits and the mutually singular zero-ratio statement. Exact source read: English author manuscript dated 24 April 1992; Algebra i Analiz 5:2 (1993), 189-210; English translation St. Petersburg Math. J. 5:2 (1994), 389-406.", "grounding": "Exact primary manuscript definitions and both proofs read; targeted search_arxiv_theorems returned weaker/unrelated results, and no arXiv identifier for this source was found.", "paper_id": "poltoratski-1993-boundary-author", "statement_used": "On T={xi in C:|xi|=1}, let nu be a finite nonzero positive Borel measure and f in L1(nu). With Pnu(zeta)=integral_T (1-|zeta|^2)/|xi-zeta|^2 dnu(xi), P(f nu)(zeta)/Pnu(zeta) tends non-tangentially to f(xi) for nu-almost every xi. If mu and nu are mutually singular finite positive Borel measures and nu is nonzero, Pmu/Pnu tends non-tangentially to zero for nu-almost every xi. Only these positive-measure cases of Lemmas 1.2 and 1.3 are used.", "theorem_id": "Lemmas 1.2 and 1.3", "url": "https://people.math.wisc.edu/~poltoratski/CLARK.dvi"}, {"key": "JonesPoltoratski2004", "authors": ["P. W. Jones", "A. G. Poltoratski"], "title": "Asymptotic growth of Cauchy transforms", "year": 2004, "cited_for": "For a positive real-line measure with integral (1+|t|)^(-1) dnu finite, non-tangential Qnu=o(Pnu) nu-a.e. on a Borel set forces absolute continuity of its restriction. Definitions and complete section 3 proof read in Ann. Acad. Sci. Fenn. Math. 29 (2004), 99-120.", "grounding": "Targeted search_arxiv_theorems attempted; no exact result found. Exact primary journal PDF and author publication list supply source grounding; no arXiv identifier found.", "paper_id": "jones-poltoratski-2004-asymptotic", "statement_used": "Let nu be a positive Borel measure on R with integral_R (1+|t|)^(-1)dnu(t)<infinity. For y>0 set Pnu(x+iy)=integral_R y/((x-t)^2+y^2)dnu(t) and Qnu(x+iy)=integral_R (x-t)/((x-t)^2+y^2)dnu(t). If Sigma is Borel and Qnu/Pnu tends to zero non-tangentially at nu-almost every point of Sigma, then nu restricted to Sigma is absolutely continuous with respect to Lebesgue measure. This is the n=2 positive-measure specialization of Theorem 1.2, with R1=Q and R2=P, not radial Theorem 1.1.", "theorem_id": "Theorem 1.2 (n=2)", "url": "https://www.acadsci.fi/mathematica/Vol29/jones.pdf"}]
---

## statement
Let D be the bounded interior of a C-infinity embedded Jordan curve Gamma in the complex plane. Put G=C\closure(D), and Gstar={conjugate(z):z in G}. Fix k>0, a real angle alpha, a point a0 in D, and rho>0 such that the closed Euclidean disk of center a0 and radius rho is contained in D. Fix a complex density q in C-infinity(Gamma). In the intended application q is the original material's actual normal derivative for the one coefficient-one incident plane wave; the density is fixed throughout this theorem.

Set lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha), and

    p(z,w)=exp(lambda z+eta w),          (z,w) in G x Gstar.

For a in Gamma let l_a(z) be the single-valued holomorphic logarithm of (z-a)/(z-a0) on G normalized to tend to zero at infinity. Let lstar_a(w)=conjugate(l_a(conjugate(w))). Define h_j=sum_(ell=1)^j 1/ell for each integer j>=1, and let gamma_E denote Euler's constant. Define the entire functions

    J(t)=sum_(j>=0) (-k^2 t/4)^j/(j!)^2,
    E(t)=[i/4-(log(k/2)+gamma_E)/(2pi)]J(t)
         -(1/(2pi))sum_(j>=1) (-1)^(j+1)h_j(k^2 t/4)^j/(j!)^2,
    Ec(t)=E(t)-(i/2)J(t).

For t_a=(z-a)(w-conjugate(a)), use ordinary positive arclength ds_a on Gamma and define

    H(z,w)=-integral_Gamma J(t_a)q(a) ds_a,
    Hsharp(z,w)=-integral_Gamma J(t_a)conjugate(q(a)) ds_a,
    V(z,w)=p(z,w)-integral_Gamma E(t_a)q(a) ds_a
           +(1/(4pi))integral_Gamma J(t_a)[l_a(z)+lstar_a(w)]q(a) ds_a,
    Vsharp(z,w)=p(z,w)^(-1)-integral_Gamma Ec(t_a)conjugate(q(a)) ds_a
           +(1/(4pi))integral_Gamma J(t_a)[l_a(z)+lstar_a(w)]conjugate(q(a)) ds_a.

Let S be a connected Riemann surface and let n=(z,w):S -> G x Gstar be a nonconstant holomorphic map. The intended S,n are the same normalization and coordinate map of the irreducible determinant component selected by the physical outer-wall germ, not a newly selected component. Assume precisely the following source-normalization conditions:

1. (VHsharp-Vsharp H) o n is identically zero, and H o n is not identically zero.
2. There are s0 in S, a connected open neighborhood O of s0, and a holomorphic function ell on O such that w(s0)=conjugate(z(s0)),

       exp(ell)=(z-a0)(w-conjugate(a0)) on O,
       ell(s0)=log|z(s0)-a0|^2,
       V o n=(H o n)ell/(4pi),
       Vsharp o n=(Hsharp o n)ell/(4pi) on O.

   Thus O is the given physical common-zero germ on its physical sheet.
3. The given based universal covering is pi:Delta -> S, pi(0)=s0, where Delta is the unit disk. This is the original disk covering; it is not replaced in the conclusion.

The meromorphic quotient R=4pi(V o n)/(H o n) extends holomorphically over S and agrees with ell on O. Put Z=z o pi, W=w o pi, and calR=R o pi. Choose any beta in R with exp(i beta)=(Z(0)-a0)/|Z(0)-a0|. Let Lz and Lw be the unique holomorphic logarithms on Delta satisfying

    exp(Lz)=(Z-a0)/rho,       exp(Lw)=(W-conjugate(a0))/rho,
    Lz(0)=log(|Z(0)-a0|/rho)+i beta,
    Lw(0)=log(|Z(0)-a0|/rho)-i beta.

Their real parts are positive, and Lz+Lw=calR-2log rho. Define the finite positive Herglotz measures sigma_z,sigma_w on T=boundary(Delta) by

    L_j(zeta)=i Im L_j(0)+integral_T (xi+zeta)/(xi-zeta) d sigma_j(xi),
    j in {z,w}.

Let m=dtheta/(2pi) be normalized arclength on T, and let sigma_j^s be the singular part of sigma_j relative to m. Then

    sigma_z^s = sigma_w^s

as Borel measures on the SAME circle T. This includes both their atoms and their continuous singular parts. No corner-only hypothesis, finite endpoint map, or replacement boundary measure is used.

## proof
Only two external boundary-measure results carry the proof. Neither is a historical project fact.

(P) A. G. Poltoratskii, *The Boundary Behavior of Pseudocontinuable Functions*, author English manuscript dated 24 April 1992, Lemmas 1.2 and 1.3. Journal records: Algebra i Analiz 5:2 (1993), 189-210; English translation St. Petersburg Math. J. 5:2 (1994), 389-406. Source: https://people.math.wisc.edu/~poltoratski/CLARK.dvi . Local paper_id: poltoratski-1993-boundary-author; no arXiv id found.

Here is the complete positive-measure scope used. If nu is a finite nonzero positive Borel measure on T and f belongs to L1(nu), then

    P(f nu)(zeta)/Pnu(zeta) -> f(xi)

non-tangentially for nu-almost every xi. If mu,nu are mutually singular finite positive measures on T and nu is nonzero, then Pmu/Pnu ->0 non-tangentially for nu-almost every xi. The convention is Pnu(zeta)=integral_T (1-|zeta|^2)/|xi-zeta|^2 dnu(xi). These are the positive cases of the two manuscript lemmas, whose proofs were read: measure differentiation first gives the radial ratio, and positive-harmonic Harnack comparison extends it to each fixed cone. The mutually singular statement follows by applying the first statement with the Radon-Nikodym derivative dnu/d(mu+nu). No normalized *complex* Cauchy-transform ratio is used below.

(JP) P. W. Jones and A. G. Poltoratski, *Asymptotic growth of Cauchy transforms*, Ann. Acad. Sci. Fenn. Math. 29 (2004), 99-120, Theorem 1.2 with n=2. Source: https://www.acadsci.fi/mathematica/Vol29/jones.pdf . Local paper_id: jones-poltoratski-2004-asymptotic; no arXiv id found.

Here is the complete scope used. Let nu be a positive Borel measure on R satisfying integral_R (1+|t|)^(-1)dnu(t)<infinity. For y>0 define

    Pnu(x+iy)=integral_R y/[(x-t)^2+y^2] dnu(t),
    Qnu(x+iy)=integral_R (x-t)/[(x-t)^2+y^2] dnu(t).

If Sigma is Borel and Qnu/Pnu tends to zero non-tangentially at nu-almost every point of Sigma, then nu restricted to Sigma is absolutely continuous with respect to Lebesgue measure. The definitions and all of section 3 were read. Its planar argument combines the boundary-integral obstruction on a union of cones with a positive superharmonic expression in the harmonic gradient; the narrower-cone extension uses a normal-family argument. The radial-only Theorem 1.1 has a different conclusion and is not used.

The local file 2005.02897v2, Liaw-Martin-Treil, section 2, was read to cross-check conventions and singular Poisson divergence. It is not needed as a third carrying result: divergence follows directly from (P) in the proof. Targeted theorem-search queries did not recover the old non-arXiv JP theorem; the exact journal original supplies its grounding. Targeted web correction searches found no correction notice, without claiming such a search proves none exists.

## Proof

### 1. The given germ fixes the global sheet and both zero equations

All source functions in the statement are holomorphic on G x Gstar: on each compact product the compact source curve is separated from both coordinate projections, and the kernel, parameter logarithms, and each fixed-order derivative are uniformly bounded there. Their integrals therefore admit differentiation under the integral sign.

Write h=H o n and v0=V o n. Since h is not identically zero on the connected Riemann surface, its zeros form a discrete set D0. The quotient R=4pi v0/h is holomorphic on S\D0 and meromorphic on S. Removing a closed discrete set from a connected surface leaves a connected surface: a path between two points can be perturbed in finitely many small coordinate disks around the discrete points it meets. On O\D0 we have R=ell, so

    exp(R)=(z-a0)(w-conjugate(a0))                      (1)

there. The identity theorem extends (1) throughout S\D0. Its right-hand side is holomorphic and nonvanishing on S. If R had a pole of order r>=1 at a point of D0, then in a local coordinate its leading term c t^(-r), c!=0, would have real part tending to positive infinity along a suitable ray, so exp(R) would be unbounded near that point. This contradicts (1) and local boundedness of the right-hand side. Thus every singularity of R is removable. It equals ell throughout O, including zeros of h.

The identity V=HR/(4pi) on S follows from the quotient and continuity. Where h!=0 the determinant identity gives Vsharp=Hsharp R/(4pi). Continuity extends the latter identity across D0. Both identities concern this one R.

The nonvanishing coordinate functions on the simply connected disk have holomorphic logarithms with the stated base values. Since Z lies in G and the closed rho disk lies in D, |Z-a0|>rho; the reflected assertion gives |W-conjugate(a0)|>rho. Hence u=Re Lz>0 and v=Re Lw>0. By exponentiating and using (1), Lz+Lw-calR+2log rho is a constant in 2pi i Z. Its value at zero is zero, so

    A:=Lz+Lw=calR-2log rho.                            (2)

This proves that the log used in every subsequent estimate is the actual global sheet, not a pointwise principal logarithm of the coordinate product.

For clarity, the Herglotz representations require no growth hypothesis. For any positive harmonic function u on the disk, the measures u(r xi)dm(xi) have constant total mass u(0). A weak limit as r tends to one exists, and the Poisson formula on smaller disks identifies u with the Poisson integral of that limit. Fourier coefficients make the measure unique. The analytic kernel has this real part, and fixing its imaginary value at zero gives the displayed representation for each L_j.

### 2. Uniform control of the complete original source

Choose A0>=1 exceeding |a0| and all |a| for a in Gamma, and put

    T(z,w)=(|z|+A0)(|w|+A0).

For x>=0, comparison of binomial coefficients yields

    sum_(j>=0) (x^2/4)^j/(j!)^2 <= cosh x <= exp(x).

Also, for b>=0,

    sum_(j>=1) j b^j/(j!)^2
      = b sum_(ell>=0) b^ell/[ell!(ell+1)!]
      <= b sum_(ell>=0) b^ell/(ell!)^2.

Using h_j<=j and the exact definitions of E and Ec therefore gives constants depending only on k with

    |J(t)| <= exp(k sqrt|t|),
    |E(t)|+|Ec(t)| <= C(1+|t|)exp(k sqrt|t|).          (3)

We also need the fixed-geometry bound

    sup_(z in G) integral_Gamma |l_a(z)| |q(a)| ds_a < infinity.       (4)

Here is its justification, including the branch. The winding number of any closed loop in G about a in Gamma equals its winding number about a0: the entire connected set closure(D) lies in one component of the complement of the loop, and the winding number is constant there. Thus the ratio (z-a)/(z-a0) has zero winding on every loop, and its normalized logarithm exists. For sufficiently large |z| its logarithmic series gives l_a(z)=O(1/|z|) uniformly in a. On bounded z sets, Re l_a(z)=log|z-a|-log|z-a0|. The second term is uniformly bounded since a0 has positive distance from G. A compact embedded smooth curve admits finitely many uniform graph charts, implying

    length(Gamma intersect B(z,r)) <= C r

for all sufficiently small r>0 and all z. Layer-cake integration of log^-(|z-a|) is therefore uniformly finite. The positive logarithmic part is bounded on any fixed bounded z set.

The imaginary parts of the normalized l_a are uniformly bounded on those bounded z sets. Away from the compact boundary diagonal z=a the family extends continuously to the exterior closure. This extension is local analytic continuation at points with z!=a and z!=a0; the normalization at a fixed large z and zero winding fix its branch continuously in a. Near a boundary diagonal point, rotate a sufficiently small smooth graph chart so its slopes have absolute value less than, for example, 1/4. If a is in the source subarc and z is on the exterior side of the graph, z-a omits a fixed cone pointing to the interior side. The vectors thus lie in a sector of aperture strictly less than 2pi, on which a bounded argument branch exists. A bounded local argument for z-a0 exists as well. The difference between this local logarithm and the normalized one is a constant multiple of 2pi i on the connected exterior-chart times source-subarc parameter set. Finitely many charts cover the compact diagonal; off-diagonal compact sets are handled by the continuous extension. This gives a uniform bound. Multiplication by the bounded density q proves (4). Replacing z by conjugate(w) gives the identical integral bound for lstar_a(w) with either q or conjugate(q), since their moduli agree.

Define the full source corrections on S, with the values pulled back to the disk when desired, by

    s=V-p-HR/(4pi)
     =-integral_Gamma E(t_a)q ds
       +(1/(4pi))integral_Gamma J(t_a)[R+l_a(z)+lstar_a(w)]q ds,
    ssharp=Vsharp-p^(-1)-Hsharp R/(4pi)
     =-integral_Gamma Ec(t_a)conjugate(q) ds
       +(1/(4pi))integral_Gamma J(t_a)[R+l_a(z)+lstar_a(w)]conjugate(q) ds.

All terms of the actual source are retained. The inequality |t_a|<=T, estimates (3)-(4), and compactness of Gamma imply, for a fixed C>=1,

    |s|+|ssharp| <= C(1+T)(1+|R|)exp(k sqrt T).        (5)

The identities proved in step 1 give s=-p and ssharp=-p^(-1) on this same lifted curve. Consequently both signs of Re(lambda z+eta w) are bounded, and on the original disk

    |Re(lambda Z+eta W)|
       <= k sqrt T+log C+log(1+T)+log(1+|calR|),
    T=(|Z|+A0)(|W|+A0).                               (6)

The constants may depend on the fixed material and full source. No uniformity over obstacles is asserted. Inequality (6) is the full two-phase estimate of historical M001, rederived here rather than assumed as a native fact.

### 3. An absolutely continuous majorant for the actual sheet term

Since Re A>0, the function chi=Log(1+A), with the holomorphic logarithm on the right half-plane, satisfies |Im chi|<pi/2 and Re chi=log|1+A|>=0. This choice of Log acts on 1+A; it does not replace calR.

Write chi(zeta)=c0+sum_(n>=1)c_n zeta^n. Orthogonality on each circle gives

    integral_T |Re(chi(r xi)-c0)|^2 dm
      =integral_T |Im(chi(r xi)-c0)|^2 dm
      =(1/2)sum_(n>=1)|c_n|^2 r^(2n).

Boundedness of Im chi makes these sums uniformly bounded. The coefficients are square summable, and their L2 boundary sum chi_b satisfies chi(r xi)->chi_b(xi) in L2(m). Thus Re chi=P(h0 m), where h0=Re chi_b belongs to L2(m) and is nonnegative almost everywhere. The representation follows either by the Fourier coefficients or by taking the L2 limit in the Poisson formula on smaller disks.

Put c=2log rho. From (2), calR=A+c and |1+A|>=1, so

    1+|calR| <= (3+|c|)|1+A|.

Therefore the positive harmonic function

    B=log(3+|c|)+Re chi=P(b m),
    b=log(3+|c|)+h0 in L2(m),                          (7)

satisfies log(1+|calR|)<=B on the whole disk. Its representing measure is absolutely continuous. This reproduces C005's actual-sheet estimate inside the present proof.

### 4. One joint exceptional set for both singular densities

Set tau=sigma_z+sigma_w, and write tau=tau_ac+tau_s relative to m. If tau_s=0 the conclusion follows. Otherwise choose a Borel carrier N of tau_s with m(N)=0. Let f_z=d sigma_z/d tau and f_w=d sigma_w/d tau, choosing Borel representatives such that 0<=f_j<=1 and f_z+f_w=1 tau-almost everywhere. Then

    sigma_j^s=f_j tau_s.                              (8)

Indeed f_j tau_ac is absolutely continuous and f_j tau_s is singular; uniqueness of Lebesgue decomposition proves (8).

Use (P) with denominator tau to obtain

    u/Ptau -> f_z,       v/Ptau -> f_w                 (9)

tau-almost everywhere in each fixed non-tangential cone. Use its mutually singular version with denominator tau_s and numerators tau_ac, m, and b m. On a tau_s-full subset of N it gives

    Ptau_ac/Ptau_s ->0,
    1/Ptau_s ->0,
    B/Ptau_s ->0.                                    (10)

In particular Ptau ->infinity and B/Ptau ->0. Take the intersection of the full sets for these finitely many statements and for integer apertures M>=2 of the regions

    Gamma_M(xi)={zeta in Delta: |zeta-xi|<M(1-|zeta|)}.

Choose a Borel tau_s-full subset E of that intersection, also enforcing f_z+f_w=1 there. All subsequent assertions at a point of E hold throughout every fixed finite-aperture cone. The same E serves both coordinates. No uniform convergence rate across different points of E is used.

### 5. Any imbalance forces a finite angular imaginary limit

Let E_z={xi in E:f_z(xi)>f_w(xi)}. Fix xi in E_z and an integer M>=2. Equations (9)-(10) imply u->infinity and

    v/u -> r0=f_w(xi)/f_z(xi)<1,
    B/u ->0

throughout Gamma_M(xi). Choose a fixed r with r0<r<1. On a sufficiently short tail of this cone, v<=r u. The exact coordinate moduli give

    |Z-a0|=rho exp(u),
    |W-conjugate(a0)|=rho exp(v),
    |Z|+A0 <= C1 exp(u),       |W|+A0 <= C1 exp(v),
    T <= C1^2 exp(u+v),       log(1+T) <= C2+u+v.      (11)

The constants in (11) depend only on the fixed data. In (6) isolate Re(lambda(Z-a0)); the extra terms are bounded by |eta||W|+|lambda||a0|. Divide by |lambda|rho exp(u), which is nonzero because k>0. Equations (7), (11) show that the resulting right-hand side is bounded by a fixed sum of

    exp(-(1-r)u/2), exp(-(1-r)u),
    (1+u)/exp(u), B/exp(u).

Every term tends to zero. Since Z-a0=rho exp(Lz), this proves

    cos(Im Lz+arg lambda) ->0                         (12)

throughout the cone. A fixed choice of arg lambda is enough; it is a constant.

For epsilon>0 the truncated region Gamma_M(xi) intersect B(xi,epsilon) is nonempty and convex: the defining condition is |zeta-xi|+M|zeta|<M, a strict sublevel set of a convex function, intersected with a disk. Choose epsilon small enough that the absolute value in (12) is less than 1/2 throughout this region. The continuous real function Im Lz+arg lambda then takes values in the disjoint union

    union_(j in Z) (pi/3+j pi, 2pi/3+j pi).

The image of the connected region lies in one of those intervals. Every smaller truncated region is nonempty and contained in it, so the integer j cannot change as the tail shortens. Equation (12) now implies convergence to the unique zero pi/2+j pi in that interval. Thus Im Lz has a finite limit on this cone. The radial tail belongs to every Gamma_M(xi), so these limits agree for all M. Every finite aperture is contained in one integer-aperture cone. Hence Im Lz has a finite non-tangential limit at xi.

Define E_w={xi in E:f_w(xi)>f_z(xi)}. At such a point (9)-(10) give v->infinity, u/v->f_z/f_w<1, and B/v->0. Isolate Re(eta(W-conjugate(a0))) in (6), divide by |eta|rho exp(v), and use (11) with u and v interchanged. This yields cos(Im Lw+arg eta)->0. The same convex-tail and shared-radius argument proves a finite non-tangential limit of Im Lw at every point of E_w. This uses the same joint set E, not an independently selected exceptional set.

### 6. The localized circle-to-line exclusion

We prove the precise implication needed to finish. Let F be holomorphic on Delta with Re F>0 and Herglotz representation

    F(zeta)=i b0+integral_T (xi+zeta)/(xi-zeta) d sigma(xi),

where b0 is real and sigma is finite positive. Let Aset be a Borel set on which Im F has a finite non-tangential limit. Then

    sigma_s(Aset)=0.                                 (13)

If sigma_s=0 there is nothing to prove. Otherwise choose a Borel m-null carrier Ns of sigma_s. By (P) applied to m and sigma_s, P sigma_s ->infinity sigma_s-almost everywhere. Thus Re F=P sigma also tends to infinity there. Remove the sigma_s-null exceptional set, retaining the Borel set A_good inside Aset intersect Ns on which this divergence and the finite imaginary limit both hold. It is enough to prove sigma(A_good)=0.

Choose a closed circle arc I and a smaller closed arc J contained in the relative interior of I. Take a Cayley pole outside I. A finite collection of such smaller arcs J can cover T; the argument below is applied to each. Rotate the disk so the chosen pole is 1. Rotation changes neither normalized-arclength null sets nor non-tangential convergence, and the Herglotz kernel transforms by rotating its two arguments together.

For this rotated picture put

    phi(zeta)=i(1+zeta)/(1-zeta),
    tilde_sigma=phi_*(sigma restricted to I),
    d nu(t)=(1+t^2)d tilde_sigma(t).

The image phi(I) is a compact interval. Hence nu is finite positive, compactly supported, and satisfies the exact integrability hypothesis of (JP).

Let H_I(zeta)=integral_I (xi+zeta)/(xi-zeta) d sigma(xi). The complementary integral plus i b0 is holomorphic across a neighborhood of J and bounded there: dist(J,T\I)>0, and the complement measure is finite. Thus on A_good intersect J, Re H_I tends to infinity and Im H_I has a finite angular limit.

Write z=x+iy=phi(zeta), t=phi(xi); the inverses are zeta=(z-i)/(z+i), xi=(t-i)/(t+i). Direct substitution gives

    (xi+zeta)/(xi-zeta)
       = i t+i(1+t^2)/(z-t)
       = (1+t^2)y/[(x-t)^2+y^2]
           +i{(1+t^2)(x-t)/[(x-t)^2+y^2]+t}.

Consequently, with precisely the real-line convention in (JP),

    H_I(phi^(-1)(z))
       = Pnu(z)+i Qnu(z)+i integral_R t d tilde_sigma(t).            (14)

The final integral is finite because the support is compact. Non-tangential regions correspond under phi near each point of J. Explicitly,

    Im phi(zeta)=(1-|zeta|^2)/|1-zeta|^2,
    |phi(zeta)-phi(xi)|=2|zeta-xi|/(|1-zeta||1-xi|).

The denominators stay bounded above and away from zero near J. Hence distance to the boundary and distance to the chosen boundary point are changed by fixed local comparison constants; each cone maps into a cone, in both directions.

Equation (14) now gives Pnu->infinity and a finite limit of Qnu, so Qnu/Pnu->0 at every point of the Borel set Sigma=phi(A_good intersect J). Its Lebesgue measure is zero because m(A_good)=0 and phi is a smooth, locally Lipschitz diffeomorphism on I. By (JP), nu restricted to Sigma is absolutely continuous, and therefore nu(Sigma)=0. The positive weight satisfies 1+t^2>=1, so

    sigma(A_good intersect J)
       =tilde_sigma(Sigma)<=nu(Sigma)=0.

The finite covering by J proves sigma(A_good)=0 and (13). The larger arc restriction was essential: no integrability of a weighted pushforward of the whole circle has been assumed. No harmonic measure of an auxiliary domain or disk has been substituted for sigma.

### 7. Balance on the original circle

Apply (13) to F=Lz and Aset=E_z. It gives sigma_z^s(E_z)=0. On E_z one has f_z>1/2, so (8) gives

    tau_s(E_z) <= 2 sigma_z^s(E_z)=0.

Apply (13) to F=Lw and Aset=E_w. Since f_w>1/2 there, tau_s(E_w)=0. The complement of E already has tau_s measure zero. Thus f_z=f_w=1/2 tau_s-almost everywhere. Equation (8) yields

    sigma_z^s=(1/2)tau_s=sigma_w^s,

as measures on the original disk boundary. This completes the candidate proof.

## intuition
Unequal singular densities make one coordinate exponentially dominate the other. The full reciprocal source phases and an absolutely continuous majorant for the actual-sheet logarithm force its argument into one anti-Stokes branch throughout each cone. Localized circle-to-line transport and Jones–Poltoratski exclude finite angular conjugate limits on singular mass.

exec
/bin/bash -lc 'cat ../fact_graph/facts/f783607d295976c1.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: f783607d295976c1
problem_id: sff2d-connected
author: max2
predecessors: [0e9e4b0317bb0e20]
glossary_introduces: {}
external_refs: [{"key": "Nemes2017-Hankel", "authors": ["Gergő Nemes"], "title": "Error bounds for the large-argument asymptotic expansions of the Hankel and Bessel functions", "arxiv": "1606.07961v2", "year": 2017, "cited_for": "Relative fixed-order Hankel asymptotics uniformly on |arg u|<=pi/2-epsilon, obtained from the K remainder and basic terminant bound; Theorem 1.5 grounded by the prior Matlas search and exact paper text read.", "paper_id": "1606.07961", "theorem_id": "Theorem 1.5; Appendix A (A.1)-(A.2); Proposition B.1"}, {"key": "NIST-DLMF-Bessel", "authors": ["NIST"], "title": "NIST Digital Library of Mathematical Functions, Chapter 10: Bessel Functions", "year": 2010, "cited_for": "Exact Y_0 logarithmic series, Hankel continuation and phase conventions; 10.17.E5-E7 corroborate the phases, while no unrestricted use of the historically corrected 10.17.E14 is made. All quantitative relative remainder bounds used in the proof come from Nemes in the explicitly stated closed sector.", "theorem_id": "10.8.E2; sections 10.11 and 10.17", "url": "https://dlmf.nist.gov/10.8.E2"}]
---

## statement
Let k>0 and alpha be real, and put d=(cos alpha,sin alpha). Identify R^2 with C. Let D be a nonempty bounded connected open subset of R^2 with connected complete C-infinity embedded one-sided boundary Gamma and connected exterior G=R^2\closure(D). Let U(x)=exp(ik d.x)+s(x) be its actual sound-soft total field: (Delta+k^2)U=0 in G, U=0 on the complete Gamma, and s satisfies the outgoing two-dimensional Sommerfeld condition. Set q=partial_nu U on Gamma, where nu points from D into G. The smooth complex density q is fixed throughout, and every integral below is over the COMPLETE Gamma with positive arclength ds. No density or incident coefficient is varied. Fix a0 in D. Write G^*={conjugate(z):z in G}, lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha), and p(z,w)=exp(lambda z+eta w) for independent variables z,w.

Write H_0^(1) and H_0^(2) for the outgoing and incoming Hankel functions. Let K be any nonempty compact subset of C\{0} and 0<delta<pi/2. For h in K and r satisfying |arg r|<=pi/2-delta and sufficiently large |r|, use the principal Log r and put

  z=a0+r h,  w=conjugate(a0)+r/h,
  b=a-a0,  b_h(a)=(b/h+conjugate(b)h)/2,
  xi_a(r,h)=r exp{[Log(1-b/(rh))+Log(1-conjugate(b)h/r)]/2}.

The two logarithms tending to zero are given by their convergent power series. Thus xi_a^2=(z-a)(w-conjugate(a)), xi_a/r tends uniformly to 1, and the Hankel branches and xi_a^(-1/2) are determined by continuation from the positive r axis with Log xi_a=Log r+[Log(1-b/(rh))+Log(1-conjugate(b)h/r)]/2. Define, for every integer n,

  P_n(r,h)=(i/4) int_Gamma [(1-n)H_0^(1)(k xi_a)-n H_0^(2)(k xi_a)]q(a) ds,
  M_n(r,h)=(-i/4) int_Gamma [n H_0^(1)(k xi_a)+(n+1)H_0^(2)(k xi_a)]conjugate(q(a)) ds.

Define holomorphic functions on C\{0} by

  A(h)=int_Gamma exp(-ik b_h(a))q(a) ds,
  B(h)=int_Gamma exp(+ik b_h(a))q(a) ds,
  C(h)=int_Gamma exp(-ik b_h(a))conjugate(q(a)) ds,
  Dhat(h)=int_Gamma exp(+ik b_h(a))conjugate(q(a)) ds,

and put tau=kr-pi/4.

The following paired-source diagnostic holds.

(1) There are constants R0,C0>0, depending on the fixed physical data, K and delta but NOT on n, such that for all h in K, all r in the stated sector with |r|>=R0, and all n in Z,

  P_n M_n = [n(1-n)exp(2i tau)A C+(1-n^2)A Dhat-n^2 B C
               -n(n+1)exp(-2i tau)B Dhat]/(8pi k r)+E_n(r,h),

  |E_n(r,h)|<=C0(1+|n|)^2 exp(2k|Im r|)/|r|^2.

At n=0 there is the stronger uniform estimate

  P_0(r,h)M_0(r,h)=A(h)Dhat(h)/(8pi k r)+O_(K,delta)(|r|^(-2)).

In particular P_0 M_0 cannot equal 1 once |r| exceeds a constant depending only on the indicated fixed data. At any point in the stated region satisfying P_n M_n=1 one has

  sqrt(|r|)<=C1(1+|n|)exp(k|Im r|),

with C1 independent of n.

(2) There exists a single real unit vector theta=(cos beta,sin beta), represented by h_theta=exp(i beta), such that d.theta!=0 and A_theta:=A(h_theta), B_theta:=B(h_theta) are both nonzero. Fix such a theta. For every fixed positive integer n put

  c_n=-i n(n+1)B_theta conjugate(A_theta)/(8pi k),
  t_j=pi j/k  (j a positive integer),

and choose any real phi_n with c_n=|c_n|exp(i phi_n). For all sufficiently large integers j the exact scalar equation

  P_n(r,h_theta)M_n(r,h_theta)=1

has distinct simple roots r_j^(n) with

  r_j^(n)=t_j+phi_n/(2k)+(i/(2k))log(t_j/|c_n|)+O_n(log j/j).

Here the constants may depend on the fixed physical data, theta, n and the chosen phi_n. The roots eventually lie in every fixed sector |arg r|<=pi/2-delta with 0<delta<pi/2. They satisfy

  |P_n(r_j^(n),h_theta)|^2 --> n|B_theta|/[(n+1)|A_theta|] in (0,infinity).

For z_j=a0+r_j^(n)h_theta and w_j=conjugate(a0)+r_j^(n)/h_theta, the modulus of p(z_j,w_j) tends to 0 if d.theta>0 and to infinity if d.theta<0. Consequently, for every sufficiently large j, BOTH equalities

  p(z_j,w_j)=P_n(r_j^(n),h_theta),
  p(z_j,w_j)^(-1)=M_n(r_j^(n),h_theta)

fail. For every negative integer sheet -n, with n>0, the conjugate radii conjugate(r_j^(n)) are distinct simple product roots, and both individual equalities with P_(-n),M_(-n) fail there as well. Thus every fixed nonzero integer sheet has infinitely many exact product roots for the SAME actual q that fail the two individual source equations on that prescribed sheet.

(3) The exact interpretation of the integer in the original source interface is as follows. For a in Gamma let l_a(z) be the holomorphic logarithm of (z-a)/(z-a0) on G normalized to tend to zero at infinity, and let l_a^*(w)=conjugate(l_a(conjugate(w))). Define h_m=sum_(ell=1)^m 1/ell for m>=1, Euler's constant gamma_E, and the entire functions

  J(t)=sum_(m>=0)(-k^2 t/4)^m/(m!)^2,
  E(t)=[i/4-(log(k/2)+gamma_E)/(2pi)]J(t)
       -(1/(2pi))sum_(m>=1)(-1)^(m+1)h_m(k^2t/4)^m/(m!)^2,
  E^c(t)=E(t)-(i/2)J(t).

For t_a=(z-a)(w-conjugate(a)) and any R with exp R=(z-a0)(w-conjugate(a0)), define the complete source factors

  Q^+(z,w,R)=int_Gamma [E(t_a)-J(t_a)(R+l_a(z)+l_a^*(w))/(4pi)]q(a) ds,
  Q^-(z,w,R)=int_Gamma [E^c(t_a)-J(t_a)(R+l_a(z)+l_a^*(w))/(4pi)]conjugate(q(a)) ds.

Whenever z,w are as in (1), the integer n=(R-2Log r)/(2pi i) belongs to Z and one has EXACTLY

  Q^+(z,w,R)=P_n(r,h),   Q^-(z,w,R)=M_n(r,h).

In particular this applies conditionally in the original setting and source interface (S) of fact_id 0e9e4b0317bb0e20. For clarity, that setting starts with a hypothetical strictly nested admissible pair having identical complete complex far fields for the fixed coefficient-one plane wave. Its fixed selected surface S is the connected normalization of the reduced irreducible determinant component selected by a physical outer-wall common-zero germ. Its holomorphic coordinates z,w take values in G x G^*, and its canonical holomorphic logarithm R satisfies exp R=(z-a0)(w-conjugate(a0)), agrees with log|z-a0|^2 on that physical germ, and satisfies p=Q^+, p^(-1)=Q^- everywhere on S. These source-interface conditions are explicit hypotheses here, as they are in that predecessor; existence of the interface is not proved here. This surface, its canonical R, and any given original universal covering are retained, without reselection. At an actual point in the region of (1), its ACTUAL R fixes n, and its individual equations are exactly p=P_n and p^(-1)=M_n. Thus reference-sheet exclusion from (1) applies to such original points only when this actual n is zero.

The product roots of (2), with the prescribed value R_j=2Log r_j+2pi i n (and the corresponding negative-sheet value), fail both equations p=Q^+, p^(-1)=Q^-; they therefore cannot represent points of that canonical lift with those prescribed R-values. They are ambient tests of the scalar product weakening. They are NOT asserted to lie on the selected S or to carry its canonical R. No assertion is made that a coordinate pair cannot occur on another sheet. No new obstacle, source, incidence or equal-data physical pair is constructed. The estimates do not establish compactness of h, boundedness of n, or any original-cover endpoint moment or harmonic-arrival bound. In particular exclusion on the reference sheet does not imply global exclusion on the original cover, and this diagnostic is not a physical common-zero counterexample or a proof of fixed-plane-wave uniqueness.

## proof
We prove one diagnostic for the exact complete source. The original-surface application uses only the source interface (S) with its unchanged normalizations in predecessor fact_id 0e9e4b0317bb0e20. Neither its conditional endpoint estimates nor any other native fact is used. All asymptotic estimates below hold with k, the complete Gamma, q and a0 fixed.

1. The special-function identities and estimates used.

The power-series identity for the order-zero Bessel function of the second kind is

  Y_0(v)=(2/pi)(Log(v/2)+gamma_E)J_0(v)
          +(2/pi)sum_(m>=1)(-1)^(m+1)h_m(v^2/4)^m/(m!)^2.

Here J_0(v)=sum_(m>=0)(-1)^m(v^2/4)^m/(m!)^2, and Log v is a specified continuous logarithm on the punctured plane's logarithmic cover. This is NIST DLMF, section 10.8, equation 10.8.E2; the continuation is also consistent with DLMF 10.11, equation 10.11.E4, and H_0^(1)=J_0+iY_0, H_0^(2)=J_0-iY_0. In particular, the formula specifies the logarithmic coefficient, rather than suppressing it by a branch convention.

We also use the following uniform relative estimates: for every fixed real order nu and 0<epsilon<pi/2,

  H_nu^(1)(ku)=sqrt(2/(pi k))u^(-1/2)
       exp(i(ku-pi nu/2-pi/4))(1+O_(nu,epsilon)(|u|^(-1))),
  H_nu^(2)(ku)=sqrt(2/(pi k))u^(-1/2)
       exp(-i(ku-pi nu/2-pi/4))(1+O_(nu,epsilon)(|u|^(-1)))

as |u| tends to infinity in |arg u|<=pi/2-epsilon. The powers use the same sectorial logarithm. Each error is relative to its own displayed exponential, also where that exponential is small.

For precise provenance and applicability, the external result used to obtain this assertion is Gergő Nemes, Error bounds for the large-argument asymptotic expansions of the Hankel and Bessel functions, paper_id/arXiv 1606.07961v2, Theorem 1.5 (equation (1.26)), Appendix A (A.1)--(A.2), and Proposition B.1. The exact part of Theorem 1.5 we use says that for an integer N>=0 and real nu with |nu|<N+1/2, the remainder in

  K_nu(v)=sqrt(pi/(2v))exp(-v)
       [sum_(ell=0)^(N-1)a_ell(nu)v^(-ell)+R_N^K(v,nu)]

satisfies

  |R_N^K(v,nu)|<=|a_N(nu)||v|^(-N)
       sup_(s>=1)|Lambda_(N+max(0,1/2-|nu|))(2vs)|,
       |arg v|<3pi/2.

Here K_nu is the modified Bessel function, a_0(nu)=1, a_ell(nu)=product_(j=1)^ell[4nu^2-(2j-1)^2]/(ell!8^ell), and Lambda_p(v)=v^p exp(v)Gamma(1-p,v), with compatible continuation of the incomplete gamma function and the power. The part of Proposition B.1 used is, for real p>0,

  |Lambda_p(v)|<=1                    if |arg v|<=pi/2,
  |Lambda_p(v)|<=|csc(arg v)|          if pi/2<|arg v|<pi.

The integral Lambda_p(v)=Gamma(p)^(-1) int_0^infinity t^(p-1)exp(-t)/(1+t/v) dt, valid when |arg v|<pi, explains the sector bound: for t>=0, the denominator has modulus at least 1 in the first sector and at least |sin(arg v)| in the second. Theorem 1.5 bounds the K remainder by the supremum of precisely this terminant; it is a relative remainder inside the bracket, not an absolute error on K.

Appendix A gives the connections H_nu^(1)(ku)=(2/(pi i))exp(-pi i nu/2)K_nu(-iku) and H_nu^(2)(ku)=-(2/(pi i))exp(pi i nu/2)K_nu(iku) on sectors containing ours, with consistent powers. Both arguments +/-iku remain at least epsilon away from the negative real axis when |arg u|<=pi/2-epsilon. For nu=0, choose N=1, so a_1(0)=-1/8 and the terminant order is 3/2. The estimates just stated give the required relative O(1/|u|) errors and the phase factors. For any fixed integer order needed later, take a fixed larger integer N>|nu|; the finite sum differs from 1 by O(1/|u|), and the remainder has the stated smaller bound. Thus no large-order uniformity is being asserted or used.

DLMF 10.17.E5--E7 corroborate the Hankel phases and sectors. The historically corrected equation 10.17.E14 is not being used as an unqualified bound or outside its corrected scope. Every relative error bound used here follows from the explicit Nemes theorem above in the closed sector |arg u|<=pi/2-epsilon; no estimate is extended to a Stokes boundary by this citation. The locally retained 1606.07961v2 paper and its surrounding definitions/proofs were read in the preceding round and its stated parts checked again for this submission; the earlier Matlas search grounded Theorem 1.5. No new version or correction claim is required for this argument.

2. Identification of the exact sheet and full source factors.

For h in K the positive numbers min_K|h| and max_K|h| bound h and 1/h. Compactness of Gamma bounds b. For sufficiently large |r|, independently of n, both |b/(rh)| and |conjugate(b)h/r| are less than 1/2 for every a in Gamma. Also z and w lie in the corresponding exteriors. The normalized source logarithms are then exactly

  l_a(z)=Log(1-b/(rh)),  l_a^*(w)=Log(1-conjugate(b)h/r).

They agree with the normalized logarithms on the exterior because they agree near infinity. By the definition of xi_a,

  xi_a^2=r^2-2r b_h(a)+|b|^2,
  2Log xi_a=2Log r+l_a(z)+l_a^*(w).

The condition exp R=r^2 forces R-2Log r to be 2pi i times a unique integer n at each point. Therefore

  R+l_a+l_a^*=2Log xi_a+2pi i n.

Substitute v=k xi_a into the Y_0 series. Since J(xi_a^2)=J_0(k xi_a), it gives exactly

  E(xi_a^2)-J(xi_a^2)(2Log xi_a)/(4pi)=(i/4)H_0^(1)(k xi_a),
  E^c(xi_a^2)-J(xi_a^2)(2Log xi_a)/(4pi)=(-i/4)H_0^(2)(k xi_a).

Adding 2pi i n to the logarithm subtracts (in/2)J_0(k xi_a) in BOTH kernels. Using 2J_0=H_0^(1)+H_0^(2), the first becomes (i/4)[(1-n)H_0^(1)-nH_0^(2)] and the second becomes (-i/4)[nH_0^(1)+(n+1)H_0^(2)]. Integration against q and conjugate(q) proves the exact identities Q^+=P_n, Q^-=M_n. These steps keep every complete-wall term and do not divide by a source amplitude that might vanish.

On the original S of predecessor fact_id 0e9e4b0317bb0e20, the stipulated source interface (S) uses precisely these Q^+,Q^-,q and canonical R. Its equations consequently become p=P_n, p^(-1)=M_n with the actual integer just obtained. The integer is locally constant on a connected patch with these fixed reference logarithms; nothing here makes it constant throughout arbitrary continuation paths or permits resetting it to zero.

3. Uniformity of the product expansion, including all integers.

Taylor expansion of the square root at 1, on a fixed disk inside its domain of analyticity, gives uniformly in a in Gamma and h in K

  xi_a=r-b_h(a)+O_K(1/r).

Thus xi_a has argument in |arg xi_a|<=pi/2-delta/2 for all sufficiently large r in the stated sector, and xi_a^(-1/2)=r^(-1/2)(1+O_K(1/r)). The preceding relative Hankel estimates imply

  int_Gamma H_0^(1)(k xi_a)q ds
     =c r^(-1/2)exp(i tau)[A(h)+epsilon_A(r,h)],
  int_Gamma H_0^(2)(k xi_a)q ds
     =c r^(-1/2)exp(-i tau)[B(h)+epsilon_B(r,h)],
  int_Gamma H_0^(1)(k xi_a)conjugate(q) ds
     =c r^(-1/2)exp(i tau)[C(h)+epsilon_C(r,h)],
  int_Gamma H_0^(2)(k xi_a)conjugate(q) ds
     =c r^(-1/2)exp(-i tau)[Dhat(h)+epsilon_D(r,h)],

where c=sqrt(2/(pi k)) and each |epsilon_*|<=C/|r|, with C independent of n. Indeed exp(+/-ik xi_a)=exp(+/-ikr)exp(-/+ik b_h(a))(1+O(1/|r|)); all remaining finite-source factors are uniformly bounded. Integrating the absolute error against |q| proves the bounds even if one of A,B,C,Dhat vanishes. Differentiation under these compact integrals shows that the amplitudes are holomorphic in h and that the source factors are holomorphic in r on neighborhoods of the closed regions being used.

Substituting these four formulas into the definitions of P_n,M_n gives the coefficients in (1): the four products have coefficients (1-n)n, (1-n)(n+1), -n^2, and -n(n+1), respectively. Their common prefactor is c^2/(16r)=1/(8pi k r). Any term with at least one epsilon has modulus at most a constant times

  (1+|n|)^2 |r|^(-2) max(1,|exp(2i tau)|,|exp(-2i tau)|)
   =(1+|n|)^2 |r|^(-2) exp(2k|Im r|).

All constants, including the threshold radius, can be chosen independently of n because n appears only in these linear factors. At n=0 the exact product has only the outgoing/incoming factor; its exponentials cancel before errors are estimated. Its remainder is therefore O(|r|^(-2)), with no exponential loss.

The amplitudes are bounded on K, so |P_0M_0|<=C/|r| and eventual exclusion follows. The general expansion, after enlarging the constant for |r|>=R0, gives

  |P_nM_n|<=C(1+|n|)^2 exp(2k|Im r|)/|r|.

At a product root the left side is one, yielding the stated square-root inequality. This proves (1).

4. Nonvanishing directions for the unchanged physical source.

We justify this part with the actual exterior field, not an arbitrary nonzero trial density. Green's second identity gives its complete-wall representation

  s(x)=-int_Gamma Phi_k(x-a)q(a) ds,
  Phi_k(x-a)=(i/4)H_0^(1)(k|x-a|),  x in G.

For the sign and completeness, apply that identity to s and Phi_k(x-.) between Gamma and a large enclosing circle, deleting a small disk about x. Phi_k satisfies (Delta+k^2)Phi_k=-delta_x. The inner boundary of the exterior has normal -nu, and the resulting exterior representation is int_Gamma [s(a)partial_nu Phi_k(x-a)-Phi_k(x-a)partial_nu s(a)]ds. The outer-circle term tends to zero: the outgoing radial asymptotics give fields O(R^(-1/2)) and the Sommerfeld remainders o(R^(-1/2)), so the antisymmetric flux integral is o(1). This also follows by Fourier separation on that circle. Substituting s=-p and partial_nu s=q-partial_nu p leaves -int_Gamma Phi_k q plus int_Gamma [Phi_k partial_nu p-p partial_nu Phi_k]. The last integral is zero by Green's identity inside D, where both p and Phi_k(x-.) solve the homogeneous Helmholtz equation and x is outside. This derives the displayed sign and retains the entire Gamma.

The order-zero asymptotic, uniformly for real unit theta, then gives in the stated physical normalization

  F(theta)=lim_(R->infinity)sqrt(R)exp(-ikR)s(R theta)
          =-c_k exp(-ik theta.a0)A(h_theta),
  c_k=exp(i pi/4)/sqrt(8pi k),  h_theta=theta_1+i theta_2.

The convergence is uniform in theta by compactness of the source. If A(h_theta) vanished for every real direction, this far field would vanish identically. Here is the radiation uniqueness argument needed for that implication. Outside an enclosing circle, let s_m(R) be the mth angular Fourier coefficient of s, for each fixed integer m. The Helmholtz equation gives

  s_m''+R^(-1)s_m'+(k^2-m^2/R^2)s_m=0.

Its two independent Hankel solutions have order |m|. The outgoing Sommerfeld condition eliminates the H_|m|^(2) coefficient: its derivative minus ik times itself has a nonzero leading incoming term of size R^(-1/2), whereas the H_|m|^(1) term has remainder O(R^(-3/2)). These derivative estimates follow from the recurrence 2(H_l^(j))'=H_(l-1)^(j)-H_(l+1)^(j) and the fixed-order estimates in step 1, so no differentiation of an uncontrolled remainder is used. Thus s_m(R)=a_m H_|m|^(1)(kR). Taking the mth Fourier coefficient of the uniform far-field limit gives

  F_m=a_m sqrt(2/(pi k))exp(-i(pi|m|/2+pi/4)).

This nonzero multiplier implies a_m=0 for every m when F=0. Fourier completeness gives s=0 outside that circle. The integral representation shows that s is real analytic on G, since its kernel is real analytic off the compact source and admits uniformly convergent local expansions there. Connectedness of G and analytic continuation then give s=0 throughout G. Its continuous boundary trace would imply p=0 on Gamma, contradicting |p|=1 there. Thus A(h_theta) is not identically zero.

On the real unit circle b_(h_theta)(a)=theta.(a-a0) is real. Direct conjugation and reversal of theta give

  C(h_theta)=conjugate(B(h_theta)),
  Dhat(h_theta)=conjugate(A(h_theta)),
  B(h_theta)=A(h_(-theta)).

The function beta -> A(exp(i beta)) extends holomorphically to a neighborhood of the real axis (indeed to all complex beta) by its compact source integral. Since it is nonzero identically, it has only finitely many zeros on one compact real period: otherwise an accumulation point would give the holomorphic identity theorem. The same holds for B. Excluding their two finite zero sets and the two directions perpendicular to d produces the single theta required in (2). This argument uses only observations of the fixed original field, not any additional scattering datum or modified incident field.

5. Exact scalar product roots and their simplicity.

Fix that theta and a positive integer n. We suppress h_theta. Consider a logarithmic corridor

  Re r -> +infinity,  |Im r-log(Re r)/(2k)|<=T,

where the fixed width T is chosen large enough for the centers below and fixed small neighborhoods of them. This corridor eventually lies in any of our fixed sectors. Along it exp(2k Im r)=O(|r|). With C=conjugate(B_theta), Dhat=conjugate(A_theta) and exp(-2i tau)=i exp(-2ikr), the expansion in (1) gives the exact decomposition

  P_n(r)M_n(r)-1=c_n exp(-2ikr)/r-1+E(r),
  |E(r)|<=C_n/|r|.

The incoming/incoming term is the displayed leading term. Each mixed term is O(1/|r|), the outgoing/outgoing term is O(1/|r|^2), and the full error is O(1/|r|) because exp(2k Im r)=O(|r|). The function E is holomorphic on the relevant open neighborhoods.

Choose log c_n=log|c_n|+i phi_n, and define

  u_j=t_j+(i/(2k))(log t_j-log c_n),
  T_j(r)=t_j+(i/(2k))(Log r-log c_n).

For a fixed sufficiently large L_n, T_j maps the closed disk |r-u_j|<=L_n log(t_j)/t_j into itself when j is large. To see this quantitatively, |u_j-t_j|=O_n(log t_j), and throughout that disk |r-t_j|<=C_n' log t_j. The convergent logarithm expansion at t_j gives |Log r-log t_j|<=2C_n' log(t_j)/t_j for large j. Since T_j(r)-u_j=(i/(2k))(Log r-log t_j), choosing L_n larger than the resulting fixed bound proves the mapping assertion. Also |T_j'(r)|=1/(2k|r|)<1/2 there. Integration of the derivative along a segment in the convex disk makes T_j a contraction. Its iterates converge geometrically within the closed disk, proving a unique fixed point rho_j. It satisfies

  rho_j=u_j+O_n(log j/j),
  c_n exp(-2ik rho_j)/rho_j=1.

The last identity follows by multiplying its fixed-point equation by -2ik and using -2ik t_j=-2pi i j before exponentiating. No approximate root is substituted for an exact one.

Let f(r)=c_n exp(-2ikr)/r-1. Then f(rho_j)=0 and f'(rho_j)=-2ik-1/rho_j. On a fixed small disk about rho_j, f'' is bounded uniformly in j: indeed f(r)+1=(rho_j/r)exp(-2ik(r-rho_j)) there. Taylor's formula on a disk of radius L/|rho_j|, for any fixed L, implies for all sufficiently large j

  |f(r)|>=k L/|rho_j|  when |r-rho_j|=L/|rho_j|.

It also shows by comparison with the nonzero linear term f'(rho_j)(r-rho_j) that f has exactly one zero in that disk, counting multiplicity. The disk and its boundary lie in the chosen corridor for large j. There |E(r)|<=2C_n/|rho_j|. Fix L>2C_n/k. Rouche's theorem applied on that boundary gives exactly one zero r_j^(n) of P_nM_n-1 in the disk, counting multiplicity. It is therefore simple and

  r_j^(n)=rho_j+O_n(1/j)=u_j+O_n(log j/j).

This is the asserted expansion. The centers have real spacings tending to pi/k while the radii tend to zero, so the disks, hence the roots, are distinct for all large j.

6. Failure of the individual original plane equations.

The preceding expansion implies

  exp(2k Im r_j^(n))/|r_j^(n)| --> 1/|c_n|,
  Im r_j^(n) --> +infinity.

At these roots the incoming part of P_n dominates. In detail, the four integral expansions in step 3 give

  P_n(r_j)=(-in/4)c r_j^(-1/2)exp(-i tau_j)
                [B_theta+O_n(1/|r_j|)],
  tau_j=kr_j-pi/4.

The outgoing term divided by the incoming prefactor has modulus O_n(exp(-2k Im r_j))=O_n(1/|r_j|); division by B_theta is legitimate since this chosen amplitude is nonzero. Taking squared moduli yields

  |P_n(r_j)|^2 --> [n^2/(8pi k)]|B_theta|^2/|c_n|
                 =n|B_theta|/[(n+1)|A_theta|],

a finite positive limit. On this ray the ORIGINAL plane is exactly

  p(z_j,w_j)=exp(ik d.a0)exp(ik(d.theta)r_j),

so its modulus is exp(-k(d.theta)Im r_j). It tends to zero or infinity because d.theta!=0. It cannot equal P_n for large j. Since P_nM_n=1 exactly and neither source factor is zero, equality p^(-1)=M_n would imply p=P_n; hence the second equality fails as well.

For real theta the polynomial xi_a(r,h_theta)^2=r^2-2r theta.(a-a0)+|a-a0|^2 has real coefficients, and its branch xi_a~r commutes with conjugation. The Hankel identity conjugate(H_0^(1)(v))=H_0^(2)(conjugate(v)) on our branches follows from the real coefficients of J_0 and the specified Y_0 series. Substituting into the complete integrals proves

  P_(-n)(conjugate(r),h_theta)=conjugate(M_n(r,h_theta)),
  M_(-n)(conjugate(r),h_theta)=conjugate(P_n(r,h_theta)).

Thus the conjugate positive-sheet roots are negative-sheet product roots and remain simple. Their first source factor has modulus tending to the reciprocal of the positive finite limit for |P_n|, while the original plane modulus tends to zero or infinity with the reversed sign of Im r. The same product-one implication proves failure of both individual equations. This completes (2).

7. Scope of the conditional application.

Step 2 proves (3) at every admissible ambient triple (z,w,R), hence at actual points of the original canonical lift when the stipulated source interface holds. At the explicit product roots, the triples with the prescribed R_j fail that interface's two individual equations by step 6. A scalar product root therefore cannot be substituted for an original common-zero point with that R. The argument supplies no identification of such a triple with the selected S, no replacement of its canonical R, and no transport of harmonic arrival measure.

The mechanism obstructing the proposed scalar-product exclusion is exact: on a nonzero sheet, the correction -in J_0/2 enters BOTH full source kernels and retains matching Hankel phases. The estimates at n=0 cancel opposite phases, whereas the exact nonzero-sheet product roots show that the same exclusion is false for the scalar weakening. Keeping both individual equations could impose additional restrictions; none is proved here beyond those explicitly stated. In particular the conditional original-cover moment results of predecessor 0e9e4b0317bb0e20 acquire no new hypothesis verification from this diagnostic. No physical counterexample or uniqueness theorem follows.

## intuition
The complete logarithmic kernel changes by -in J_0/2 in both source equations. Only n=0 has pure opposite Hankel phases. On every fixed nonzero sheet the same actual source has exact product-one roots in a logarithmic corridor, while the original unit plane and individual source factors have incompatible moduli. This diagnoses the scalar-product weakening without constructing original common zeros or paying an original-cover moment.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证、human-closed物理构造限制与共享计算限额不变。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal、不重开物理反例构造仍有效；原不增加角色限制已由12:02UTC新指令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc "sed -n '1,190p' ../fact_graph/facts/f783607d295976c1.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: f783607d295976c1
problem_id: sff2d-connected
author: max2
predecessors: [0e9e4b0317bb0e20]
glossary_introduces: {}
external_refs: [{"key": "Nemes2017-Hankel", "authors": ["Gergő Nemes"], "title": "Error bounds for the large-argument asymptotic expansions of the Hankel and Bessel functions", "arxiv": "1606.07961v2", "year": 2017, "cited_for": "Relative fixed-order Hankel asymptotics uniformly on |arg u|<=pi/2-epsilon, obtained from the K remainder and basic terminant bound; Theorem 1.5 grounded by the prior Matlas search and exact paper text read.", "paper_id": "1606.07961", "theorem_id": "Theorem 1.5; Appendix A (A.1)-(A.2); Proposition B.1"}, {"key": "NIST-DLMF-Bessel", "authors": ["NIST"], "title": "NIST Digital Library of Mathematical Functions, Chapter 10: Bessel Functions", "year": 2010, "cited_for": "Exact Y_0 logarithmic series, Hankel continuation and phase conventions; 10.17.E5-E7 corroborate the phases, while no unrestricted use of the historically corrected 10.17.E14 is made. All quantitative relative remainder bounds used in the proof come from Nemes in the explicitly stated closed sector.", "theorem_id": "10.8.E2; sections 10.11 and 10.17", "url": "https://dlmf.nist.gov/10.8.E2"}]
---

## statement
Let k>0 and alpha be real, and put d=(cos alpha,sin alpha). Identify R^2 with C. Let D be a nonempty bounded connected open subset of R^2 with connected complete C-infinity embedded one-sided boundary Gamma and connected exterior G=R^2\closure(D). Let U(x)=exp(ik d.x)+s(x) be its actual sound-soft total field: (Delta+k^2)U=0 in G, U=0 on the complete Gamma, and s satisfies the outgoing two-dimensional Sommerfeld condition. Set q=partial_nu U on Gamma, where nu points from D into G. The smooth complex density q is fixed throughout, and every integral below is over the COMPLETE Gamma with positive arclength ds. No density or incident coefficient is varied. Fix a0 in D. Write G^*={conjugate(z):z in G}, lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha), and p(z,w)=exp(lambda z+eta w) for independent variables z,w.

Write H_0^(1) and H_0^(2) for the outgoing and incoming Hankel functions. Let K be any nonempty compact subset of C\{0} and 0<delta<pi/2. For h in K and r satisfying |arg r|<=pi/2-delta and sufficiently large |r|, use the principal Log r and put

  z=a0+r h,  w=conjugate(a0)+r/h,
  b=a-a0,  b_h(a)=(b/h+conjugate(b)h)/2,
  xi_a(r,h)=r exp{[Log(1-b/(rh))+Log(1-conjugate(b)h/r)]/2}.

The two logarithms tending to zero are given by their convergent power series. Thus xi_a^2=(z-a)(w-conjugate(a)), xi_a/r tends uniformly to 1, and the Hankel branches and xi_a^(-1/2) are determined by continuation from the positive r axis with Log xi_a=Log r+[Log(1-b/(rh))+Log(1-conjugate(b)h/r)]/2. Define, for every integer n,

  P_n(r,h)=(i/4) int_Gamma [(1-n)H_0^(1)(k xi_a)-n H_0^(2)(k xi_a)]q(a) ds,
  M_n(r,h)=(-i/4) int_Gamma [n H_0^(1)(k xi_a)+(n+1)H_0^(2)(k xi_a)]conjugate(q(a)) ds.

Define holomorphic functions on C\{0} by

  A(h)=int_Gamma exp(-ik b_h(a))q(a) ds,
  B(h)=int_Gamma exp(+ik b_h(a))q(a) ds,
  C(h)=int_Gamma exp(-ik b_h(a))conjugate(q(a)) ds,
  Dhat(h)=int_Gamma exp(+ik b_h(a))conjugate(q(a)) ds,

and put tau=kr-pi/4.

The following paired-source diagnostic holds.

(1) There are constants R0,C0>0, depending on the fixed physical data, K and delta but NOT on n, such that for all h in K, all r in the stated sector with |r|>=R0, and all n in Z,

  P_n M_n = [n(1-n)exp(2i tau)A C+(1-n^2)A Dhat-n^2 B C
               -n(n+1)exp(-2i tau)B Dhat]/(8pi k r)+E_n(r,h),

  |E_n(r,h)|<=C0(1+|n|)^2 exp(2k|Im r|)/|r|^2.

At n=0 there is the stronger uniform estimate

  P_0(r,h)M_0(r,h)=A(h)Dhat(h)/(8pi k r)+O_(K,delta)(|r|^(-2)).

In particular P_0 M_0 cannot equal 1 once |r| exceeds a constant depending only on the indicated fixed data. At any point in the stated region satisfying P_n M_n=1 one has

  sqrt(|r|)<=C1(1+|n|)exp(k|Im r|),

with C1 independent of n.

(2) There exists a single real unit vector theta=(cos beta,sin beta), represented by h_theta=exp(i beta), such that d.theta!=0 and A_theta:=A(h_theta), B_theta:=B(h_theta) are both nonzero. Fix such a theta. For every fixed positive integer n put

  c_n=-i n(n+1)B_theta conjugate(A_theta)/(8pi k),
  t_j=pi j/k  (j a positive integer),

and choose any real phi_n with c_n=|c_n|exp(i phi_n). For all sufficiently large integers j the exact scalar equation

  P_n(r,h_theta)M_n(r,h_theta)=1

has distinct simple roots r_j^(n) with

  r_j^(n)=t_j+phi_n/(2k)+(i/(2k))log(t_j/|c_n|)+O_n(log j/j).

Here the constants may depend on the fixed physical data, theta, n and the chosen phi_n. The roots eventually lie in every fixed sector |arg r|<=pi/2-delta with 0<delta<pi/2. They satisfy

  |P_n(r_j^(n),h_theta)|^2 --> n|B_theta|/[(n+1)|A_theta|] in (0,infinity).

For z_j=a0+r_j^(n)h_theta and w_j=conjugate(a0)+r_j^(n)/h_theta, the modulus of p(z_j,w_j) tends to 0 if d.theta>0 and to infinity if d.theta<0. Consequently, for every sufficiently large j, BOTH equalities

  p(z_j,w_j)=P_n(r_j^(n),h_theta),
  p(z_j,w_j)^(-1)=M_n(r_j^(n),h_theta)

fail. For every negative integer sheet -n, with n>0, the conjugate radii conjugate(r_j^(n)) are distinct simple product roots, and both individual equalities with P_(-n),M_(-n) fail there as well. Thus every fixed nonzero integer sheet has infinitely many exact product roots for the SAME actual q that fail the two individual source equations on that prescribed sheet.

(3) The exact interpretation of the integer in the original source interface is as follows. For a in Gamma let l_a(z) be the holomorphic logarithm of (z-a)/(z-a0) on G normalized to tend to zero at infinity, and let l_a^*(w)=conjugate(l_a(conjugate(w))). Define h_m=sum_(ell=1)^m 1/ell for m>=1, Euler's constant gamma_E, and the entire functions

  J(t)=sum_(m>=0)(-k^2 t/4)^m/(m!)^2,
  E(t)=[i/4-(log(k/2)+gamma_E)/(2pi)]J(t)
       -(1/(2pi))sum_(m>=1)(-1)^(m+1)h_m(k^2t/4)^m/(m!)^2,
  E^c(t)=E(t)-(i/2)J(t).

For t_a=(z-a)(w-conjugate(a)) and any R with exp R=(z-a0)(w-conjugate(a0)), define the complete source factors

  Q^+(z,w,R)=int_Gamma [E(t_a)-J(t_a)(R+l_a(z)+l_a^*(w))/(4pi)]q(a) ds,
  Q^-(z,w,R)=int_Gamma [E^c(t_a)-J(t_a)(R+l_a(z)+l_a^*(w))/(4pi)]conjugate(q(a)) ds.

Whenever z,w are as in (1), the integer n=(R-2Log r)/(2pi i) belongs to Z and one has EXACTLY

  Q^+(z,w,R)=P_n(r,h),   Q^-(z,w,R)=M_n(r,h).

In particular this applies conditionally in the original setting and source interface (S) of fact_id 0e9e4b0317bb0e20. For clarity, that setting starts with a hypothetical strictly nested admissible pair having identical complete complex far fields for the fixed coefficient-one plane wave. Its fixed selected surface S is the connected normalization of the reduced irreducible determinant component selected by a physical outer-wall common-zero germ. Its holomorphic coordinates z,w take values in G x G^*, and its canonical holomorphic logarithm R satisfies exp R=(z-a0)(w-conjugate(a0)), agrees with log|z-a0|^2 on that physical germ, and satisfies p=Q^+, p^(-1)=Q^- everywhere on S. These source-interface conditions are explicit hypotheses here, as they are in that predecessor; existence of the interface is not proved here. This surface, its canonical R, and any given original universal covering are retained, without reselection. At an actual point in the region of (1), its ACTUAL R fixes n, and its individual equations are exactly p=P_n and p^(-1)=M_n. Thus reference-sheet exclusion from (1) applies to such original points only when this actual n is zero.

The product roots of (2), with the prescribed value R_j=2Log r_j+2pi i n (and the corresponding negative-sheet value), fail both equations p=Q^+, p^(-1)=Q^-; they therefore cannot represent points of that canonical lift with those prescribed R-values. They are ambient tests of the scalar product weakening. They are NOT asserted to lie on the selected S or to carry its canonical R. No assertion is made that a coordinate pair cannot occur on another sheet. No new obstacle, source, incidence or equal-data physical pair is constructed. The estimates do not establish compactness of h, boundedness of n, or any original-cover endpoint moment or harmonic-arrival bound. In particular exclusion on the reference sheet does not imply global exclusion on the original cover, and this diagnostic is not a physical common-zero counterexample or a proof of fixed-plane-wave uniqueness.

## proof
We prove one diagnostic for the exact complete source. The original-surface application uses only the source interface (S) with its unchanged normalizations in predecessor fact_id 0e9e4b0317bb0e20. Neither its conditional endpoint estimates nor any other native fact is used. All asymptotic estimates below hold with k, the complete Gamma, q and a0 fixed.

1. The special-function identities and estimates used.

The power-series identity for the order-zero Bessel function of the second kind is

  Y_0(v)=(2/pi)(Log(v/2)+gamma_E)J_0(v)
          +(2/pi)sum_(m>=1)(-1)^(m+1)h_m(v^2/4)^m/(m!)^2.

Here J_0(v)=sum_(m>=0)(-1)^m(v^2/4)^m/(m!)^2, and Log v is a specified continuous logarithm on the punctured plane's logarithmic cover. This is NIST DLMF, section 10.8, equation 10.8.E2; the continuation is also consistent with DLMF 10.11, equation 10.11.E4, and H_0^(1)=J_0+iY_0, H_0^(2)=J_0-iY_0. In particular, the formula specifies the logarithmic coefficient, rather than suppressing it by a branch convention.

We also use the following uniform relative estimates: for every fixed real order nu and 0<epsilon<pi/2,

  H_nu^(1)(ku)=sqrt(2/(pi k))u^(-1/2)
       exp(i(ku-pi nu/2-pi/4))(1+O_(nu,epsilon)(|u|^(-1))),
  H_nu^(2)(ku)=sqrt(2/(pi k))u^(-1/2)
       exp(-i(ku-pi nu/2-pi/4))(1+O_(nu,epsilon)(|u|^(-1)))

as |u| tends to infinity in |arg u|<=pi/2-epsilon. The powers use the same sectorial logarithm. Each error is relative to its own displayed exponential, also where that exponential is small.

For precise provenance and applicability, the external result used to obtain this assertion is Gergő Nemes, Error bounds for the large-argument asymptotic expansions of the Hankel and Bessel functions, paper_id/arXiv 1606.07961v2, Theorem 1.5 (equation (1.26)), Appendix A (A.1)--(A.2), and Proposition B.1. The exact part of Theorem 1.5 we use says that for an integer N>=0 and real nu with |nu|<N+1/2, the remainder in

  K_nu(v)=sqrt(pi/(2v))exp(-v)
       [sum_(ell=0)^(N-1)a_ell(nu)v^(-ell)+R_N^K(v,nu)]

satisfies

  |R_N^K(v,nu)|<=|a_N(nu)||v|^(-N)
       sup_(s>=1)|Lambda_(N+max(0,1/2-|nu|))(2vs)|,
       |arg v|<3pi/2.

Here K_nu is the modified Bessel function, a_0(nu)=1, a_ell(nu)=product_(j=1)^ell[4nu^2-(2j-1)^2]/(ell!8^ell), and Lambda_p(v)=v^p exp(v)Gamma(1-p,v), with compatible continuation of the incomplete gamma function and the power. The part of Proposition B.1 used is, for real p>0,

  |Lambda_p(v)|<=1                    if |arg v|<=pi/2,
  |Lambda_p(v)|<=|csc(arg v)|          if pi/2<|arg v|<pi.

The integral Lambda_p(v)=Gamma(p)^(-1) int_0^infinity t^(p-1)exp(-t)/(1+t/v) dt, valid when |arg v|<pi, explains the sector bound: for t>=0, the denominator has modulus at least 1 in the first sector and at least |sin(arg v)| in the second. Theorem 1.5 bounds the K remainder by the supremum of precisely this terminant; it is a relative remainder inside the bracket, not an absolute error on K.

Appendix A gives the connections H_nu^(1)(ku)=(2/(pi i))exp(-pi i nu/2)K_nu(-iku) and H_nu^(2)(ku)=-(2/(pi i))exp(pi i nu/2)K_nu(iku) on sectors containing ours, with consistent powers. Both arguments +/-iku remain at least epsilon away from the negative real axis when |arg u|<=pi/2-epsilon. For nu=0, choose N=1, so a_1(0)=-1/8 and the terminant order is 3/2. The estimates just stated give the required relative O(1/|u|) errors and the phase factors. For any fixed integer order needed later, take a fixed larger integer N>|nu|; the finite sum differs from 1 by O(1/|u|), and the remainder has the stated smaller bound. Thus no large-order uniformity is being asserted or used.

DLMF 10.17.E5--E7 corroborate the Hankel phases and sectors. The historically corrected equation 10.17.E14 is not being used as an unqualified bound or outside its corrected scope. Every relative error bound used here follows from the explicit Nemes theorem above in the closed sector |arg u|<=pi/2-epsilon; no estimate is extended to a Stokes boundary by this citation. The locally retained 1606.07961v2 paper and its surrounding definitions/proofs were read in the preceding round and its stated parts checked again for this submission; the earlier Matlas search grounded Theorem 1.5. No new version or correction claim is required for this argument.

2. Identification of the exact sheet and full source factors.

For h in K the positive numbers min_K|h| and max_K|h| bound h and 1/h. Compactness of Gamma bounds b. For sufficiently large |r|, independently of n, both |b/(rh)| and |conjugate(b)h/r| are less than 1/2 for every a in Gamma. Also z and w lie in the corresponding exteriors. The normalized source logarithms are then exactly

  l_a(z)=Log(1-b/(rh)),  l_a^*(w)=Log(1-conjugate(b)h/r).

They agree with the normalized logarithms on the exterior because they agree near infinity. By the definition of xi_a,

  xi_a^2=r^2-2r b_h(a)+|b|^2,
  2Log xi_a=2Log r+l_a(z)+l_a^*(w).

The condition exp R=r^2 forces R-2Log r to be 2pi i times a unique integer n at each point. Therefore

  R+l_a+l_a^*=2Log xi_a+2pi i n.

Substitute v=k xi_a into the Y_0 series. Since J(xi_a^2)=J_0(k xi_a), it gives exactly

  E(xi_a^2)-J(xi_a^2)(2Log xi_a)/(4pi)=(i/4)H_0^(1)(k xi_a),
  E^c(xi_a^2)-J(xi_a^2)(2Log xi_a)/(4pi)=(-i/4)H_0^(2)(k xi_a).

Adding 2pi i n to the logarithm subtracts (in/2)J_0(k xi_a) in BOTH kernels. Using 2J_0=H_0^(1)+H_0^(2), the first becomes (i/4)[(1-n)H_0^(1)-nH_0^(2)] and the second becomes (-i/4)[nH_0^(1)+(n+1)H_0^(2)]. Integration against q and conjugate(q) proves the exact identities Q^+=P_n, Q^-=M_n. These steps keep every complete-wall term and do not divide by a source amplitude that might vanish.

On the original S of predecessor fact_id 0e9e4b0317bb0e20, the stipulated source interface (S) uses precisely these Q^+,Q^-,q and canonical R. Its equations consequently become p=P_n, p^(-1)=M_n with the actual integer just obtained. The integer is locally constant on a connected patch with these fixed reference logarithms; nothing here makes it constant throughout arbitrary continuation paths or permits resetting it to zero.

3. Uniformity of the product expansion, including all integers.

Taylor expansion of the square root at 1, on a fixed disk inside its domain of analyticity, gives uniformly in a in Gamma and h in K

  xi_a=r-b_h(a)+O_K(1/r).

Thus xi_a has argument in |arg xi_a|<=pi/2-delta/2 for all sufficiently large r in the stated sector, and xi_a^(-1/2)=r^(-1/2)(1+O_K(1/r)). The preceding relative Hankel estimates imply

  int_Gamma H_0^(1)(k xi_a)q ds
     =c r^(-1/2)exp(i tau)[A(h)+epsilon_A(r,h)],
  int_Gamma H_0^(2)(k xi_a)q ds
     =c r^(-1/2)exp(-i tau)[B(h)+epsilon_B(r,h)],
  int_Gamma H_0^(1)(k xi_a)conjugate(q) ds
     =c r^(-1/2)exp(i tau)[C(h)+epsilon_C(r,h)],
  int_Gamma H_0^(2)(k xi_a)conjugate(q) ds
     =c r^(-1/2)exp(-i tau)[Dhat(h)+epsilon_D(r,h)],

where c=sqrt(2/(pi k)) and each |epsilon_*|<=C/|r|, with C independent of n. Indeed exp(+/-ik xi_a)=exp(+/-ikr)exp(-/+ik b_h(a))(1+O(1/|r|)); all remaining finite-source factors are uniformly bounded. Integrating the absolute error against |q| proves the bounds even if one of A,B,C,Dhat vanishes. Differentiation under these compact integrals shows that the amplitudes are holomorphic in h and that the source factors are holomorphic in r on neighborhoods of the closed regions being used.

Substituting these four formulas into the definitions of P_n,M_n gives the coefficients in (1): the four products have coefficients (1-n)n, (1-n)(n+1), -n^2, and -n(n+1), respectively. Their common prefactor is c^2/(16r)=1/(8pi k r). Any term with at least one epsilon has modulus at most a constant times

  (1+|n|)^2 |r|^(-2) max(1,|exp(2i tau)|,|exp(-2i tau)|)
   =(1+|n|)^2 |r|^(-2) exp(2k|Im r|).

All constants, including the threshold radius, can be chosen independently of n because n appears only in these linear factors. At n=0 the exact product has only the outgoing/incoming factor; its exponentials cancel before errors are estimated. Its remainder is therefore O(|r|^(-2)), with no exponential loss.

The amplitudes are bounded on K, so |P_0M_0|<=C/|r| and eventual exclusion follows. The general expansion, after enlarging the constant for |r|>=R0, gives


mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The two cited facts cover the uses made of them here. I’m checking the external boundary theorems and the Hankel estimates, especially the sector extension and uniformity in the sheet integer.
web search: 
web search: Poltoratskii "Boundary Behavior of Pseudocontinuable" "Lemma 1.3" Poisson mutually singular non-tangential ...
web search: 
web search: Poltoratskii finite positive mutually singular measures mu nu unit circle Poisson integrals Pmu Pnu tend non-tangentially zero nu almost everywhere Lemma 1.3 ...
web search: 
exec
/bin/bash -lc 'command -v dvi2tty dvips pdftotext curl' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
/usr/bin/dvi2tty
/usr/bin/dvips
/usr/bin/pdftotext
/usr/bin/curl

web search: 
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
exec
/bin/bash -lc 'curl -fsSL https://people.math.wisc.edu/~poltoratski/CLARK.dvi -o /tmp/pharos-20261021T151438Z_5ccff8ece207-CLARK.dvi' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 1977ms:
web search: Nemes "1606.07961" "Proposition B.4" Lambda terminants
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
exec
/bin/bash -lc 'dvi2tty -w 120 /tmp/pharos-20261021T151438Z_5ccff8ece207-CLARK.dvi' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:




                               THE  BOUNDARY  BEHAVIOR  OF

                            PSEUDOCONTINUABLE  FUNCTIONS



                                              A. G. Poltoratski~i


                                                   24/APR/1992



        Abstract.  We investigate the functions belonging to an arbitrary invariant subspace of the
        backward  shift  operator,  namely,  their  boundary  properties  relative  to  the  spectral  mea-
        sures of one-dimensional perturbations of the compression of the shift to this subspace.  As
        an application, we solve certain well-known problems about multiplication and division for
        Cauchy-Stieltjes type integrals.



                                                  Introduction

    According to a well-known theorem of D. Clark [1], each fixed closed nontrivial invariant
subspace  of  the  backward  shift  operator  on  the  Hardy  class  H2  gives  rise  to  a  specific
unitary operator identifying this invariant subspace with the L2 -space of a certain singular
measure.  In  [2]  and  [3],  A.  B.  Aleksandrov  studied  further  properties  of  such  measures
and those of the identification mapping regarded as an operator on Lp  with p #= 2.  The
main purpose of the present paper is to shed some light upon the mechanism of action of
the above operator.  Also, the paper contains some generalizations and applications of the
results pertaining to the study of Clark's operator.

    Let Hp  (0 < p < #) denote the Hardy class on the unit disk D, D def={ z # C | |z| < 1 },
i.e., Hp  is the space of all functions f  holomorphic in D for which

                                                   i Z                  j 1/p
                              ||f ||p  def= sup          |f (r#)|p dm(#)       < +#,
                                           o<r<1       T



where T is the unit circle, T def={ z # C | |z| = 1 }, and m stands for normalized Lebesgue
measure on T.  For p = +# the Hardy class Hp  consists of the functions f that are analytic
and bounded in D:

                                          ||f ||#   def=sup  |f (z)| < +#.
                                                        z#D
___________________
    1991 Mathematics Subject Classification.  Primary 30D55, Secondary 30E20, 47B37.
    Key words and phrases.  Invariant subspaces of the backward shift operator, Clark theorem, de Branges
spaces, multiplication and division for Cauchy--Stieltjes type integrals.


                                                                                               Typeset by AM  S-TEX


                                                            1
2                                             A. G. POLTORATSKI~I


    Since any Hp -function has boundary values almost everywhere on T, one can treat Hp
as a closed subspace of Lp (m) (for more details see [4] or [5]).  A function #, # # H#  , is
called inner  if |#(#)| = 1 for m-almost all # in T.  We set

                                                  #       p  fi          #
                                         Hp0  def=   f # H   fif (0) = 0   ,
                                                  #       p  fi_    p #
                                         Hp-  def=   f # L   fif # H0   .


    With each inner function # we associate the subspaces #* (Hp ), p # 1:

                                                   #       p  fi  __   p  #
                                      #* (Hp ) def=   f # H   fif # # H-    .


    Each function lying in the space #* (Hp ) is known to possess the so-called "pseudocon-
tinuation"  (see,  e.g.,  [6]).  This  is  reflected  by  the  title  of  the  paper.  Furthermore,  the
spaces #* (Hp ) are precisely the closed invariant subspaces of the backward shift operator
S* : Hp  --> Hp , (S* f )(z) = (f (z) - f (0))/z.
    By C(T) we denote the space of all continuous functions on the circle T.  The dual of
C(T) will be naturally identified with the space M (T) of all finite regular complex measures
on T.  By M+ (T) we denote the subset of M (T) consisting of the nonnegative measures.
The space L1 (m) is identified with the set of all measures in M (T) absolutely continuous
with respect to m.
    With a measure # # M (T) we associate the following functions defined on C \ T:

                                                     Z
                                          #+ (z)   =     ____1_____d#(#),
                                                     Z T 1 - z#
                                                                2
                                          P #(z)   =     1_-_|z|___2d#(#),
                                                     Z T |z - #|__

                                          Q#(z)    =     2_Im_(z#_)__2d#(#).
                                                       T  |z - #|

    In other words, #+ , P #, and Q# are the convolutions of the measure # with the Cauchy
kernel, the Poisson kernel, and the conjugate Poisson kernel, respectively.
    To each inner function # we relate the family of measures {## }##T   in M+ (T) such that



                                                 P ##  = Re   #_+_#___#.- #


    Conversely, for each singular measure # in M+ (T) there exists an inner function # such
that # = #1  for this #.  Thus, the correspondence # <-> #1  (as well as any correspondence
#  <->  ## ,  #  #  T)  provides  a  parametrization  of  the  set  of  inner  functions  by  means  of
singular measures from M+ (T).
    It is not hard to see that the measure ##  is supported on the set of points at which the
radial limits of # are equal to #.  It follows that the measures ##  are singular with respect
to Lebesgue measure, and also pairwise singular.  Besides, we have the following theorem
due to A. B. Aleksandrov.
              THE BOUNDARY BEHAVIOR OF PSEUDOCONTINUABLE FUNCTIONS              3


Theorem 1 ([2]).  The equality                      Z

                                                m =     ##  dm(#),
                                                      T
is valid, if understood in the following "weak" sense:
                                       Z          Z  `  Z        '
                                           f dm =          f d##    dm(#)
                                         T          T    T
for every f # C(T).

    As it is shown in [2], this latter relation actually holds for every nonnegative Lebesgue
measurable function f .  In particular, any such function is ## -measurable for almost all #.
    The measures ##  were introduced by_Clark_[1] who was_concerned with the completeness
of the family of functions k#  = (1 - #(#)  #(z))/(1 - # z) in the space #* (H2 ) (this question
is important, in particular, by the reason that, as a special case, it contains the classical
problem  on  the  completeness  of  collections  of  exponentials  ei#t  in  L2 ([0, 1]).   Sufficient
conditions for completeness can be derived from a well-known theorem of B. Sz.-Nagy on
biorthogonal  systems  (cf.   [8]),  provided  that  #* (H2 )  possesses  a  convenient  orthogonal
basis.   In  particular,  such  a  basis  exists  if  the  operator  Y# : #* (H2 )  --> #* (H2 ),  #  #  T,
defined by                                       ae
                                                    zf      if f # S* #,
                                          Y# f =
                                                    #k0     if f = S* #
has purely point spectrum.  In this case the eigenvectors of Y#  are precisely the functions
k#  with |#| = 1.  The operators Y#  were studied in [1], and it was shown that ## 's are the
spectral measures for these operators.
    The following theorem was also proved.

Theorem  2  ([1]).  Consider the operator U#  originally defined on the linear hull of the
functions k#  with |#| < 1 and mapping this linear hull into the space L0 (## ) of all ## -
measurable functions   (mod    0) according to the rule
                                                        ______        __
                                     (U# k# )(z) = (1 - #(#)  #)/(1 - # z).

After  an  appropriate  extension,  U#  becomes  a  unitary  operator  mapping  #* (H2 )  onto
L2 (## ).

    Let  #a  be  the  conformal  automorphism#_of  the  unit  disk  that  sends  a  to  0.  Now  the
                                         2
operator  given  by  f  #->  f . ___1-|a|__1-__a#takes  #* (Hp )  onto  (#a  O #)* (Hp );  in  the  case  p  =  2
this  operator  is  an  isometry.   Furthermore,  letting  {###}##T   be  the  family  of  measures
corresponding  to  the  inner  function  #a  O #,  we  have  ### =  __##____|##a(#)|for  #  =  #a (#).   This

observation  will  enable  us  to  confine  ourselves  to  the  case  where  #(0)  =  0.   Under  this
assumption, all the ## 's are probability measures, and the formulas become much simpler.
In  particular,  the  operator  U#*: L2 (## )  -->  #* (H2 ),  which  is  the  adjoint  of  the  unitary
operator U#  mapping #* (H2 ) onto L2 (## ), is now given by


                                     U#*f = (f_##_)+__(#= (1 - __##)(f ## )+ .
                                                        # )+
    In [3], A. B. Aleksandrov studied the behavior of the map U# : #* (Hp ) -->  Lp (## ) for
p #= 2.  His results were obtained as corollaries to the following general theorem.
4                                             A. G. POLTORATSKI~I


Theorem 3 ([3]).  Let # # M+ (T).  With this # we associate the map



                                     V# f def= (f# )+ /#+       (f # L1 (#)).


    The operator V#  is of weak type (1, 1), and it is a continuous map from Lp (#) to Lp (m)
(1 < p # 2).  Moreover, the norm of V#  can be estimated in terms of p only.

    Further properties of the map V#  will be considered in S 2.  Since for 1 < p # 2 we have
U#-1  = V##  (recall that we assume #(0) = 0), Theorem 3 implies the following statements.

Corollary 1 ([3]).  Let 1 < p # 2.  Then

                                                 # p      #     *   p
                                            U#-1  L  (## )   # #  (H  ).



Corollary 2 ([3]).  Let 2 < p # +#.  Then


                                             U# (#* (Hp )) # Lp (## ).


    In [3], A. B. Aleksandrov also showed that though U# (#* (Hp )) and Lp (## ) coincide for
p = 2 by Clark's theorem, this is no longer valid for p #= 2 except for some degenerated
cases.

Theorem 4 ([3]).  Let # be a singular measure in M+ (T), p > 2.  Suppose that V# (C(T)) #
Lp .  Then # is discrete.

Corollary  ([3]).  Let #  be an inner function and let # # T.  Suppose that U#-1 (Lp (## ))
= #* (Hp ) for some p # (1, 2) or U# (#* (Hp )) = Lp (## ) for some p # (2, +#].  Then ##  is
a discrete measure.

    Now the following question arises:  how does the operator U#  act on functions that do
not belong to the linear hull of the family {k# }##D  ?  In Clark's paper [1] it was shown that
if a function f  in #* (H2 ) extends analytically across an arc of the circle T, then we have
f = U# f  almost everywhere with respect to ##  on that arc.  In A. B. Aleksandrov's paper
[3] it was mentioned that the relation f  = U# f  also holds a.e. with respect to ##  in the
case where f # C(T) # #* (H2 ).  In S 1 of the present paper we obtain some results showing
that the relation f = U# f  remains true for the rest of the functions in #* (Hp ); moreover,
it can be understood "literally".
    In [7], D. Sarason proved that, given a probability measure # in M+ (T), the map V#  is an
isometry of the space H2 (#) (the latter is the closure in L2 (#) of the set of all polynomials
of z) onto the so-called de Branges space H(f ) (the notation is the same as in [7]), where
f = 1 - 1/#+ .  So, in a sense, the map V#  is a generalization of the operator U#*.  In S 2 we
extend the results of S 1 to the case of V# , where # is an arbitrary measure from M (T).
    Finally, in S3 we apply the results obtained in the previous sections to some old problems
concerning division and multiplication for Cauchy--Stieltjes-type integrals.
    The  author  expresses  his  deep  gratitude  to  A.  B.  Aleksandrov  for  having  posed  the
problems treated here, and also for his kind help in preparing the manuscript.
              THE BOUNDARY BEHAVIOR OF PSEUDOCONTINUABLE FUNCTIONS              5


    S1.  Convergence of functions lying in #* (Hp ) to their boundary values

    We start with some propositions showing that for p # 2 the image U# f of a function f #
#* (Hp ) under Clark's operator U#  coincides a.e. [## ] with the boundary values (introduced
in a certain way) of f  on T.

Theorem P1.1.  Suppose  that  2 # p < +#,  f  # #* (Hp ),  and  let  f  have  the  expansion
f (z) =    n#0   an zn  for z in D.  ThePfollowing statements hold.
    1) The partial sums of the series     an zn  are bounded in the Lp (## )-norm by C||f ||Hp  ,
where the constantPC depends only on p.
    2) The series     an zn  converges in Lp (## ) to the function U# f .
                                                                  P
Proof.  We  note  that  the  k-th  partial  sum  of  the  series     an zn  coincides  a.e.  [## ]  with
U# f - zk+1  U# S*k f .  This fact is obvious if f # C(T), because the map U#  takes continuous
functions  to  themselves.   But  if  f  /#  C(T),  one  can  choose  a  sequence  {fn }n#0  ,  fn  #
C(T) # #* (Hp ), for which fn  -> f  in Hp  and apply a limit argument.  By Theorem 3 and
its Corollary 2, there is a constant C0 = C0 (p) such that


                 ||zk+1  U# S*k f ||Lp (## ) = ||U# S*k f ||Lp (## ) # C0 ||S*k f ||Hp   --> 0.   #



Corollary.  Let f # #* (Hp ), p # 2, fr (z) = f (rz), 0 < r < 1.  Then
    1) fr -->  U# f  in Lp (## ) as r -> 1- .
    2) ||fr ||Lp (## ) # C||f ||Hp  , where C = C(p).

Proof.  It suffices to apply the Abel--Poisson summation method to the power series of f
and then to use Theorem 1.1.   #

Remark 1.  In A. B. Aleksandrov's paper [3] it was shown that the inclusion map of #* (Hp )
into #* (Hq ) is compact if p > q # 1.  It can be seen from the proof of Theorem 1.1 that
this statementPyields an estimate, in terms of p and # only, for the rate of convergence of
the series     an zn  = f (z) (f # #* (Hp )) and of the functions fr  in Lp (## ).

Remark  2.  The restriction p # 2 cannot be dropped in the statements of the theorem and
its corollary.  This can be seen from the following example.
    Let us take an inner function # with the following properties:
    1)  #(z)-#(1)__z-1# H2  and

    2)  #(z)-#(1)__z-1/#Hp  for every p > 2.
    Such a function can be constructed, e.g., with the help of Theorem 3.3 in [3].  In the
same paper it was pointed out that 1) implies ## ({1}) #= 0 for # = #(1), and 2) implies
that the point evaluation at 1 is a discontinuous functional on #* (Hp ) for p < 2.  Therefore,
for any p < 2 there is a function f # #* (Hp ) for which the limit


                                                       lim   f (r)
                                                      r->1-


does not exist.  So the functions fr  also do not converge as r -> 1- .  Nor does the power
series of f  converge in Lp (## ).
6                                             A. G. POLTORATSKI~I


    The above example also shows that for p < 2 the functions fr do not necessarily converge
a.e. [## ].  However, soon we shall see that they do converge for p # 2.  In order to treat
the problem of convergence almost everywhere, we have now some preparatory work to be
done.
    We say that z tends to #, # # T, nontangentially (and write z ->  #) if z tends to # from
                                                                   #
inside the region ###,


                                   #   fi            __       #                   i    # j
                       ### def=D #   z fi| arg (1 - z# )| < #   ,    where    # #   0, __2



(from now on we denote by arg   the principal branch of the argument, so its values lie in
(-#, #]).
    Let # # M (T),  f  # L1 (#).  A point #  # T will be called a Lebesgue point of f  with
respect to the measure # if


                             _1__Z        |f (#) - f (z)| d#(z) --> 0      as  h -> 0,
                             2h    I(#,h)


where I(#, h) is the subarc of T centered at # whose length is 2h.

Lemma 1.2.  Let # # M (T), f # L1 (#).  Then for |#|-almost all # # T


                                              P (f #)/P # -- - -> f (#).
                                                           z->##



Proof.  First we consider the case # # 0.  Let #  be a Lebesgue point of f  with respect to
the measure #.  We may assume f  # 0 and f (#) = 0.  Standard arguments involving the
definition of a Lebesgue point and the properties of the Poisson kernel show that in this
case                                       #           #
                                            P (f #)/P #  (r#) -- - - -> 0.
                                                               r->1-

    The passage from a radius to a sector will require some estimates similar to those that
occur in Harnack's lemma.  We apply these estimates in the same fashion as it is done in
the well-known proof of a generalized version of Fatou's theorem (see, e.g., [4, Chapter I,
Section D]). Note that for any z # D and # # T we have


                                                              2    1 + |z|
(1)                                      1_-_|z|__1#+1|z|-_|z|_|z#-_#|2_____1.- |z|



Integrating (1) with respect to an arbitrary measure from M+ (T), we obtain for an arbi-
trary nonnegative harmonic function u on D



(2)                           u(0) 1_-_|z|__1#+u|z|(z) # 1_+_|z|__1u-(|z|0)      (z # D).
              THE BOUNDARY BEHAVIOR OF PSEUDOCONTINUABLE FUNCTIONS              7


Further, let z tend to # from inside the sector ##1#, #1  # (0, #/2).  We choose #2  between
#1  and #/2.  Let z0  be a point on the radius terminating in # (z0 = r#, 0 # r < 1).  Denote
by D1  and D2  the disks centered at z0  and inscribed into ##1# and ##2#, respectively.  The
ratio # (# < 1) of the radii of D1  and D2  does not depend on z0 .  Since the restrictions of
P (f #) and P # to D2  are positive harmonic functions, it follows from (2) that for all z in
D1
                                       1+#__(P (f #))              `  1 + #  ' 2 ` P (f #)  '
               0 # (P (f #)/P #)(z) # _1-#_____________1-#_(z0 ) #    ________     _________  (z0 ).
                                         1+#  (P #)                   1 - #          P #

Letting z0  tend to #  along the radius and applying Lebesgue's theorem we come to the
desired conclusion.
    Now let # be an arbitrary measure from M (T), and let g  be a #-measurable function
such that # = g|#|.  The statement of the lemma now follows from the relation



                                      P (f #)/P # = P_(f_g|#|)__P.(|#|)P_|#|_P,(g|#|)



since |g| = 1 #= 0 a.e. [#].   #

Lemma 1.3.  Let # and #  be measures in M (T), # # #.  Then for #-almost all # # T we
have
                                               (P #/P #)(z) -- - -> 0.
                                                             z->##



Proof.  We consider the case where #  # 0 and # # 0.  Let f  be a function defined on T
such that f = 0 a.e. [#] and f = 1 a.e. [#].  Now by Lemma 1.2 we have for #-almost all #



                                   limz->P_(f_(#_+_#))___ = lim   ____P_#______= 1.
                                        # #P (# + #)        z->## P (# + #)


Consequently,

                                      zlim->P_#__ = lim   P_(#_+_#)____- 1 = 0
                                        # # P #     z->##     P #

for #-almost all #.
    The passage to the case of arbitrary # and # is similar to that in the previous proof.   #


    Consider_the space #* (Hp0) def={ f # #* (Hp ) | f (0) = 0 }.  For f # #* (Hp ) we denote the
function #f  by fe.  The map f  #-> fe is an involution on the space #* (Hp0).  In what follows
a function f  in #* (Hp ) will be called a Hermitian element if fe = f .
    Some of the proofs of the theorems below rely on the following nice property of Hermitian
elements:  if f  # #* (Hp ), p # 2, and f  = fe, then arg  U# f  =  arg#__2a.e. [## ].  In particular,
the function U1 f  is real a.e. [#1 ], and U-1  f  is purely imaginary a.e. [#-1  ].
8                                             A. G. POLTORATSKI~I


Theorem 1.4.  Let f # #* (Hp ), p # 2, # # T.  Then for ## -almost all # # T
                                                            #     #
                                              f (z) -- - ->  U# f  (#).
                                                     z->##



Proof.  Assuming that f (0) = 0, we represent f  as the sum

                                                       fe     f - fe
                                               f = f_+_____2+ ________2.


Since both f + fe and i(f - fe) are Hermitian elements, it suffices to prove the theorem in
the case of Hermitian f .
    In what follows we write f  instead of U# f  if this leads to no confusion.
    Now let f  be a Hermitian element, # = 1, and let # be such that
    (A) P (f #1 )/P #1  --> f (#) as z ->  #,
                                        #
    (B) (P (f 2#-1  )/P #1 )(z) --> 0 as z ->  #,
                                            #
    (C) (1 - #(z)) --> 0 as z ->  #.
                               #
(Lemmas  1.2,  1.3  and  the  definition  of  #1  show  that  #1 -almost  all  #'s  enjoy  the  above
properties.)
    We note that
                                                  `                      '

               P (f #1 )  = 2 Re (f #1 )+  = 2 Re    1_+_#__1(-f##-1  )+

                             `     i        j     #            #       i        j     #           # '

                          = 2   Re   1_+_#__1 -R#e  (f #-1  )+   - Im    1_+_#__1 -I#m (f #-1  )+

                             #                                  #
                          = i  P #1 Q(f #-1  ) - Q#1 P (f #-1  )  ,


because f  is a Hermitian element.  Therefore, using condition (A) we get
                                 `                                   '

(1)                             i   Q(f #-1  ) - Q#1__._P_(f_#-1__)__P #-- - -> f (#).
                                                                        1z->##


Next, by H"older's inequality we have
                                                     p  _________________________
                                     |P (f #-1  )| #    P (#-1  )|P (f 2#-1  )|  .


In view of condition (B) imposed on #, it follows that

                                               i p  _____________j     `  1 - |#|2  '
(2)                           |P (f #-1  )| = o     P #-1  P #1     = o   __________|1.- #2 |


Now we are able to estimate the second summand on the left-hand side of (1):
                                           `     i         j              '     `               '
                   Q#1__._P_(f_#-1__)__ = o   Im   1_+_#__   . |1_-_#|2__    = o   Im__(1_-_#)__  .
                          P #1                     1 - #       |1 - #2 |             |1 - #2 |
              THE BOUNDARY BEHAVIOR OF PSEUDOCONTINUABLE FUNCTIONS              9


?From  condition  (C),  imposed  on  the  point  #  at  the  beginning  of  the  proof,  we  derive
Im  (1 - #)/|1 - #2 | = O(1) as ->  #, and so (1) yields
                                 #


                                            iQ(f #-1  )(z) -- - -> f (#).
                                                            z->##


                                                                        R
Furthermore, (2) implies P (f #-1  ) = o(1).  It remains to notice that    f d#-1  = f (0) = 0,
and so


                  f (z)  = (1 + #(z)) . (f #-1  )+ (z)

                           #         # ` 1                 i           '
                         =   1 + #(z)    __2P (f #-1  ) + __2Q(f #-1  )   (z) -- - -> f (#).   #
                                                                               z->##



    The rest of this section is devoted to the properties of maximal functions corresponding
to elements of the space #* (Hp ) with p # 2.
    Let f # L1 (#), # # M (T).  By f#M  we denote the Hardy--Littlewood maximal function:

                                                                   Z
                                    f#M (#) def=sup   _____1_______         |f | d#,
                                                #>0   #(I(#, #))     I(#,#)


where # # T and I(#, #) is the subarc of T of length 2# and centered at #.
    In  what  follows  we  make  use  of  the  so-called  Luzin--Privalov  "Ice-cream  cone  con-
struction"  (cf.   [4]).   Let  #  #  T  and  #  #  (0, #/2).   Into  the  sector  ### we  inscribe  a
circle  T#   centered  at  the  origin.   The  two  points  at  which  T#   is  tangent  to  the  rays
{ z  | arg  (1 - z#) = +-# } divide the circle T#  into two arcs._ We denote by ### the open

region bounded by the shorter arc and the rays { z | arg (1 - z# ) = +-# }.  In other words,
of the three parts into which T#  divides ###, ### is the one adjacent to the point #.
    Let E # T.  By ##E we denote the set

                                                        [     #
                                                             ## .
                                                       ##E


    For a function f  # Hp  we introduce its nontangential maximal function.  Letting # #
(0, #/2) we set

                                               f#*(#) def= sup   |f (z)|.
                                                          z####

Before proceeding with the "maximal theorem" 1.6, we establish an auxiliary statement.

Lemma  1.5.  Let #, #  # M+ (T),  f  # L1 (# + #),  # # (0, #/2).  Then there is a positive
constant C such that for #-almost all # # T and for all z in ### we have

    1) |P (f #)| # Cf#M P #,
10                                            A. G. POLTORATSKI~I


    2) |P (f #)| # Cf#M+# P (# + #).

Proof.  We may assume that f  # 0.  A standard argument shows that inequality 1) holds
for all points z  on the radius terminating at a Lebesgue point of f  with respect to #.  In
order to extend inequality 1) from the radius to the sector ###, one should reproduce the
argument that was used in the proof of Lemma 1.2 for similar purposes.
    To deduce 2) from 1), one should substitute # + # for # in 1) and recall that both f and
# are positive.   #

    Now everything is ready to prove the maximal theorem.

Theorem  1.6.  Assume  that  #  #  T,  #  #  (0, #/2),  f  #  #* (Hp ),  p  #  2.  If  p  >  2,  then
f#* # Lp (## ).  If p = 2, then f#* belongs to the "weak L2 ", i.e.,

                                          ##        fi  *        # #    c
                                       ##     # # T fif# (#) > #     < ____#2,


where c is a constant.

Proof.  The crucial estimates will be similar to the estimates in the proof of the pointwise
convergence.
    Since (h + g)*# # h*#+ g*#, it follows that we can once again confine ourselves to the case
where f  is a Hermitian element.
    Now, by Lemma 1.5                        fi               fi
                                             fiP (f #1 )/P #1 fi# Cf#M1.

?From this we derive (like we did in the proof of Theorem 1.4) that
                                 fi                                  fi
(1)                              fiQ(f #-1  ) - Q#1 P (f #-1  )/P #1 fi# Cf#M1.


H"older's inequality gives
                                                     p  _________________________
                                     |P (f #-1  )| #    P (#-1  )|P (f 2#-1  )|  .


Furthermore, by Lemma 1.5


                                 |P (f 2#-1  )| # C(f 2)M#1+#-1   . P (#1 + #-1  )


whence
                                          q  ________________________________________________
(2)                       |P (f #-1  )| #    C(f 2)M#1+#-1   . P (#1 + #-1  ) . P (#-1  )

                                                        2       q  _______________
                                        # C1 ____1_-_|#|________|1 -(#2f||12+)#|M#1+#-1.


Next, we use (2) to estimate the second summand on the left-hand side of (1):

              fifi                     fi        fifii  1 + #  j fifi       |1 - #|2      q  _______________
(3)            Q#1  . P (f #-1  )/P #1 fi   # C1 fiIm   _______1 -f#i. ___________________|1 -(#2f||12+)#|M#1+#-1

                                                           q  _______________
                                            # ___C2____|1.+ #|(f 2)M#1+#-1   .
              THE BOUNDARY BEHAVIOR OF PSEUDOCONTINUABLE FUNCTIONS             11

                                                        R
Since  f  is  a  Hermitian  element,  we  have  f (0) =    f d#-1   = 0,  and  so  (1),  (2),  and  (3)
together yield

      fifi  fi  1 fi                                         fi          C1 + C2     q  _______________
       f (z)fi= __2fi(1 + #(z))(P (f #-1  ) + iQ(f #-1  ))(z)fi# Cf#M1 + ___________2   (f 2)M#1+#-1  .



The  fact  that  f  belongs  to  both  Lp (#1 )  and  Lp (#-1  ),  combined  with  the  well-known
Hardy--Littlewood maximal theorem, implies that in the case p > 2 the two summands in
the last expression belong to Lp (#1 ), whereas in the case p = 2 the first summand is in
L2 (#1 ) and the second one is in the "weak L2 (#1 )".   #

Remark.  From the proof one sees that the norm of the maximal function f#* can be ma-
jorized by the quantity C||f ||Hp  , where C depends only on p and #.


                              S 2.  Boundary properties of functions
                              lying in the range of the operator V#

    In this section we generalize the results of S 1 to the case of an arbitrary measure # #
M (T) instead of the singular measure ## .  The space #* (Hp ) will now be replaced by the
image of Lp (#) under the map V# : Lp (#) --> Hp (D).                                 #
R   Let R denote the operator from Lp (#) to Lp (#) defined by the formula Rf  = __z.  f -
        _#___#
  T f d ||#||.
                                                              P
Lemma  2.1.  Let # # M+ (T), f  # L1 (#), F  = V# f , and let     n#0  an zn  be the Fourier
series of F .  Then for each k # Z, k # 0 we have


                                          X k
(1)                                            an zn  = f - zk+1  Rk+1  f
                                          n=0


a.e. [#] on T.
                                                                    R
Proof.R We may assume that # is a probability measure.  Set g = f -   f d#.  We note that
   g d# = 0.  We also have

                i g(#)      j          Z      1     g(#)
                  ______ . #    (z)  =     _______________d#(#)
                    #         +            1 - z#     #
                                       ` Z                          Z        __             '  .

                                     =       ____1_____g(#) d#(#) -     1_-_z#____g(#) d#(#)     z
                                             1 - z#                     1 - z#

                                     = g(#)+_(z)___z.


Consequently,

                                         # g(#)_ #
                                                #  +    #                  #
                 V# Rf = ((Rf_)#_)+___#= ____#_______ =   V# f - (V# f )(0)  /z = S* V# f.
                                       +     #+
12                                            A. G. POLTORATSKI~I


Thus, for all k # Z, k # 0 we have V# Rk f  = S*k F .  Now we proveRthe statement of the
lemma by induction.  For k = 0, (1) obviously holds, since F (0) =   T f d#.  Further, if


                                X k
                                     an zn  = f - zk+1  Rk+1  f    a.e. [#] on T,
                                n=0

then

           k+1X           X k
                 an zn  -      an zn  + ak+1  zk+1     = (f - zk+1  Rk+1  f ) + zk+1  ((S*k V# f )(0)
           n=0            n=0

                                                       = f - zk+1  (Rk+1  f - (V# Rk+1  f )(0))
                                                                   `           Z             '

                                                       = f - zk+1    Rk+1  f -     Rk+1  f d#


                                                       = f - zk+2  Rk+1  f.   #


                                                              P
Lemma  2.2.  Let # # M+ (T), f  # L2 (#), F  = V# f , and let     n#0  an zn  be the Fourier
series of F .  Then for each k # Z, k # 0, we have

                                        flflkX       fl
                                        flfl   an zn flflfl   # C||f ||L2(#)  ,

                                          n=0          L2(#)

where C is an absolute constant.

Proof.  It is sufficient to prove the lemma for an arbitrary continuous function f .
    Consider a sequence of singular measures {#n }n>0  , #n  # M+ (T), converging to # in the
weak*  topology of the space M (T).  Since f  is continuous, we may deal with the sequence
of functions Fn  = V#n f .  Let Sk  denote the k-th partial sum of the Fourier series of F , and
let Snk stand for the similar sum associated with Fn .  By Theorem 1.1,


(1)                                        ||Snk||L2(#n )  # C||f ||L2(#n ) .


We note that Fn  -> F  uniformly on compact subsets of D, and so Snk -> Sk  uniformly on
T.  It remains to let n -> # in (1).   #

Remark.  Clark's theorem and the proof of Theorem 1.1 together imply that the constant
C occurring in the statement of Lemma 2.2 can be chosen to equal 2.

Lemma 2.3.  Suppose that a measure # satisfies one of the following two conditions:
    (A) # = m + f m, where f # 0, f # L1 (m);
    (B) # = m + #, where # is a singular probability measure in M+ (T).
    Then for each function g in L2 (#) the Fourier series of V# g converges in L2 (#).

Proof.  In view of Lemma 2.2 and the Banach--Steinhaus theorem, it suffices to find a dense
subset of L2 (#) such that the statement holds for its elements.
              THE BOUNDARY BEHAVIOR OF PSEUDOCONTINUABLE FUNCTIONS             13


    Let # satisfy (A). We shall prove that the power series of 1/#+  converges in L2 (#).  Set
#r = #+ (rz), 0 < r < 1.  We have
              Z   fi          fi                 Z
(1)               fifiS*n  _1__fifi2Re#  dm = 1_    S*n  _1__. ___S*n1__(#  + __#) dm
                           #r          r      2          #r         #r    r     r
                                                `  Z    n                     Z   _______n________  '

                                            = 1_2      z__#r___#S*n  _1__dm +     z__#r__S*n  _1__dm
                                                  Z        r         #r             #r        #r
                                                                   n #r
                                            = Re      S*n  _1__#. z_______dm.
                                                                r   # r
                                           fi        fi2
    Now, since 1/#+  # H#  , the functions fiS*n  1__#rfiare bounded by a constant independent
                           fi        fi2
of r, and they converge to fiS*n  1__#rfias r -> 1-  a.e. [m].  Thus, by the Lebesgue dominated
                       fi        fi2            fi        fi2
convergence  theorem,  fiS*n  1__#rfitends  to  fiS*n  _1__#+fias  r  ->  1-   in  the  weak*  topology  of

L#  (m).  Besides, Re  #r -->  Re  #+  in L1 (m).  Consequently,
                          Z   fi          fi2                     Z  fi          fi2
(2)                           fifiS*n  _1__#fifiRe#r dm -- - - ->    fifiS*n  _1__fifiRe#r dm.
                                            r            r->1-                #r

Since #r -- - - -> #+  a.e. [m] and 1/#+  # H#  , we have
           r->1-
                           Z                n                       Z                n
(3)                    Re      S*n  _1__#. z__#r___dm -- - - -> Re      S*n  _1__ . z__#+____dm.
                                         r   # r       r->1-                 #+       # +

Now (1), (2), (3), and the properties of S*  yield
                      Z   fi           fi                  Z             n
                          fifiS*n  _1__fifi2Re#   dm = Re      S*n  _1__z__#+___dm -- -  -> 0.
                                   #+          +                    #+    __#+      n->#

Therefore, the power series of 1/#+  converges in L2 (#).  We set h = P /f + 1, where P is a
polynomial in z and __z.  Then V# h = P1 + P2 /#+ , where P1  and P2  are polynomials in z.
Thus, the series of V# h converges in L2 (#).  In view of the remark made at the beginning
of  the  proof,  it  remains  to  observe  that  the  functions  h  of  the  above  form  are  dense  in
L2 (#).
    Let  #  satisfy  (B).  By  #  we  denote  the  inner  function  for  which  #+   =  1/(1 - #).  Let
P1  be a polynomial in z, P2  a polynomial in __z, and h0  a function in L2 (#).  Consider a
function h in L2 (#) defined by
                                     ae h                                 a.e. [#],

                                 h =     0
                                        (2 - #)P1 + P2 + V# h0            a.e. [m].

We have


              V# h = (1_-_#)((2_-_#)P1_+_V#_h0_+_V#_h0_/(1_-_#))_____________2=-(#1 - #)P1 + V# h0 .


By Theorem 1.1, the Fourier series of # and V# h0  converge in L2 (#); they also converge in
L2 (m) because both # and V# h0  are in H2 .  Finally, the functions h under consideration
form a dense subset of L2 (#).   #
14                                            A. G. POLTORATSKI~I


Lemma 2.4.  Let # # M+ (T).  Then the Fourier series of 1/#+  converges in L2 (#).

Proof.  The measure # can be written in the form # = f m + #, where f  # 0, f  # L1 (m),
and # is a singular measure in M+ (T).  We may assume that # is a probability measure.
Now we shall show that the function 1/#+  lies both in the range of V(f+1)m    and in the
range of V#+m   .
    Since |#+ | # 1/2, the function 1/#+  is bounded.  By Theorem 3, (f m)+ /#+  is in H2 .
Consequently,
                                          (f_m)+__+_1____# L2 #(f + 1)m# ,
                                           #+ (f + 1)

and so                        `                '    #         #
                                                      (f + 1)m  +     . #         #        1
                    V(f+1)m      (f_m)+__+_1____# = __________________    (f + 1)m  +  = ____ .
                                                 + (f + 1) #+                            #+

Further, consider a function h in L2 (# + m) such that h = 0 a.e. [#] and h = (#+  + 1)/#+
a.e. [m].  (We note that h # L2 (m) because 1/#+  is bounded and #+ /#+  # H2  by Theorem
3).  We have                                                .

                                   V#+m   (h) = (#+__+_1)___#  (#+  + 1) = __1_ .
                                                             +             #+

Now the desired conclusion follows from Lemma 2.3.   #

    The next theorem is a generalization of Theorem 1.1 in the case p = 2.

Theorem 2.5.  Let # # M+ (T) and f # L2 (#).  Then the Fourier series of V# f  converges
in L2 (#).

Proof.  By Lemma 2.2 and the Banach--Steinhaus theorem, it again suffices to find a dense
subset of L2 (#) for which the statement is valid.
    First  we  show  that  if  the  series  of  V# f  converges  in  L2 (#),  then  the  same  is  true  for
V# (zf ) and V# (__zf ).  Computations similar to those in the proof of Lemma 2.1 show that

                           #         #        Z
                             V# (zf )  (#)  =     zf (z) d#(z)/#+ (#) + #(V# f )(#),
                                                T`             Z              '
                           #     __   #       __
                             V# (z f )  (#) = #   (V# f )(#) -     f d#/m+ (#)   .
                                                                 T

    The convergence of the series of V# (zf ) and V# (__zf ) now follows by Lemma 2.4.
    Since for c # C one has V# c = c, the polynomials in z and __zform a dense subset with
the required property.   #

Corollary.  Under the assumptions of the theorem, we set


                                        Fr = (V# f )(rz),       r # [0, 1).


Then the Fr 's converge in L2 (#) as r -> 1- .

Remark  1.  Clearly, in the theorem (respectively, in its corollary) it is impossible to guar-
antee  that  the  series  converges  to  f  (respectively,  that  the  functions  Fr  converge  to  f ).
              THE BOUNDARY BEHAVIOR OF PSEUDOCONTINUABLE FUNCTIONS             15


However, the sum of the series and the limit of Fr  do coincide with f  almost everywhere
with respect to the singular component of the measure #.  This is a consequence of Theo-
rem 2.7 below.

Remark  2.  In the statement of the theorem, one cannot replace L2  by Lp , p #= 2.  This can
be seen from the following example.
    Let # be a singular probability measure in M+ (T), and let p > 2.  If # is not discrete,
then the corollary to Theorem 4 implies the existence of a function f  in Lp (#) such that
V# f  /# Hp .  Consider the measure # = m + # and the function g # Lp (#) which equals 0
a.e. [m] and equals f  a.e. [#].  We denote by #  the inner function that equals 1 - 1/#+ .
Then V# g = V# f . (2 - #) /# Hp .  Consequently, the Fourier series of V# g does not converge
in Lp (m),  so not in Lp (#) either.  Moreover,  the Lp (#)-norms of the partial sums Sn  of
that series tend to infinity.  By Lemma 2.1, Sn  = g - zn+1  Rn g  a.e. [#] on T.  Therefore,
||Rn || -> # as n -> #.
    Consider the adjoint operator R* : Lq (#) --> Lq (#), where q = __p__p-1.  FromRthe definition

of  R  one  easily  derives  that  R*  is  given  by  the  formula  R* f  =  zf -    zf d _#___||#||.   Since
||R*n ||  --> #  as  n  ->  #,  the  Banach--Steinhaus  theorem  implies  that  for  some  function
h # Lq (#) the norms ||R*n h||Lq(#)   are_not_uniformly_bounded.  Now for the powers of R
                                           ____
and R*  we have the_relation R*n f = (zRn (zf  )  ) holding for all f # Lq (#).  It_follows_that
the norms ||Rn (zh  )||Lq(#)   are not bounded, and so the Fourier series of V# (zh  ) does not
converge in Lq (#).
    Now we are going to focus on the problem concerning nontangential limits of functions
lying  in  the  range  of  the  map  V# .   This  problem  was  treated  in  Section  1  for  singular
measures # # M+ (T).  In the proof of Theorem 2.7 below we reduce the general case to
that special setting with the help of the following statement.

Lemma  2.6.  Assume that I  is an open subarc of the circle T,  J  = T \ I,  # # M+ (T),
#(J ) = 0, f  # L#  (#), # # (0, #/2).  Then for each # > 0 there exists a discrete measure
#0  and a function f0 # L#  (#0 ) such that ||#0 || # ||#||, ||f0 ||L# (#0)   # ||f ||L# (#)  , and for all
z in ##J one has


(1)                                             |#+ (z) - (#0 )+ (z)|     < #,

(2)                                      |(f #)+ (z) - (f0 #0 )+ (z)|     < #.



Proof.  We may assume that dI  = {ei# , e-i#  }, where # # (0, #] (if # = 0, then # itself is
discrete).  We  shall  show  how  to  partition  the  arc  I  into  suitable  subarcs  Ik ,  k  # Z,  so
that the desired measure #0  could be obtained by replacing # with a point mass on each
of these subarcs.
    For each #0 > 0 one can find a sequence {#n }n#0   of numbers in [0, #) with the following
properties:
    1) #0 = 0,
    2) #n+1   > #n  (n = 0, 1, 2, . . .),
    3) #({ei#n }) = 0 (n = 0, 1, 2, . . .),
    4) #n  --> # as n -> #,
16                                            A. G. POLTORATSKI~I


    5) for each k # N                    fi                                    fi
                                         fi       1                    1       fi
                                   sup   fifi______________-i#- _______________-i#fifi< #0 .
                                  z###J   1 - ze              k-11 - ze           k

    We construct such a sequence for a suitable sufficiently small #0  (the choice of #0  will
be specified at the end of the proof).  Denote by Ik , k # N, the arc between ei#k-1   and
ei#k  contained in I.__By I-k   we denote the arc symmetric to Ik  with respect to the real
axis:  I-k   = { # | # # Ik }.  Now let #0  be the measure having the point mass #(Ik ) at each
ei#k  and the pointRmass #(I-k  ) at each e-i#k  ,Rk # N.  We define the function f0  by letting
it equal  __1___#(IkI)kf d# at ei#k  and  ___1____#(I-kI)-kf d# at e-i#k   (k # N).

    The conditions ||#0 || # ||#|| and ||f || # ||f0 || are easily verified.  Further, for z # ##J we
have

                                     X                       fifi1               1       fifi
          |#+ (z) - (#0 )+ (z)| #           |#(Ik )| . sup   fifi_______- _______________-i#kfifi# C||#||#0 ,
                                  k#Z\{0}              ##Ik   1 - z#      1 - ze


where the constant C  depends only on #.  Thus, taking #0  smaller than #/C||#||, we get
(1).  Writing the same estimates for f # and f0 #0  instead of # and #0 , we arrive at (2).   #

Theorem  2.7.  Let # # M (T) and f  # L1 (#).  Denote by F  the function V# f , which is
meromorphic in D.  Then for #-almost all # # T the limit


                                                      zlim->F (z)
                                                        # #


exists, and it equals f (#) almost everywhere with respect to the singular component of the
measure #.

Proof.  A) First we consider the case where # # 0 and f # L#  (#).  We denote the singular
component of # by #.  Since # # 0, Theorem 3 yields F  # H2 , and so the nontangential
limits of F  exist a.e. [m].  It remains to prove that they also exist and equal f  a.e. [#].
Let a subset E  # T be such that #(E) = ||#||,Sm(E) = 0.  Since #  is a regular measure,
there exist closed sets E1 , E2 , . . .with    n#N  En  = E.  Let n be a fixed positive integer.
The set T \ En  can be written as the union of a countable collection of pairwise disjoint
open  arcs  I1 , I2 , . . ..   By  Lemma  2.6,  for  every  #  >  0  and  #  #  (0, #/2)  one  can  find  a
discrete measure ##k supported on Ik  and a function fk# # L#  (##k) such that ||##k|| # #(Ik ),
||fk#||L# (##k)  # ||f ||L# (#)   and for every z # ##T\Ik  one has

                                   fifiZ                Z                  fi
                                   fifi  ____1_____d# -      ___1______d##kfifi< _#__
                                      Ik 1 - z#           Ik 1 - z#        fi    2k

and                             fiZ                        Z                         fi
                                fifi      1                        1        #      # fi     #
                                fi Ik _________1f-dz__## -   Ik _________1f-kz__#d#k fifi< ____2k.

                                                                             P
    Let #En  denote the characteristic function of the set En .  We set ## =    k#N   ##k+#En  .#.
Let a function f#  be equal to fk# a.e. [##k] for all k # N, and to f  a.e. [#] on En .  Then we
              THE BOUNDARY BEHAVIOR OF PSEUDOCONTINUABLE FUNCTIONS             17


have ||## || # ||#||, ||f# ||L# (##)   # ||f ||L# (#)  .  Setting F#  = V## f# , we see that the following
relations hold on ##En :

                                     fifi                   fifi  fifi                       fifi

(1)                    |F - F# |   # fifi(f_#)+_#- (f#_##_)_fifi+ fifi(f#_##_)+_- (f#_##_)+__fifi
                                                 +   #+                #+           (## )+
                                           # fi                    fi       fi             fi#
                                   = __1___|#fi(f# )+  - (f# ## )+ fi+ |F# |fi(## )+  - #+ fi
                                             + |

                                   # _2#__||#||(1 + |F# |).



By Theorem 1.6, the maximal function (F# )*# is finite a.e. [## ], and consequently also a.e.
[#]  on  En .   From  (1)  it  follows  that  F#* is  also  finite  a.e.  [#]  on  En .   Let  {#k }k#0   be  a
sequence of positive numbers tending to zero.  For each #k ,  we construct a measure ##k
and functions f#k  and F#k  in the same way as ## , f# , and F#  were constructed for #.  Let
a point # in En  be such that for all k # N


                                                zlim->F#k (z) = f (#)
                                                  # #


and F#* < +# ( #-almost all points in En  enjoy these properties).  Then for each z # ###
we have


(2)                            fifi                    fifi  fifi                       fifi

        |F (z) - F#k (z)|    # fifi(f_#)+_#- _(f_#)+__ fifi+ fifi(f_#)+_- (f#k_##k_)+___fifi
                                      fi   + (##kf)+i         (##k )+       (##k )+
                                      fi   1     fifi                  fi       1     fi                      fi
                             = |F (z)|fifi_______(#fififi#+  - (##k )+ fi+ ___________fi(f #)+  - (f#k ##k )+ fi
                                                   #k )+                   |(##k )+ |

                             # F#*(#) 4#k__||#||.



    Since  #k  ->  0  and  all  F#k  tend  to  f (#)  along  ###,  the  Stokes--Seidel  theorem  and  (2)
together imply that F  also tends to f (#) along the set ###.  Thus,


                                                 zlim->F (z) = f (#)
                                                   # #

                                          S
for #-almost all # # En .  Recalling that    En  = E, we come to the desired conclusion.
    B) Now let # # M+ (T), f # L1 (#), and let # be the singular part of #.  We may assume
that f # 1.  By A), the limit


(3)                                               limz->(Vf# 1/f )(z)
                                                       # #


exists a.e. [f #] (and consequently a.e. [#]), its value being equal to 1/f (#) a.e. [f #] (and
consequently a.e. [#]).  Moreover, the function Vf# 1/f  belongs to H2 .  Therefore, the limit
18                                            A. G. POLTORATSKI~I


(3) is nonzero a.e. [m] on T.  Since f # L1 (#), one has 1/f #= 0 a.e. [#].  Consequently, the
limit (3) is also nonzero a.e. [#], and it is equal to 1/f (#) for #-almost all #.  The statement
of the theorem now follows from the relation

                                                      #         #-1
                                               V# f =   Vf# 1/f     .


    C) Finally, let # # M (T) and f # L1 (#).  Let a function g be such that g|#| = #.  Then
|g| = 1 a.e. [#]; the desired conclusion is now implied by B) and the fact that


                                            V# f = V|#|f g/V|#|g .   #



Corollary 1.  Assume that #, # # M (T), # is singular, # # #.  Then


                                             #+  = o(#+ )   as  z ->  #
                                                                   #


for #-almost all #.

Proof.  Consider a function f  in L#  (# + #) such that f  = 1 a.e. [#] and f  = 0 a.e. [#].
Now, by Theorem 2.7,

                                           V#+#  f = ____#+______#--- ->  1
                                                                  +z-+>#+##


for #-almost all #.   #

Corollary 1#.  Let f # H1  and let # be an inner function.  Then


                                            (1 - #)f -->  0   as  z ->  #
                                                                     #


for #1 -almost all #.

Proof.  Set f m = #, #1 = # and apply Corollary 1.   #

    Thus,  the  set  { #  # T | (1 - #)f  --- ->  0 }  is  nonempty,  whenever  f  # H1  and  #  is  a
                                           z->##

nonconstant inner function.

Remark  1.  Since Clark's operator U# : #* (Hp ) --> Lp (## ) is unbounded for p # (1; 2), the
theorems of Section 1 deal with the case p # 2 only.  Theorem 2.7 enables us to generalize
Theorem 1.4 in the following way.
    Let  f  #  #* (Hp )  and  U# f  #  L1 (## )  (i.e.,  f  =  V## g  for  some  g  #  L1 (## )).  Then  for
## -almost all # one has
                                              zlim->f (z) = (U# f )(#).
                                                # #

Remark  2.  As it was mentioned in the Introduction, for # # M+ (T) the range of the map
V#  contains  de  Branges's  space  H(f )  with  f  =  1 - ||#||_#+.  Thus,  the  theorems  proved  in

this section also describe the boundary behavior of functions in H(f ) with respect to the
measure #.
              THE BOUNDARY BEHAVIOR OF PSEUDOCONTINUABLE FUNCTIONS             19


                S3.  Applications to multiplication and division problems
                               for Cauchy--Stieltjes-type integrals

    In this section we apply the above results to some well-known problems.  The questions
treated here were discussed earlier in [9, 10, 11].
    Let  #  be  an  inner  function.  It  is  well  known  that  #  possesses  a  natural  extension  to
D-   =  C \ (D # T)  as  a  meromorphic  function.   Given  f  #  H#  ,  we  say  that  f  has  a
pseudocontinuation  equal  to  #g,  where  #  is  inner  and  g  is  analytic  and  bounded  on  D-
with g(#) = 0, provided that for m-almost all # one has

                                           lim   f (r#) =  lim   (#g)(r#).
                                          r->1-           r->1+

We define the Hardy class Hp (D- ) of the region D-  as the set of all functions f  analytic
in D-  and satisfying                         Z

                                         sup      |f (r#)|p dm(#) < +#.
                                         r>1    T
The following theorem is due to A. B. Aleksandrov.

Theorem 3.1 ([12, 13]).  Assume that f # H#  (D) and f  has a pseudocontinuation equal
to #g.  Let # # M (T) and ##+  # Hp (D- ) for some p > 0.  Then there is a measure # such
that
                                                      f #+  = #+

on C \ T (it is meant that f = #g on C \ (D # T)).

    Now the following question arises:  what is the relationship between the measures # and
#?  More precisely, when is it possible to let # equal f #?  Some results on this matter can
be found in [9], [10], and [11].  Theorem 2.7 enables us to prove the following proposition.

Theorem  3.2.  Under the assumptions of the preceding theorem, for #-almost all #  the
limit
                                                  limz->f (z) = f (#)
                                                       # #

exists.  The measure # can be chosen to equal f #:

                                                   f #+  = (f #)+ .


Proof.  From I. I. Privalov's results [14] it follows that the absolutely continuous component
#a  of  the  measure  #  equals  f #a  (  #a  being  the  absolutely  continuous  component  of  the
measure #).  It was shown in M. G. Goluzina's paper [9] that #  is absolutely continuous
with respect to #.  Thus, # equals g#, where g # L1 (#) and g = f  a.e. [m] on T.
    It  remains  to  prove  that  f  has  angular  limits  almost  everywhere  with  respect  to  #s
(which is the singular component of #) and these limits equal the values of g a.e. [#s ].
    By Theorem 2.7, the function #+ /#+  has angular limits a.e. [#]; moreover, for #s -almost
all #                                  i     j
                                         #+__  (z) = f (z) -- - -> g(#).   #
                                         #+                 z->##


    Another problem is related to the following theorem, due to S. A. Vinogradov.
20                                            A. G. POLTORATSKI~I


Theorem  3.3  ([15]).  Let # # M (T), let #  be an inner function, and let #+ /# # Hp  for
some p > 0.  Then there is a measure # # M (T) such that #+ /# = #+ .

    Once again,  the question of relationship between # and #  arises.  One of the ways to
construct the measure #  for given # and #  was pointed out in [10].  On the other hand,
applying Theorem 2.7 we get the following result.

Theorem 3.4.  Under the assumptions of the preceding theorem, the function # has non-
tangential boundary_values of modulus one a.e. [#] on the circle T.  The measure # can be
chosen to equal ## .

Proof.  It  was  shown  in  [10]  that  #  can  be  chosen  to  equal  I#,  where  I  is  a  function  of
modulus one a.e. [#].  Now the desired conclusion follows from Theorem 3.2.   #


                                                   References

  1. D. N. Clark, One dimensional perturbations of restricted shifts, J. Analyse Math. 25 (1972), 169--191.
  2. A. B. Aleksandrov, Multiplicity of boundary values of inner functions, Izv. Akad. Nauk Armyan. SSR
     Ser. Mat. 22 (1987), no. 5, 490--503; English transl. in J. Soviet Math..
  3. A. B. Aleksandrov, Inner functions and related spaces of pseudocontinuable functions, Zap. Nauchn.
     Sem. Leningrad. Otdel. Mat. Inst. Steklov. (LOMI), vol. 170, 1989, pp. 7--33.
  4. P. Koosis, Lectures on Hp  spaces, Cambridge Univ. Press, London, 1980.
  5. J. B. Garnett, Bounded analytic functions, Academic Press, New York and London, 1981.
  6. N. K. Nikol#skii, Treatise on the shift operator, Grundlehren Math. Wiss., vol. 273, Springer-Verlag,
     Berlin and New York, 1986.
  7. D. Sarason, Function theory and de Branges's spaces, Operator Theory and Operator Algebras, Proc.
     Symp. Pure Math., AMS, Providence, 1990.
  8. F. Riesz and B. Sz.-Nagy, Le,cons d'analyse fonctionnelle, Gauthier-Villars, Paris, 1968.
  9. M. G. Goluzina, On the multiplication and division of Cauchy--Stieltjes-type integrals, Vestnik Lenin-
     grad. Univ. Mat. Mekh. Astronom. (1981), no. 4, 8--15.
10.  ________, Several remarks on the factorization of Cauchy--Stieltjes-type integrals, Vestnik Leningrad.
     Univ. Mat. Mekh. Astronom. (1982), no. 1, 107--110.
11.  S. A. Vinogradov, M. G. Goluzina, and V. P. Khavin, Multipliers and divisors of Cauchy--Stieltjes-
     type integrals.
12.  A. B. Aleksandrov, Hardy classes Hp  with p # (0, 1), Summary of Ph.D. Thesis, 1979.
13.  ________, A-integrability of boundary values of harmonic functions, Mat. Zametki 30 (1981), no. 1,
     59--72.
14.  I.  I.  Privalov,  Randeigenschaften  analytischer  Funktionen,  Deutscher  Verlag  der  Wissenschaften,
     Berlin, 1956.
15.  S. A. Vinogradov, Properties of multipliers of Cauchy--Stieltjes-type integrals and some factorization
     problems for analytic functions, Proceedings of 7th Winter School (Drogobych, 1974), Moscow (1974),
     5--39.


    St. Petersburg State University, Department of Mathematics and Mechanics, Bibliotech-
naya sq. 2, Stary~i Petergof, St. Petersburg, 198904, Russia
    Current address:  Department of Mathematics 253-37, California Institute of Technology, Pasadena,
CA 91125, USA
    E-mail address:  Aleksei@cco.caltech.edu (Aleksei Poltoratskii)

codex
The cited boundary results match the positive-measure statements used in the proof, and Nemes’s bounds support the wider Hankel sector. I’m now checking the Jacobian argument and whether the later boundary-limit cases exhaust the possible singular mass.
web search: 
web search: "1606.07961" "Hankel" Appendix A remainder K ...
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

codex
The Jacobian calculation checks out uniformly under the proved sheet bound, including the special integers \(0,\pm1\). The three boundary-limit cases are exhaustive, and the circle localization supports the final application of Jones–Poltoratski. I found no errors or gaps; I’m writing the report.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T151438Z_5ccff8ece207/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T151438Z_5ccff8ece207/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T151438Z_5ccff8ece207/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..4ba4a67c690d9ee511c1bdecbd6b73a55ab7a769
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T151438Z_5ccff8ece207/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct under the explicitly stated source-normalization hypotheses. All seven sections were checked in textual order. The statements of facts e4c1af8963ee1d40 and f783607d295976c1 were read: the former supplies the logarithms and equality of singular measures, and the latter supplies the exact complete-source identities used here. Their hypotheses are satisfied, and neither citation introduces an unproved residual-narrowing premise. The statement supplies the objects and assumptions needed for the conclusion. External theorem searches were followed by inspection of the primary sources. The positive relative Poisson limits agree with [Poltoratskii, Lemmas 1.2–1.3](https://people.math.wisc.edu/~poltoratski/CLARK.dvi). The localized absolute-continuity conclusion agrees with the planar specialization of [Jones–Poltoratski, Theorem 1.2](https://www.acadsci.fi/mathematica/Vol29/jones.pdf). The relative Hankel estimates on the enlarged sector follow from [Nemes, arXiv:1606.07961v2, Theorem 1.5, Appendix A and Propositions B.1/B.4](https://arxiv.org/pdf/1606.07961v2), including the required sector boundaries. The absolutely continuous harmonic majorant controls the actual sheet integer throughout each fixed cone. The exact amplitude expansions and their Cauchy derivative bounds justify the two-row Jacobian estimates uniformly for 1+|n| <= |r|^(1/4); the exceptional integers and both signs of Im r are handled. Isolated ambient common zeros cannot contain the image of a nonconstant holomorphic curve, including at ramification points. Connected cone cluster sets restricted to the countable exceptional set together with zero and infinity are singletons, so the three limit cases exhaust the singular-measure carrier. The growth estimate handles the zero and infinite limits, while the real-E exclusion handles every finite nonzero limit without amplitude lower bounds there. Finally, the Cayley localization has the correct kernel, positive compactly supported measure, bounded complementary contribution, and cone correspondence. Applying the cited cone theorem to Lz, Lw and h eliminates all common singular mass on the original circle, including atoms and singular continuous parts. No critical errors, gaps, or hard-prohibition violations were found. The proof establishes the claimed conditional measure conclusion without asserting interface existence, endpoint moments, or obstacle uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T151438Z_5ccff8ece207/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T151438Z_5ccff8ece207/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..4ba4a67c690d9ee511c1bdecbd6b73a55ab7a769
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T151438Z_5ccff8ece207/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct under the explicitly stated source-normalization hypotheses. All seven sections were checked in textual order. The statements of facts e4c1af8963ee1d40 and f783607d295976c1 were read: the former supplies the logarithms and equality of singular measures, and the latter supplies the exact complete-source identities used here. Their hypotheses are satisfied, and neither citation introduces an unproved residual-narrowing premise. The statement supplies the objects and assumptions needed for the conclusion. External theorem searches were followed by inspection of the primary sources. The positive relative Poisson limits agree with [Poltoratskii, Lemmas 1.2–1.3](https://people.math.wisc.edu/~poltoratski/CLARK.dvi). The localized absolute-continuity conclusion agrees with the planar specialization of [Jones–Poltoratski, Theorem 1.2](https://www.acadsci.fi/mathematica/Vol29/jones.pdf). The relative Hankel estimates on the enlarged sector follow from [Nemes, arXiv:1606.07961v2, Theorem 1.5, Appendix A and Propositions B.1/B.4](https://arxiv.org/pdf/1606.07961v2), including the required sector boundaries. The absolutely continuous harmonic majorant controls the actual sheet integer throughout each fixed cone. The exact amplitude expansions and their Cauchy derivative bounds justify the two-row Jacobian estimates uniformly for 1+|n| <= |r|^(1/4); the exceptional integers and both signs of Im r are handled. Isolated ambient common zeros cannot contain the image of a nonconstant holomorphic curve, including at ramification points. Connected cone cluster sets restricted to the countable exceptional set together with zero and infinity are singletons, so the three limit cases exhaust the singular-measure carrier. The growth estimate handles the zero and infinite limits, while the real-E exclusion handles every finite nonzero limit without amplitude lower bounds there. Finally, the Cayley localization has the correct kernel, positive compactly supported measure, bounded complementary contribution, and cone correspondence. Applying the cited cone theorem to Lz, Lw and h eliminates all common singular mass on the original circle, including atoms and singular continuous parts. No critical errors, gaps, or hard-prohibition violations were found. The proof establishes the claimed conditional measure conclusion without asserting interface existence, endpoint moments, or obstacle uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T151438Z_5ccff8ece207/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof is correct under the explicitly stated source-normalization hypotheses. All seven sections were checked in textual order. The statements of facts e4c1af8963ee1d40 and f783607d295976c1 were read: the former supplies the logarithms and equality of singular measures, and the latter supplies the exact complete-source identities used here. Their hypotheses are satisfied, and neither citation introduces an unproved residual-narrowing premise. The statement supplies the objects and assumptions needed for the conclusion. External theorem searches were followed by inspection of the primary sources. The positive relative Poisson limits agree with [Poltoratskii, Lemmas 1.2–1.3](https://people.math.wisc.edu/~poltoratski/CLARK.dvi). The localized absolute-continuity conclusion agrees with the planar specialization of [Jones–Poltoratski, Theorem 1.2](https://www.acadsci.fi/mathematica/Vol29/jones.pdf). The relative Hankel estimates on the enlarged sector follow from [Nemes, arXiv:1606.07961v2, Theorem 1.5, Appendix A and Propositions B.1/B.4](https://arxiv.org/pdf/1606.07961v2), including the required sector boundaries. The absolutely continuous harmonic majorant controls the actual sheet integer throughout each fixed cone. The exact amplitude expansions and their Cauchy derivative bounds justify the two-row Jacobian estimates uniformly for 1+|n| <= |r|^(1/4); the exceptional integers and both signs of Im r are handled. Isolated ambient common zeros cannot contain the image of a nonconstant holomorphic curve, including at ramification points. Connected cone cluster sets restricted to the countable exceptional set together with zero and infinity are singletons, so the three limit cases exhaust the singular-measure carrier. The growth estimate handles the zero and infinite limits, while the real-E exclusion handles every finite nonzero limit without amplitude lower bounds there. Finally, the Cayley localization has the correct kernel, positive compactly supported measure, bounded complementary contribution, and cone correspondence. Applying the cited cone theorem to Lz, Lw and h eliminates all common singular mass on the original circle, including atoms and singular continuous parts. No critical errors, gaps, or hard-prohibition violations were found. The proof establishes the claimed conditional measure conclusion without asserting interface existence, endpoint moments, or obstacle uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T151438Z_5ccff8ece207/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T151438Z_5ccff8ece207/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..4ba4a67c690d9ee511c1bdecbd6b73a55ab7a769
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T151438Z_5ccff8ece207/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct under the explicitly stated source-normalization hypotheses. All seven sections were checked in textual order. The statements of facts e4c1af8963ee1d40 and f783607d295976c1 were read: the former supplies the logarithms and equality of singular measures, and the latter supplies the exact complete-source identities used here. Their hypotheses are satisfied, and neither citation introduces an unproved residual-narrowing premise. The statement supplies the objects and assumptions needed for the conclusion. External theorem searches were followed by inspection of the primary sources. The positive relative Poisson limits agree with [Poltoratskii, Lemmas 1.2–1.3](https://people.math.wisc.edu/~poltoratski/CLARK.dvi). The localized absolute-continuity conclusion agrees with the planar specialization of [Jones–Poltoratski, Theorem 1.2](https://www.acadsci.fi/mathematica/Vol29/jones.pdf). The relative Hankel estimates on the enlarged sector follow from [Nemes, arXiv:1606.07961v2, Theorem 1.5, Appendix A and Propositions B.1/B.4](https://arxiv.org/pdf/1606.07961v2), including the required sector boundaries. The absolutely continuous harmonic majorant controls the actual sheet integer throughout each fixed cone. The exact amplitude expansions and their Cauchy derivative bounds justify the two-row Jacobian estimates uniformly for 1+|n| <= |r|^(1/4); the exceptional integers and both signs of Im r are handled. Isolated ambient common zeros cannot contain the image of a nonconstant holomorphic curve, including at ramification points. Connected cone cluster sets restricted to the countable exceptional set together with zero and infinity are singletons, so the three limit cases exhaust the singular-measure carrier. The growth estimate handles the zero and infinite limits, while the real-E exclusion handles every finite nonzero limit without amplitude lower bounds there. Finally, the Cayley localization has the correct kernel, positive compactly supported measure, bounded complementary contribution, and cone correspondence. Applying the cited cone theorem to Lz, Lw and h eliminates all common singular mass on the original circle, including atoms and singular continuous parts. No critical errors, gaps, or hard-prohibition violations were found. The proof establishes the claimed conditional measure conclusion without asserting interface existence, endpoint moments, or obstacle uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof is correct under the explicitly stated source-normalization hypotheses. All seven sections were checked in textual order. The statements of facts e4c1af8963ee1d40 and f783607d295976c1 were read: the former supplies the logarithms and equality of singular measures, and the latter supplies the exact complete-source identities used here. Their hypotheses are satisfied, and neither citation introduces an unproved residual-narrowing premise. The statement supplies the objects and assumptions needed for the conclusion. External theorem searches were followed by inspection of the primary sources. The positive relative Poisson limits agree with [Poltoratskii, Lemmas 1.2–1.3](https://people.math.wisc.edu/~poltoratski/CLARK.dvi). The localized absolute-continuity conclusion agrees with the planar specialization of [Jones–Poltoratski, Theorem 1.2](https://www.acadsci.fi/mathematica/Vol29/jones.pdf). The relative Hankel estimates on the enlarged sector follow from [Nemes, arXiv:1606.07961v2, Theorem 1.5, Appendix A and Propositions B.1/B.4](https://arxiv.org/pdf/1606.07961v2), including the required sector boundaries. The absolutely continuous harmonic majorant controls the actual sheet integer throughout each fixed cone. The exact amplitude expansions and their Cauchy derivative bounds justify the two-row Jacobian estimates uniformly for 1+|n| <= |r|^(1/4); the exceptional integers and both signs of Im r are handled. Isolated ambient common zeros cannot contain the image of a nonconstant holomorphic curve, including at ramification points. Connected cone cluster sets restricted to the countable exceptional set together with zero and infinity are singletons, so the three limit cases exhaust the singular-measure carrier. The growth estimate handles the zero and infinite limits, while the real-E exclusion handles every finite nonzero limit without amplitude lower bounds there. Finally, the Cayley localization has the correct kernel, positive compactly supported measure, bounded complementary contribution, and cone correspondence. Applying the cited cone theorem to Lz, Lw and h eliminates all common singular mass on the original circle, including atoms and singular continuous parts. No critical errors, gaps, or hard-prohibition violations were found. The proof establishes the claimed conditional measure conclusion without asserting interface existence, endpoint moments, or obstacle uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T151438Z_5ccff8ece207/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T151438Z_5ccff8ece207/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..4ba4a67c690d9ee511c1bdecbd6b73a55ab7a769
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T151438Z_5ccff8ece207/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct under the explicitly stated source-normalization hypotheses. All seven sections were checked in textual order. The statements of facts e4c1af8963ee1d40 and f783607d295976c1 were read: the former supplies the logarithms and equality of singular measures, and the latter supplies the exact complete-source identities used here. Their hypotheses are satisfied, and neither citation introduces an unproved residual-narrowing premise. The statement supplies the objects and assumptions needed for the conclusion. External theorem searches were followed by inspection of the primary sources. The positive relative Poisson limits agree with [Poltoratskii, Lemmas 1.2–1.3](https://people.math.wisc.edu/~poltoratski/CLARK.dvi). The localized absolute-continuity conclusion agrees with the planar specialization of [Jones–Poltoratski, Theorem 1.2](https://www.acadsci.fi/mathematica/Vol29/jones.pdf). The relative Hankel estimates on the enlarged sector follow from [Nemes, arXiv:1606.07961v2, Theorem 1.5, Appendix A and Propositions B.1/B.4](https://arxiv.org/pdf/1606.07961v2), including the required sector boundaries. The absolutely continuous harmonic majorant controls the actual sheet integer throughout each fixed cone. The exact amplitude expansions and their Cauchy derivative bounds justify the two-row Jacobian estimates uniformly for 1+|n| <= |r|^(1/4); the exceptional integers and both signs of Im r are handled. Isolated ambient common zeros cannot contain the image of a nonconstant holomorphic curve, including at ramification points. Connected cone cluster sets restricted to the countable exceptional set together with zero and infinity are singletons, so the three limit cases exhaust the singular-measure carrier. The growth estimate handles the zero and infinite limits, while the real-E exclusion handles every finite nonzero limit without amplitude lower bounds there. Finally, the Cayley localization has the correct kernel, positive compactly supported measure, bounded complementary contribution, and cone correspondence. Applying the cited cone theorem to Lz, Lw and h eliminates all common singular mass on the original circle, including atoms and singular continuous parts. No critical errors, gaps, or hard-prohibition violations were found. The proof establishes the claimed conditional measure conclusion without asserting interface existence, endpoint moments, or obstacle uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
123,194
{
  "verification_report": {
    "summary": "The proof is correct under the explicitly stated source-normalization hypotheses. All seven sections were checked in textual order. The statements of facts e4c1af8963ee1d40 and f783607d295976c1 were read: the former supplies the logarithms and equality of singular measures, and the latter supplies the exact complete-source identities used here. Their hypotheses are satisfied, and neither citation introduces an unproved residual-narrowing premise. The statement supplies the objects and assumptions needed for the conclusion. External theorem searches were followed by inspection of the primary sources. The positive relative Poisson limits agree with [Poltoratskii, Lemmas 1.2–1.3](https://people.math.wisc.edu/~poltoratski/CLARK.dvi). The localized absolute-continuity conclusion agrees with the planar specialization of [Jones–Poltoratski, Theorem 1.2](https://www.acadsci.fi/mathematica/Vol29/jones.pdf). The relative Hankel estimates on the enlarged sector follow from [Nemes, arXiv:1606.07961v2, Theorem 1.5, Appendix A and Propositions B.1/B.4](https://arxiv.org/pdf/1606.07961v2), including the required sector boundaries. The absolutely continuous harmonic majorant controls the actual sheet integer throughout each fixed cone. The exact amplitude expansions and their Cauchy derivative bounds justify the two-row Jacobian estimates uniformly for 1+|n| <= |r|^(1/4); the exceptional integers and both signs of Im r are handled. Isolated ambient common zeros cannot contain the image of a nonconstant holomorphic curve, including at ramification points. Connected cone cluster sets restricted to the countable exceptional set together with zero and infinity are singletons, so the three limit cases exhaust the singular-measure carrier. The growth estimate handles the zero and infinite limits, while the real-E exclusion handles every finite nonzero limit without amplitude lower bounds there. Finally, the Cayley localization has the correct kernel, positive compactly supported measure, bounded complementary contribution, and cone correspondence. Applying the cited cone theorem to Lz, Lw and h eliminates all common singular mass on the original circle, including atoms and singular continuous parts. No critical errors, gaps, or hard-prohibition violations were found. The proof establishes the claimed conditional measure conclusion without asserting interface existence, endpoint moments, or obstacle uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
