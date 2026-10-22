# Paired radiation at joint infinity: the exact sheet obstruction

Historical author candidate, 2026-10-21. The complete diagnostic was subsequently
accepted as **fact_id f783607d295976c1** in the authorized serialized gate, with
verdict correct and no errors or gaps. The exact accepted text is retained in
`M_paired_radiation_statement.md` and `M_paired_radiation_proof.md`; this file
preserves the prior candidate and history ledger. The result proves neither an
original-cover endpoint moment nor a counterexample to physical uniqueness.

The accepted source interface used when applying this calculation to the
original surface is fact_id **0e9e4b0317bb0e20**. The independently accepted
balance fact **e4c1af8963ee1d40** is background, not a premise of the calculation.
Nothing below replaces the original selected component, its canonical R, its
cover, or its arrival measure.

## 1. Statement and its two different uses

Fix k>0, d in S^1, an admissible smooth connected planar obstacle D with
connected complete boundary Gamma and exterior, and a0 in D. Identify the
physical plane with C. Let U=p+s be its actual sound-soft total field for the
coefficient-one incident wave p(x)=exp(ik d.x), let q=partial_nu U on the
COMPLETE Gamma, and use positive arclength ds. The fixed density q is never
adjusted. Write d=(cos alpha,sin alpha), lambda=(ik/2)e^(-i alpha),
eta=(ik/2)e^(i alpha), and p(z,w)=exp(lambda z+eta w).

Let K be any compact subset of C\{0} and 0<delta<pi/2. For

    h in K, |arg r| <= pi/2-delta, |r| sufficiently large,
    z=a0+r h, w=bar(a0)+r/h,
    b=a-a0, b_h(a)=(b/h+bar(b)h)/2,

let xi_a(r,h) be the square root of (z-a)(w-bar(a)) satisfying xi_a/r -> 1.
All roots and logarithms used here are the analytic determinations obtained
near the positive real r axis; principal Log r is used on this right sector.
Define the following full source integrals for each integer n:

    P_n(r,h)=(i/4) integral_Gamma
        [(1-n) H_0^(1)(k xi_a)-n H_0^(2)(k xi_a)] q(a) ds,
    M_n(r,h)=(-i/4) integral_Gamma
        [n H_0^(1)(k xi_a)+(n+1) H_0^(2)(k xi_a)] bar(q(a)) ds.     (1)

Here H_0^(1), H_0^(2) are the usual outgoing and incoming Hankel functions
continued on these specified determinations. The letter M_n in (1) names a
source factor; it does not name an endpoint measure.

Put

    A(h)=integral exp(-ik b_h(a)) q(a) ds,
    B(h)=integral exp(+ik b_h(a)) q(a) ds,
    C(h)=integral exp(-ik b_h(a)) bar(q(a)) ds,
    Dhat(h)=integral exp(+ik b_h(a)) bar(q(a)) ds,
    tau=kr-pi/4.

These are holomorphic functions on C\{0}, with the entire original source
retained. Uniformly for h in K and r in the sector,

    P_n M_n = [ n(1-n)e^(2i tau) A C
                 +(1-n^2) A Dhat -n^2 B C
                 -n(n+1)e^(-2i tau) B Dhat ]/(8 pi k r)
               + O_K,delta((1+|n|)^2 e^(2k|Im r|)/|r|^2).       (2)

The constant is independent of the integer n. At n=0 the stronger estimate is

    P_0 M_0 = A Dhat/(8 pi k r)+O_K,delta(|r|^(-2)).             (3)

For a point on the SAME actual surface in fact 0e9e4b0317bb0e20, if its
coordinates are as above and its ACTUAL canonical logarithm satisfies

    R=2 Log r+2 pi i n,                                         (4)

then its two source equations are precisely

    p(z,w)=P_n(r,h),    p(z,w)^(-1)=M_n(r,h).                    (5)

In particular actual common zeros with n=0 cannot have arbitrarily large
|r| in this fixed compact directional region. For every actual common zero
in the stated region, (2) also implies, after increasing a constant,

    sqrt(|r|) <= C_K,delta (1+|n|) exp(k|Im r|).                 (6)

No restriction to n=0, compactness of h on the whole original surface, or
control of its original harmonic measure is asserted.

