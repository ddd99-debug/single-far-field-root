# Operator midrun X derivation: whole-row inverse and the full first resonant block

Status: UNVERIFIED OPERATOR DERIVATION, not a new native fact. This is a continuation calculation USING actual accepted fact9186596065d1c965 at its exact circular/local scope. The fixed midrun packet was fully read, but its webpage calculations are not acceptance premises. Original stage, actors and14:21:05.888300UTC cutoff unchanged.

## 1. Exact conventions checked against the accepted statement

theta=kappa s; primes denote s derivatives; kappa>0, alpha=pi/3 or2pi/3, eta=cos(3alpha)=+/-1, zeta=sin(alpha)>0. Every wall coefficient and V_j is an ORDINARY Taylor coefficient (factorial denominators already included).

    D=a_2-eta a_1<0, b=-8D/(kappa^3 zeta)>0,
    L=kappa^2(partial_theta^2+1/4), c_j=8(j+1)(j+2)/(kappa zeta),
    T_j=L-c_j D=kappa^2(partial_theta^2+alpha_j^2),
    alpha_j^2=1/4+b(j+1)(j+2).
    T_n A=0, n in3N, m=alpha_n in N,
    lambda=-kappa^2 b(n+1)(n+2), J_n=k^2+lambda.

This lambda is the accepted statement's scalar LA/A, not a shifted Fourier eigenvalue. Write Lambda_(j,ell)=kappa^2(alpha_j^2-ell^2) for the latter to avoid collision. A has BOTH independent complex channels +/-m; no reality condition is imposed on A.

## 2. Fixed-shift WHOLE-ROW inverse, complete proof and kernel boundary

