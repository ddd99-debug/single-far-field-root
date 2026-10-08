# The bracket-zero branch: exact actual test and unresolved sign

AUTHOR_RESEARCH. SAME J034/v1. M003_ACTUAL_FOCAL_CHAIN_TO_ATTACK.md was read FULL after explicit sharing. This file does not assume its proposed division/support lemmas. It supplements ACTUAL_FOCAL_TEST_002 rather than replacing or silently editing it.

## 1. The exceptional branch is a separate physical statement

Write Q=Q_j, A=A_j, E=Q^*-Q_- at one of the actual t=5/4 or t=3 walls. All three are entire by file002. If A A_--A^* A_-^*=0 and actual stationarity Q A+Q^* A^*=0 hold with A!=0, elimination gives

    Q Q_-=Q^* Q_-^*.                                      (16)

The required additional input is therefore a failure of (16) for at least one actual wall. A and E being analytic focal transforms does not by itself exclude (16).

Since E^*=-E_-, substituting Q^*=Q_-+E into (16) gives the EXACT equivalent identity

    Q E=Q^* E^*,                                          (17)

with no division or lost zeros. To verify: the difference of the right and left products in (16) is Q E+Q_- E_-+E E_-=Q E+Q^* E_-=Q E-Q^* E^*.

E is nonzero for each actual wall. Indeed its coefficient (11) of file002 is nonzero for every sufficiently large n, since S_n(t)>0, H_n(t)!=0 and kappa_n!=0. Hence its actual analytic inverse density is nonzero and the same endpoint proof as (10) gives exact imaginary type c for E as well.

Where division is legitimate, define W=Q/E^* and then extend meromorphically across the zeros. Equations (16)–(17) say exactly

    W^*=W,     W(z)+W(-z)=1.                              (18)

Conversely (18), together with Q=E^*W, implies the required correction relation and (16), if all products extend. Thus the exceptional branch asks whether the actual quotient has a real meromorphic odd part about 1/2. A generic type inequality or the already proved exponential growth of Q_n/kappa_n does not answer this. This diagnostic is not a claim that an arbitrarily chosen W is a physical normal.

## 2. A complete actual signed moment, including its obstruction

Let ell_n(t)=H_n'(t)/H_n(t), and

    D_n(t)=S_n'(t)-S_n(t)ell_n(t),   Q_n=kappa_n D_n.

Both S_n(t) and S_n'(t) are real, Im ell_n=c/[P(t)|H_n(t)|^2]>0, and kappa_n^2=epsilon_n |kappa_n|^2. Orthogonality and parity give the full moment

    J(t)=int_-1^1 Im[Q_t(u)Q_t(-u)]du
        =sum_n epsilon_n Im(Q_n^2)
        =-(2c/P(t)) sum_n |kappa_n|^2 S_n(t)
             [S_n'(t)-S_n(t)Re ell_n(t)]/|H_n(t)|^2.       (19)

This retains all actual coefficients, with no freely chosen two-phase field. The sum converges absolutely by the proved coefficient decay. By file002's Gårding estimate and regular radial comparison, every sufficiently high-n summand in the last sum is strictly positive. Hence the complete high-mode tail of J is strictly negative.

The low contributions have NOT been shown to have that sign. Even the radial plane projection S_n(t) may have changed sign or its logarithmic derivative may defeat the displayed real factor at low n. Wronskian positivity only gives Im ell_n>0. It does not give the sign of S_n(t)[S_n'(t)-S_n(t)Re ell_n]. No uncontrolled computation of those fixed low modes or discarded tail is used here. Accordingly (19) does not establish J(t)!=0 at either t1 or t2.

A nonzero value of J at either actual wall would exclude (16), but J=0 would NOT prove (16); pointwise identity requires every real test weight. Thus a vanished or uncomputed scalar moment cannot be treated as stationarity. No sphere signed-moment result is applied.

## 3. Why independent modal sign weighting is not a physical repair

For a real axial normal speed v=M_t w, the exact shape pairing uses

    W_nm=int_-1^1 w(u)S_n(u)S_m(u)du.

If this multiplication matrix were diagonal for all n,m, completeness implies w S_0=constant*S_0. The ground state S_0 is strictly positive on (-1,1), by the elementary Sturm ground-state variational argument and ODE uniqueness. Thus w is constant almost everywhere and, for smooth w, everywhere. Therefore a nonconstant real wall multiplier cannot independently assign diagonal high-mode weights while deleting every cross term. This is an exact obstruction to the proposed mode-by-mode repair; it does not exclude cancellations available to a full nonconfocal physical control.

Removing finitely many low-low products by moment constraints is also insufficient: infinitely many mixed low-high products remain in the same full physical pairing. A finite projection is not an implemented wall control or a full-tail sign certificate.

## 4. Joint common-source simplification, not an independent-source choice

Let r_jn=conjugate(H_n(tj))/H_n(tj). From the actual R and Q coefficients,

    A_jn/Q_jn=-8 pi^2 i [conjugate(r_2n)-conjugate(r_1n)]. (20)

The ratio is merely notation for the exact coefficient product; all Q_jn are nonzero. Since Q_jn/conjugate(Q_jn)=r_jn, the self term cancels in the pointwise REAL projection. With V_1=sum Q_1n conjugate(r_2n)S_n and V_2=sum Q_2n conjugate(r_1n)S_n,

    G_1= 8 pi^2 M_1^-2 Im(Q_1 V_1),
    G_2=-8 pi^2 M_2^-2 Im(Q_2 V_2).                       (21)

Every mode product remains in (21). The phases may be written V_1=sum conjugate(Q_1n)exp(2i Delta_n)S_n and V_2=sum conjugate(Q_2n)exp(-2i Delta_n)S_n. These are unitary spectral rotations of the conjugate actual normals, not positivity-preserving pointwise maps. (21) is a stronger actual-source simplification than two independently chosen adjoints, but no sign lower bound follows when the full phase spectrum crosses favorable and unfavorable arcs. The current work has not bounded that actual phase spectrum sufficiently to resolve the physical sign.

## Concrete researched boundary

Files001–003 provide the full real response/norm interface, actual analytic inverse densities and their exact complex growth, an exponential obstruction to a focal inverse for Q, and the exact residual/static sign tests. They do not provide a favorable nonconfocal direction with useful size. The nonzero-bracket route still needs its global quotient/real-support argument; even if it succeeds, (16) remains a distinct branch. The first new physical inequality required at that branch is a source-specific signed whole-wall moment or equivalent argument for these actual Q_j. The high-mode sign in (19) and arbitrary modal reweighting do not supply it.

No claim here is a conditional theorem resolving stationarity, an actual counterexample to nonstationarity, or a new CB/SC exclusion. This is the exact point at which the tested focal support mechanism fails to deliver the requested useful full response. A subsequent carrying proof must close this physical branch, not merely improve an abstract type lemma.