The distinction in (2) is substantive even for an ACTUAL fixed q. There
exists a real unit direction theta, represented by h_theta=e^(i beta), with

    d.theta != 0,   A_theta:=A(h_theta) != 0,
                   B_theta:=B(h_theta) != 0.

For each fixed positive integer n, define the nonzero constant

    c_n=-i n(n+1) B_theta bar(A_theta)/(8 pi k),
    t_j=pi j/k,

and choose one argument phi_n of c_n. The exact scalar equation

    P_n(r,h_theta) M_n(r,h_theta)=1                              (7)

has a simple root r_j^(n) for every sufficiently large integer j, with

    r_j^(n)=t_j+phi_n/(2k)
               +(i/(2k))log(t_j/|c_n|)+O_n(log j/j).             (8)

Every sufficiently late one of these roots FAILS both individual equations
in (5). More precisely,

    |P_n(r_j^(n),h_theta)|^2
              -> n |B_theta|/[(n+1)|A_theta|] in (0,infinity),   (9)

whereas |p(z_j,w_j)| tends to zero or infinity according to the sign of
d.theta. Negative integer sheets have the conjugate family of product
roots; these also fail (5).

The points in (7)--(9) are tests of the **scalar product weakening** in the
ambient source-separated product. They are not claimed to lie on the
selected component S or to have its canonical R. In fact their failure of
(5) prevents that conclusion. No new obstacle, density, incidence, or
matching physical data is constructed.

## 2. Exact identification of the canonical sheet

Use J,E,E^c,l_a,l_a^* exactly as defined in fact 0e9e4b0317bb0e20. Since the
two coordinates lie outside a large circle containing the complete source,
the normalized logarithms are

    l_a(z)=Log(1-b/(r h)),
    l_a^*(w)=Log(1-bar(b)h/r).

They tend uniformly to zero on Gamma as |r| grows with h in K. The analytic
root in section 1 is

    xi_a=r exp((l_a(z)+l_a^*(w))/2).

For the chosen sector and all sufficiently large r its logarithm satisfies
2 Log xi_a=2 Log r+l_a+l_a^*. Thus (4) gives, on the actual lift,

    R+l_a+l_a^*=2 Log xi_a+2 pi i n.                            (10)

The Y_0 power series, with its logarithmic coefficient kept, gives

    E(xi_a^2)-J(xi_a^2)(2 Log xi_a)/(4pi)
                          =(i/4)H_0^(1)(k xi_a),
    E^c(xi_a^2)-J(xi_a^2)(2 Log xi_a)/(4pi)
                          =(-i/4)H_0^(2)(k xi_a).

Changing the displayed total logarithm by 2pi i n subtracts
(in/2)J_0(k xi_a) in BOTH formulas. Using
2J_0=H_0^(1)+H_0^(2) gives exactly the two kernels in (1).
Integrating against q and bar q in the accepted full source identities
proves (5). This derivation does not divide by an entire source transform,
and it does not drop its possible zeros.

The integer n is locally constant only on a patch with these fixed
reference logarithms. No constancy is asserted through an entire returning
path. Replacing R by 2Log r would delete the term just derived.

## 3. Uniform Hankel estimate and applicability of the reference

The sole special-function asymptotic needed is: for fixed k>0 and any
0<epsilon<pi/2,

    H_0^(1)(k u)=sqrt(2/(pi k)) u^(-1/2)
                    exp(i(ku-pi/4))(1+O_epsilon(|u|^(-1))),
    H_0^(2)(k u)=sqrt(2/(pi k)) u^(-1/2)
                    exp(-i(ku-pi/4))(1+O_epsilon(|u|^(-1)))      (11)

uniformly as |u|->infinity with |arg u|<=pi/2-epsilon. The root u^(-1/2)
uses the same sectorial logarithm in both formulas. The errors in (11) are
relative to their OWN displayed exponential, including when it is small.

Source: Gergő Nemes, *Error bounds for the large-argument asymptotic
expansions of the Hankel and Bessel functions*, arXiv **1606.07961v2**,
2 March 2017, Theorem **1.5**, Appendix A equations (A.1)--(A.2), and
Proposition **B.1**. The exact needed part of Theorem 1.5 says: if N is a
nonnegative integer, nu is real, and |nu|<N+1/2, then the remainder defined by

    K_nu(v)=sqrt(pi/(2v)) e^(-v)
            [sum_(l=0)^(N-1) a_l(nu)v^(-l)+R_N^K(v,nu)]