Fix an integer R!=0 (R is the order shift, not the wall's angular shift). On every true leading resonance row, for any integer q and signed mu in{m,-m},

    Lambda_(n+R,mu+q)/kappa^2
       =b R(2n+R+3)-2mu q-q^2.                              (X1)

Suppose such n tend to infinity. Then sqrt(b) is irrational. For completeness, if sqrt(b)=a/c in lowest positive integer terms,
(2cm-a(2n+3))(2cm+a(2n+3))=c^2-a^2.
If the right side is nonzero it has only finitely many integer factor pairs. If zero, a=c=1 and2m=2n+3 is impossible. This repeats the old C076 arithmetic argument solely to discharge the precise hypothesis, not as a standalone spectral project.

Put delta_R=dist(R sqrt(b),Z)>0. For sufficiently large resonant n with n+R>=0,

    alpha_(n+R)-m
      =b R(2n+R+3)/(alpha_(n+R)+m) ->R sqrt(b).
    dist(alpha_(n+R),Z)>=delta_R/2.

For EVERY ell in Z, using alpha_(n+R)>0 and replacing ell by|ell|,

    |alpha_(n+R)^2-ell^2|
      >=(delta_R/2)(alpha_(n+R)+|ell|)
      >=(delta_R sqrt(b)/4)n

after increasing the finite threshold. Thus the entire target row is invertible and

    ||T_(n+R)^(-1)|| <=4/[kappa^2 delta_R sqrt(b)n].         (X2)

The bound holds in normalized L2(T,dtheta/(2pi)), every identical Fourier Sobolev norm on domain/range, and every identical analytic norm
||f||_(A_tau)^2=sum_ell exp(2tau|ell|)|f_hat(ell)|^2,
because the multiplier and weights are diagonal. This does NOT assume finite support for the forcing.

For R=0, KEEP Pi_n onto e_(+m),e_(-m). Compatibility is Pi_n F=0, and
    B=G_n F+Pi_n B, ||G_n||=1/[kappa^2(2m-1)].
Finite exceptions for R!=0 are also handled with their ACTUAL full kernel and zero-mode compatibility; no division by a zero eigenvalue. Constants and thresholds depend on fixed b,R,kappa. Nothing here is uniform for growing R; genuine later resonant rows are retained.

## 3. Full g forcing, not just one mode

The accepted complete next row is

    T_(n+3)B=F_0 A+C_n[g''A+2g'A'-4g J_n A/(n+1)],
    C_n=2n(n+4)/(kappa eta zeta(n+3)), g=g_2-g_1.

For a single INPUT channel A_mu and coefficient g_hat(q), its output atmu+q is exactly

    B_(mu+q)|g =
      C_n [ -2mu q-q^2+4b(n+2)-4(k/kappa)^2/(n+1) ]
          /[6b(n+3)-2mu q-q^2] g_hat(q) A_mu.              (X3)

This is precisely the accepted formula, not a new fifth-wall expansion. Along the infinite-resonance hypothesis, mu=sigma m, sigma=+/-1, for each FIXED integer q,

    (kappa eta zeta/n) B_(mu+q)|g / A_mu
      ->2(4b-2sigma q sqrt(b))/(6b-2sigma q sqrt(b))g_hat(q).

For a nonzero g_hat(q), numerator and denominator limits are nonzero because sqrt(b) is irrational. This is the individual linear input-output coefficient; contributions from both channels and coincident frequencies must still be added. There is no assertion that each actual solution realizes arbitrary leading data.

## 4. The COMPLETE rotational background has a real leading cancellation

It is not enough to bound g forcing and silently omit F_0. Let Delta_d=d_2-d_1, K0=(k/kappa)^2 and Q_n=(n+4)(n+5). Substitute the actual lambda into the accepted background. Straight polynomial division gives

    t_1=kappa^3 b n(3n+5)/8,

    Z=-kappa^6 b/128 [
        3b n^2+(3b+2)n-18b-6
       +((144b-6K0)n+360b+120)/Q_n ],

    3kappa lambda n a_1(3n+13)/(16Q_n)
      =-3kappa^3 b a_1/16 [
           3n^2-5n+30-(144n+600)/Q_n ].

These identities can be checked by multiplying by Q_n: the relevant numerators are
3n^4+22n^3+45n^2+26n and
3b n^4+(30b+2)n^3+(69b+12)n^2+(42b-14-6K0)n.

Use eta a_2=a_1+eta D and D=-kappa^3 zeta b/8 in
R_0=-n Delta_d+(a_1+eta a_2/2)t_1-eta zeta Z
       +3kappa lambda n a_1(3n+13)/(16Q_n).

The n^2 coefficients CANCEL EXACTLY. The surviving coefficient is

    R_0=n R_1+O(1),
    R_1=-Delta_d+15kappa^3 b a_1/8
                       +eta zeta kappa^6 b(1-b)/64.         (X4)

The O(1) has the explicit constant
-45kappa^3 b a_1/8-3eta zeta kappa^6 b(3b+1)/64,
plus the two rational remainders displayed above. This retains both quartic walls, all seventh coefficients and the k-dependent remainder. The sixth-wall contribution is zero for the proved degree reason V_(n+1)=0, not a deletion.

Therefore F_0=O(n^2), and the actual BACKGROUND coefficient in B is

    B_bg=[-4Q_n R_0/(3eta kappa^3 zeta b(n+3)^2)] A,
    (B_bg/A)/n ->
       4Delta_d/(3eta kappa^3 zeta b)
                -5a_1/(2eta zeta)-kappa^3(1-b)/48.          (X5)

This diagonal O(n) term must be ADDED to the q=0 part of(X3). It may cancel for special actual coefficients; no universal cancellation is asserted. A diagonal background cannot by itself cancel a fixed nonzero shifted output from one channel. Full mixtures and all later compatibilities still matter.

## 5. A precise weighted estimate for the complete first resonant block

Let G_j(tau)=sum_q exp(tau|q|)|q|^j|g_hat(q)|, j=0,1,2, finite under an explicit angular regularity assumption on g. For smooth g the tau=0 sums are finite; a positive tau is EXTRA unless actual analyticity with sufficient strip is established. Weighted convolution and ||A'||_(A_tau)=kappa m||A||_(A_tau) give

    ||g'' A+2g'A'-4g J_n A/(n+1)||_(A_tau)
      <= [kappa^2 G_2+2kappa^2 m G_1
                         +4|J_n|G_0/(n+1)]||A||_(A_tau).

Apply(X2) with FIXED R=3 and retain F_0:

    ||B||_(A_tau)
      <= C/n [ |F_0|+|C_n|
           (kappa^2 G_2+2kappa^2 m G_1+4|J_n|G_0/(n+1)) ]
           ||A||_(A_tau)
      <= C' n [1+G_0+G_1+G_2]||A||_(A_tau).                (X6)

The constants depend on the fixed geometry,k,b,tau and the finite threshold; they do not depend on n along the large true resonance rows. For each finite exceptional row replace inverse by its reduced inverse, impose Pi F=0, and retain an arbitrary Pi B until later constraints determine it.

This is an estimate on the ACTUAL B multiplying H_(n+3) in the accepted ordinary Taylor coefficient V_(n+3)=A P_3+B H_(n+3). No factorial renormalization is hidden. P_3 and the other polynomial pieces are still present. On a real transverse circle of radiusrho, this B term contributes rho^(n+3)B sin((n+3)phi); comparing it with the leadingrho^n A shows the available upper bound n rho^3. Dividing B byn would change the coefficient norm and does not itself make the physical reconstruction compact.

## 6. Full-recursion interface and the first missing estimate

The exact complete recursion remains the accepted proof(9)-(11):

    Delta_perp V_j=-k^2 V_(j-2)
      -sum_(ell=0)^(j-2-n)(ell+1)kappa^ell X^ell L V_(j-2-ell),
    V_j(v_i)=-[t^j]sum_(l<j)V_l(theta,tv_i+f_i(theta,t)w_i).

At EVERY transverse resonant j retain the two-ray compatibility and its free H_j amplitude; later equations constrain it. The fixed-shift whole-row estimate cannot be iterated as if every increasing shift had the same constant. Nor does(X6) prove divergence: it is an upper bound; correlated cancellations and free amplitudes remain.

The existing max2 round9 is already addressing the full exact-wall support cone/majorant. This note supplies the stronger exact first-block inverse and full background accounting to that SAME investigation. First unpaid synthesis estimate: a bound uniform in truncation degree on the complete normal/angle weighted sequence, including all free later kernels and nonlinear wall composition, which reconstructs a genuine field on a specified fluid neighborhood. Radius dependence on n, the endpoint versus interior analytic issue, and fixed-space membership remain unpaid. No compact relation space, general-X producer or physical source realization is inferred.

A mature combined local estimate can be author-checked and submitted at its exact scope. This operator note has not been independently verified or submitted. No second author task, optional standalone spectral project or physical counterpair construction is opened.