satisfies

    |R_N^K(v,nu)| <= |a_N(nu)| |v|^(-N)
       sup_(s>=1)|Lambda_(N+max(0,1/2-|nu|))(2vs)|,
                         |arg v|<3pi/2,

where Lambda_p(v)=v^p e^v Gamma(1-p,v), with compatible analytic
continuations. Proposition B.1 bounds |Lambda_p(v)| by 1 for
|arg v|<=pi/2 and by |csc(arg v)| for pi/2<|arg v|<pi.

Taking N=1, nu=0, a_1(0)=-1/8, and v=+/-iku proves the relative O(1/|u|)
bound in (11). Indeed both rotated arguments stay at least epsilon away
from the negative real axis. Appendix A supplies exactly the Hankel-to-K
conversion, including its square root and phase. The proof of Theorem 1.5
uses its integral remainder and nonnegative hypergeometric kernel to take
the terminant supremum; the required sector bound in B.1 follows directly
from its integral (B.3) and the lower bound for |1+t/v|. These arguments
and definitions have been read, not inferred from a theorem-search snippet.

The arXiv page lists v2 as latest when checked this round; a targeted
correction search found no relevant correction. DLMF 10.8.E2 independently
checks the exact logarithmic sign, and 10.17.E5--E7 and E13--E15 check (11)
and its sectors. The 10.17.E14 historical erratum is already incorporated
in the accessed DLMF version. We do not use an uncorrected error formula.

Expand the finite-source distance uniformly on K:

    xi_a^2=r^2-2r b_h(a)+|b|^2,
    xi_a=r-b_h(a)+O_K(1/r).                                    (12)

Compactness of Gamma and K bounds b_h and the remainder, as well as their
exponentials. Substitution of (12) in (11) therefore yields

    integral H_0^(1)(k xi_a) q ds
       =c r^(-1/2)e^(i tau)[A(h)+O_K,delta(1/r)],
    integral H_0^(2)(k xi_a) q ds
       =c r^(-1/2)e^(-i tau)[B(h)+O_K,delta(1/r)],                (13)

where c=sqrt(2/(pi k)). The two corresponding formulas for bar q have
C,Dhat in place of A,B. The estimates are absolute errors inside the
brackets; they do not assume that any angular amplitude is nonzero.

Multiplying the two linear combinations in (1), using (13), gives (2).
The four terms arise respectively from outgoing/outgoing, outgoing/incoming,
incoming/outgoing, and incoming/incoming products. At n=0 there is only
one outgoing/incoming product, so its exponentials cancel exactly and the
sharper error in (3) follows. Equation (6) follows by absolute values in
(2) or directly in (13), since the amplitudes are bounded on K.

## 4. An allowed real direction for the same actual source

For |h_theta|=1, b_h(a)=theta.(a-a0) is real. Consequently

    C(h_theta)=bar(B_theta),
    Dhat(h_theta)=bar(A_theta).                                (14)

The angular function A_theta is real analytic: differentiating its
compact source integral also gives a holomorphic extension in complex beta.
It is not identically zero. To justify the latter with the original
normalization, the actual scattered field s=-integral_Gamma
(i/4)H_0^(1)(k|x-a|)q(a)ds has far field

    F(theta)=-c_k exp(-ik theta.a0) A_theta,
    c_k=exp(i pi/4)/sqrt(8 pi k).

If every A_theta were zero, every angular Fourier coefficient of F would
vanish. Outside a circle enclosing D, the same coefficient of the outgoing
Helmholtz field s solves its scalar Bessel equation and is a constant
multiple of H_m^(1)(kr). Its constant is fixed by that far-field
coefficient, so it is zero for each signed integer m. Fourier completeness
on each circle gives s=0 in that exterior. Analytic unique continuation
in the connected physical exterior gives s=0 throughout it. Its boundary
trace would force p=0 on Gamma, contradicting the nowhere-zero plane wave.
This is the elementary radiation-uniqueness argument, applied to the
original field; no new scattering experiment is being invoked.

Thus A_theta has at most finitely many zeros on the real direction circle.
B_theta=A_(-theta) has the same property. Excluding these two finite sets
and the two perpendicular directions d.theta=0 gives a theta with all the
properties in section 1.

## 5. Exact product-only roots on every nonzero sheet

Fix this theta and a positive integer n. On a region

    Re r -> +infinity,
    Im r=(log(Re r))/(2k)+O(1),                               (15)

the distance expansion and all four formulas (13) hold uniformly, including
on fixed small neighborhoods. Inserting (14) in (2), and using
e^(-2i tau)=i e^(-2ikr), shows

    P_n(r)M_n(r)-1 = c_n e^(-2ikr)/r -1 + E_n(r),
    |E_n(r)| <= C_n/|r|                                      (16)

on each bounded-width region of the form (15). Here and below h_theta is
suppressed. The incoming/incoming term supplies c_n. The two mixed terms
are O(1/r); the outgoing/outgoing term is smaller; the full asymptotic
error in (2) is O(1/r) because e^(2k Im r)=O(|r|) in (15).

First solve the elementary comparison equation exactly. Fix
log c_n=log|c_n|+i phi_n and put

    u_j=t_j+(i/(2k))(log t_j-log c_n).

For a sufficiently large constant L_n, the map

    T_j(r)=t_j+(i/(2k))(Log r-log c_n)

maps the closed disk |r-u_j|<=L_n log(t_j)/t_j into itself for all
sufficiently large j. In fact |u_j-t_j|=O_n(log t_j), so the difference
Log r-log t_j is O_n(log(t_j)/t_j) throughout that disk; this proves the
mapping assertion after choosing L_n. Its derivative is i/(2kr), whose
modulus is less than 1/2 there for large j. Successive iterations are
therefore Cauchy uniformly and give its unique fixed point rho_j. This
argument proves the needed fixed-point assertion directly.

The fixed-point equation implies

    c_n e^(-2ik rho_j)/rho_j=1,
    rho_j=u_j+O_n(log j/j).                                   (17)

Let f_j(r)=c_n e^(-2ikr)/r-1. At rho_j,

    f_j'(rho_j)=-2ik-1/rho_j.

On a fixed small disk about rho_j, f_j'' is uniformly bounded, because
c_n e^(-2ik rho_j)/rho_j=1 and the disk radius is fixed. It follows that
on |r-rho_j|=L/|rho_j|,

    |f_j(r)| >= k L/|rho_j|

for every fixed L and all sufficiently large j. On that circle (16) gives
|E_n(r)|<=2C_n/|rho_j|, after enlarging C_n once. Choose L>2C_n/k.
Rouche's theorem then gives exactly one zero of P_nM_n-1 in this disk,
counting multiplicity. The same derivative estimate, or comparison with
the linear term, shows that f_j has exactly one zero there. Hence the
zero r_j^(n) of the full product is simple and differs from rho_j by
O_n(1/j). Equations (17) and (8) follow. These disks are disjoint for
large j, so the roots form an infinite family.

At such a root the first source factor in (13) is dominated by its
incoming part:

    P_n(r_j)=(-in/4)c r_j^(-1/2)e^(-i tau_j)
                             [B_theta+O_n(1/r_j)].             (18)

Indeed the outgoing term divided by the displayed term is O_n(1/r_j).
Equations (8) and (17) give e^(2k Im r_j)/|r_j| -> 1/|c_n|.
Taking the squared modulus in (18) proves (9).

On the same ray the original plane is

    p(z_j,w_j)=exp(ik d.a0) exp(ik(d.theta)r_j).

Its modulus is exp(-k(d.theta)Im r_j), which tends to zero if d.theta>0
and to infinity if d.theta<0. It therefore cannot equal (18) for large j.
Since the two source factors have product exactly one, the other plane
equation also fails there.

For n>0 and real theta, direct conjugation of (1) gives

    P_(-n)(bar r,h_theta)=bar(M_n(r,h_theta)),
    M_(-n)(bar r,h_theta)=bar(P_n(r,h_theta)).                    (19)

The root functions xi_a conjugate because the coefficients of their
squared-distance polynomial are real. Thus conjugating the positive-sheet
roots proves the stated negative-sheet conclusion, including failure of
the individual plane equations.

## 6. What this pays and the original remaining step

The reference-sheet product exclusion (3) is a valid restriction on ACTUAL
source points wherever its stated compact directional region and actual
integer apply. Its cancellation survives exponentially large or small
opposite Hankel factors because their errors are relative as in (11).

It does not extend unchanged to nonzero sheets. The precise terms that
defeat that extension are

    n(1-n)e^(2i tau) A C,
    -n(n+1)e^(-2i tau) B Dhat.                                (20)

They arise from the full -in J/2 correction in BOTH original source
equations. They are not discarded by multiplying the two equations.
Section 5 proves that this defect is not just a loose absolute-value
estimate: the complete actual-source scalar product really has infinitely
many remote roots on every nonzero fixed sheet.

This only invalidates using the product equation alone as an exclusion.
It leaves open a proof that keeps both individual equations, the actual
component, the varying direction, and all sheet transitions. The explicit
product roots themselves do NOT satisfy those conditions.

For the current original-cover task, no estimate has been obtained for the
finite-radius Poisson function u_(r,T) at the artificial boundary, or for
its subsequent terminal event. In particular there is no new bound on

    E_B(T)=liminf_j integral_(A_(B,r_j)) u_(r_j,T) d omega_(B,r_j)

from fact 0e9e4b0317bb0e20. The variables r_j in that accepted formula are
disk radii and are unrelated to the complex radial roots in section 5.
The two notions of radius must not be interchanged.

To turn a paired-radiation argument into such a bound one still needs an
actual-source control of direction/sheet transport on the SAME S, while
retaining (5). A fixed sector expansion supplies none of that harmonic
arrival information. The Green-weighted transport denominator and signed
high-level flux in the previous complete report remain unpaid. C010 also
remains unpaid even if that moment is later proved.

## 7. Historical comparison and reading ledger

All history below was read at fixed tree
`a3331d9111f12cbdccee1ec8171929016b26866d` of the supplied mirror.

- R002 `results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md`, full: already
  keeps the exact physical kernel, two opposite planes, and logarithmic
  deck action. Its fixed-one-coordinate square-root growth is not new here.
- R004 `results/math/M_NO_AFFINE_COMMON_COMPONENT_002_v2.md`, full: preserves
  the actual-source affine exclusion and its elementary radiation proof.
  The scalar product roots above are isolated points, not affine common
  components, so there is no conflict with that reviewed result.
- R004 `results/lanes/R004_A_SOURCE_CONSTANT/GLOBAL_PHASE_RESONANCE_004.md`,
  full: its surviving interior resonance prevents replacing equality of
  entire source transforms by equality of the boundary densities. No such
  replacement is made here.
- R008 `results/frozen/MAIN_003/PERSONAL_DERIVATION_003.md`: full text was
  read in the preceding round; this round re-read the finite-base mechanism
  and sections 3--4 and 7. It already retains actual n in the full fiber
  equations and their product. Its one-coordinate-at-infinity norm bound is
  not a new result. The present calculation instead keeps the separated
  Hankel phases at balanced joint infinity and supplies exact product-only
  roots. The historical infinity attempt is author-level; its finite-base
  theorem retains its later reviewed scope.
- R008 A001's old global defect argument was read for comparison only. Its
  withdrawn finite-corner shortcut is NOT imported; the later reviewed
  R008 finite-base theorem is the retained baseline.
- R002 X1 `NONLINEAR_SECTORIAL_BRANCHES_012.md` and
  `FIXED_SECTOR_INTRINSIC_SYSTEM_016.md`, full: these concern finite contact
  sectors and metric compatibility, not the large-r radiation expansion.
  They do not supply the missing global end restriction.
- Nemes arXiv1606.07961v2: saved in `downloads/` with text extracted once.
  Read (1.1)--(1.4), remainder/terminant definitions, (1.22), Theorem1.5,
  Lemma3.1 and the proof of the required bound (1.26) using Lemma3.3,
  AppendixA(A.1)--(A.2), and PropositionB.1 with its proof. Matlas grounded
  the exact Theorem1.5 statement. DLMF sections10.8,10.11 and10.17 were also
  checked, with the definitions, sector restrictions and recorded erratum.

The original candidate used no computation, verifier run, auxiliary source, or
physical counterexample construction. Its subsequent single native verification
accepted fact f783607d295976c1; no mathematical computation or physical construction
was added.
