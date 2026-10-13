# B2 continuation01 — first phase-breaking resonant origin

AUTHOR CANDIDATE IN PROGRESS. No native submission. The prior complete body,
including section 10 and Appendix A, is preserved byte-for-byte in
`frozen_prior/PROOF.md`; this file is the new principal mathematical body.

## First saved identities

Use B1's actual periodic wall-adapted frame, angle alpha=p*pi/q in lowest
terms, homogeneous transverse sections P_j, and H_j=Im(X+iY)^j. At EVERY
resonant degree j in q*N the exact reconstruction has the form

    P_j=R_j F_(j-2)+B_(1,j) C_j+A_j H_j.

The scalar A_j is the new resonant coordinate; all operators and geometric
coefficients are real. At nonresonant degrees use the full B1 formula (2.5).
Consequently there are finite real differential operators Q_(d,j) such that

    P_d=sum_(j<=d, q|j) Q_(d,j) A_j,  Q_(j,j)A=A H_j,
    L_j A_j= -sum_(h<j, q|h) T_(j,h) A_h =: f_j.        (I)

Here L_j is precisely B1's complete first-resonance operator; T_(j,h) is
the degree-(j+q) defect of the complete reconstructed h-origin column.
All lower states, k terms, metric derivatives, and wall-composition terms
remain in T. Neither f_j nor the independent homogeneous coordinates may
be dropped.

On wall 1, with its original unit normal and graph parameter t,

    [t^(j-1)]q_1=j A_j + sum_(h<j) S_(j,h) A_h,         (II)

with real finite differential operators S. Taking every s derivative makes
this a triangular equivalence between ALL mixed (s,t) source jets and ALL
resonant amplitude derivative jets. A rank-one statement about A_n alone
is therefore inadequate.

For a regular finite transport Y'=B Y+f, B real, the full exterior matrix is

    W=Im(conj(Y)Y^T),
    W'=BW+WB^T+Im(conj(f)Y^T+conj(Y)f^T).              (III)

When the earlier rows are included as state variables, their forcing is
part of a block lower triangular REAL homogeneous system, not discarded.
The full W then satisfies W'=BW+WB^T. New origin coordinates are part of
the state and can make W nonzero even when an earlier diagonal block has
rank one. A complete derivation and first nonzero source coefficients follow.

The direct human override has been read: the old wallclock cutoff is
cancelled in this same Stage08; the current subscription/native hardlimit/
user stop remains controlling. max36 owns native review. This helper has no
submission or descendant authority.

## 1. Scope, notation, and the statement being proved

Throughout the rest of this manuscript write Q for the denominator of
alpha=p*pi/Q, with 0<p<Q and gcd(p,Q)=1; q_i denotes the actual unit-normal
source on wall i. All coefficients are smooth and periodic in arclength s.
We use only the exposed common-fluid quadrant and the original own-fluid
Dirichlet fields. The physical hypotheses are those of frozen_prior sections
1 and 5: the same fixed k,d, coefficient-one plane, outgoing scattered
fields, complete original smooth walls and connected own exteriors. No
analytic wall or convergence of a normal Taylor series is required.

The new candidate has three parts.

1. At every curve point the complete mixed source jets on either wall and
   the complete resonant-amplitude derivative jets have the SAME real span
   in C. The first rank-two origin is identified pointwise, including at
   singular transport coefficients, and gives an explicit nonzero source
   current derivative. A later independent phase cannot be hidden among
   the real lower-state forcing.
2. For every finite regular portion of the complete hierarchy, the whole
   real and imaginary state has an exact exterior-square transport. Keeping
   the next forced row gives an explicit monodromy obstruction on each
   possible origin, stronger than testing the leading periodic kernel alone.
3. At an orthogonal loop with nowhere-zero twist, that next-row obstruction
   contains a computed nonzero fifth-wall-jet moment. A condition on these
   complete, geometry-determined obstructions forces the entire compatible
   periodic source tower to have real dimension at most one, excluding the
   actual physical two-phase pair. This is an additional geometric condition,
   not a consequence asserted for every CB pair.

All three parts remain author candidates. The precise old boundary
finite-order proof is frozen in Appendix A of the prior body; the new
algebra below does not promote B1 or R2 advice to native accepted status.

## 2. Full finite reconstruction, including every resonant coordinate

Let T=gamma', and use B1's periodic wall-adapted normal frame

    e2=nu1, e1=(nu2+cos(alpha)nu1)/sin(alpha),
    T'=kappa1 e1+kappa2 e2,
    e1'=-kappa1 T+tau e2, e2'=-kappa2 T-tau e1.

Set y=(X,Y), rho=kappa.y, h=1-rho,
J=-Y partial_X+X partial_Y, D=partial_s-tau J and beta=D rho.
The fiber rays vi and rotated normals wi are

    v1=(1,0), w1=(0,1),
    v2=(cos alpha,sin alpha), w2=(-sin alpha,cos alpha).

Thus the material-outward normal at C is w1 on wall 1 and -w2 on wall 2.
Write the actual wall graphs as y=t vi+f_i(s,t)wi, with
f_i=sum_(a>=2) f_(i,a)(s)t^a as smooth jets. Factorials are included in f_(i,a).

The metric is h^2 ds^2+(dX-tau Y ds)^2+(dY+tau X ds)^2. Direct inversion
and the divergence formula give

    Delta=Delta_perp-h^-1 kappa.grad+h^-2 D^2+h^-3 beta D. (2.1)

For P_l the transverse homogeneous section of degree l, expansion of the
real coefficients gives Delta_perp P_j=F_(j-2), where

    F_(j-2)=sum_(l=2)^(j-1) rho^(j-l-1) kappa.grad P_l
      -sum_(l=2)^(j-2) (j-l-1)rho^(j-l-2)D^2 P_l
      -sum_(l=2)^(j-3) binom(j-l-1,2)rho^(j-l-3)beta D P_l
      -k^2 P_(j-2).                                    (2.2)

Zero or empty terms are omitted. P_0=P_1=0: both zero wall traces kill the
constant term and both transverse gradients, and the curve trace kills the
s derivative. This is also obtained directly from the common own-fluid jet.

Define g_i(d,a)=[t^d](f_i(s,t)/t)^a, including g_i(d,0)=1 for d=0 and zero
otherwise. Then the complete required ray values are

    B_(i,j)=-sum_(l=2)^(j-1) sum_(a=1)^min(l,j-l)
                    g_i(j-l,a) (partial_wi^a P_l)(vi)/a!. (2.3)

For F=sum F_a X^(j-2-a)Y^a let R_jF=sum c_a X^(j-a)Y^a be the right inverse
of Delta_perp with c0=c1=0 and

    c_(a+2)=[F_a-(j-a)(j-a-1)c_a]/[(a+2)(a+1)].          (2.4)

Let C_j=Re(X+iY)^j, H_j=Im(X+iY)^j. At a nonresonant j use

    P_j=R_jF+B_(1,j)C_j
       +[B_(2,j)-(R_jF)(v2)-cos(j alpha)B_(1,j)]
                                                    H_j/sin(j alpha). (2.5)

At a resonant j in Q*N use instead

    P_j=R_jF+B_(1,j)C_j+A_j H_j.                        (2.6)

Here A_j is retained as a new independent coordinate, even if earlier rows
have a constant phase. The missing second-wall condition at this degree is

    Rcal_j=integral_0^alpha sin(j theta)F_(j-2)(cos theta,sin theta)dtheta
                   -j[B_(1,j)-cos(j alpha)B_(2,j)]=0.   (2.7)

Indeed the restriction p_j(theta) solves p_j''+j^2 p_j=F; integration by
parts gives the boundary expression in (2.7). Its vanishing is equivalent
to the second ray value in (2.6). We may use (2.5)--(2.6) as a linear
reconstruction even off compatibility, while retaining each Rcal_j as a
separate residual. For an actual jet every one of these residuals vanishes.

Induction in d now gives finite REAL differential operators Q_(d,a) with

    P_d=sum_(a<=d, Q|a) Q_(d,a) A_a,
    Q_(a,a)A=A H_a.                                   (2.8)

Every differentiation of a geometric coefficient in a composition is part
of the composition. No unknown older load occurs in this definition: to
compute one column Q_(d,a), set A_a=A, all other resonant coordinates zero,
and apply (2.2)--(2.6) finitely through degree d. This is symbolic definition
and proof by induction, not a convergence or arbitrary-source assertion.

At degree j+Q the residual is therefore exactly

    L_j A_j +sum_(a<j, Q|a) T_(j,a) A_a=0.              (2.9)

T_(j,a) is defined by applying (2.7) at degree j+Q to the a-column of
(2.8). L_j is precisely B1's first-resonance operator, with its normalization
unchanged. Setting all previous origins zero reduces (2.9) to L_j A_j=0;
otherwise the ENTIRE right side

    f_j=-sum_(a<j)T_(j,a)A_a                            (2.10)

is present. Each T includes the k^2 term, all curve/frame derivatives, all
products in the two wall substitutions, and the residual of every lower
nonresonant reconstruction. The new coordinate A_(j+Q) cannot affect (2.9).

## 3. Exact passage to BOTH original unit-normal sources

Let Psi_i(s,y)=wi.y-f_i(s,vi.y). On wall i put

    h_i=1-kappa.(t vi+f_i wi),
    lambda_i^2=1+(f_i,t)^2
       +h_i^-2[f_i,s+tau(t+f_i f_i,t)]^2.               (3.1)

This is |grad Psi_i|^2. For example D Psi_i=-f_i,s-tau(t+f_i f_i,t),
while its two transverse gradient components are -f_i,t and 1. Since the
trace of U_i is zero, its differential on the wall is proportional to
dPsi_i. The proportionality coefficient is partial_wi U_i. Consequently

    q_i(s,t)=sigma_i lambda_i(s,t)
               (partial_wi U_i)(s,t vi+f_i(s,t)wi),
    sigma_1=1, sigma_2=-1.                             (3.2)

This formula uses the actual unit normal and smooth actual wall, including
all metric factors. No field is continued through material. lambda_i is a
real smooth positive factor with lambda_i(s,0)=1 (in fact 1+O(t^2)).

Write lambda_i=sum lambda_(i,v)t^v and q_i=sum b_(i,d)t^d. Finite Taylor
multiplication in (3.2) gives the explicit all-degree map

    b_(i,d)=sigma_i sum_(l=2)^(d+1) sum_(a=0)^(l-1)
      sum_(v=0)^(d-l+1) lambda_(i,v)
      *g_i(d-l+1-v,a) (partial_wi^(a+1)P_l)(vi)/a!.      (3.3)

Terms with impossible g indices are zero. Combining (3.3) with (2.8) gives,
at every resonant j,

    b_(i,j-1)=gamma_(i,j) A_j
                       +sum_(a<j)S_(i;j,a)A_a,
    gamma_(1,j)=j, gamma_(2,j)=-j cos(j alpha).          (3.4)

All S are the finite real operators explicitly defined by (3.3). Both
diagonal gamma values are nonzero because Q divides j. Nonresonant source
coefficients are real differential combinations of earlier origins too.

**Complete jet equivalence.** At each fixed s0,

    span_R{partial_s^u partial_t^v q_i(s0,0): u,v>=0}
       =span_R{A_j^(u)(s0): Q|j, u>=0}.                (3.5)

One inclusion follows directly from (2.8),(3.3). For the reverse inclusion
start with j=Q in (3.4) and differentiate arbitrarily in s. Induct on j;
every earlier amplitude derivative is already in the source span, and the
real nonzero constant gamma_(i,j) lets us solve for every A_j^(u). The
factor (j-1)! relating b_(i,j-1) to partial_t^(j-1)q_i is real and nonzero.
This proves the assertion for EACH wall, not only for a single chosen
source coefficient. Only finite steps are used for any derivative recovered.

The frozen finite-boundary-order argument implies that these spaces have
dimension two for the actual physical pair at every s0. If their dimension
were at most one, one constant real phase of q_i would have zero full wall
jet; the real collar PDE would make that real phase of U_i flat at a boundary
point, impossible for the given plane in its connected own exterior.

## 4. The first phase-breaking origin at ANY curve point

This part does not divide by any transport coefficient. Work at s0 and let
z=s-s0. Equalities of z Taylor series below mean identities of smooth jets;
no convergence is asserted. By (3.5), there is a smallest admissible n whose
amplitude has a nonzero z jet. There is also a smallest admissible m>=n for
which the derivatives of all amplitudes through m span C over R.

### 4a. Two phases already occur in the n-origin

Suppose m=n. Rotate by a single constant phase so that the first nonzero
coefficient of A_n(z)=a(z)+i b(z) is real. Let

    a(z)=a_h z^h+O(z^(h+1)),
    b(z)=b_l z^l+O(z^(l+1)), h<l, a_h b_l!=0.            (4.1)

The existence of finite l follows from rank two of this one amplitude jet.
Earlier amplitudes are flat at s0. The coefficient of t^(2n-2) in the
s component of the source-current form kappa_i=Im(conj(q_i)dq_i) is, as a
z jet,

    [t^(2n-2)]kappa_(i,s)
       =gamma_(i,n)^2 Im(conj(A_n)A_n')
       =gamma_(i,n)^2(l-h)a_h b_l z^(h+l-1)
                                           +O(z^(h+l)). (4.2)

It is nonzero. In particular the mixed derivative with t order 2n-2 and
s order h+l-1 is explicitly nonzero, including its ordinary factorials.
This finds the second phase among derivatives ALONG the curve without
mistaking q_i|C=0 for phase locking on the wall.

### 4b. The first new phase occurs at a later origin m>n

All amplitude derivatives through m-Q now lie in one real line at s0.
Rotate that line to R. The imaginary parts of all those amplitudes are
flat at s0. Put

    a=Re A_n, b=Im A_m,
    a(z)=a_h z^h+O(z^(h+1)),
    b(z)=b_l z^l+O(z^(l+1)), a_h b_l!=0.                (4.3)

The real lower-state terms in (3.4) contribute no imaginary z jet before
t^(m-1). Hence the first nonzero t coefficient in the transverse-current
component, as a z jet, is exactly

    [t^(n+m-3)]kappa_(i,t)
       =gamma_(i,n)gamma_(i,m)(m-n)a(z)b(z),             (4.4)
    [t^(n+m-2)]kappa_(i,s)
       =gamma_(i,n)gamma_(i,m)[a b'-b a'].               (4.5)

All lower t coefficients have zero z jet. In particular

    partial_s^(h+l) partial_t^(n+m-3)kappa_(i,t)(s0,0)
       =(h+l)!(n+m-3)! gamma_(i,n)gamma_(i,m)
                                      (m-n)a_h b_l !=0. (4.6)

These are complete first-origin coefficients: later origins cannot alter
them, and all lower origins are included and proved unable to cancel them.
They are valid at zeros of a or b and at singular points of L_j. They need
not be the first NONZERO TOTAL-DEGREE term if higher t coefficients have
fewer s zeros; no claim of that stronger ordering is needed or made.

The equation obeyed by this first new imaginary origin is also exact. Taking
the imaginary z jet of (2.9) gives

    J_(s0)^infinity(L_m b)=0,                            (4.7)

because every earlier imaginary amplitude is flat and every coefficient is
real smooth. Thus the new phase enters through a homogeneous FORMAL local
solution at its first origin. It is not manufactured by an omitted complex
forcing term. At later degrees the imaginary forcing is generally nonzero
and must be kept. At a regular point of an order-r_m equation, (4.7) implies
l<=r_m-1: if the first r_m data vanished, successive differentiated equations
would make all data vanish. At singular points no such bound is claimed.

This completes a pointwise classification across ALL two-dimensional source
jets in arbitrary smooth rational-angle geometry. Without an added geometric
obstruction, (4.2) or (4.4) is the precise source current which defeats the
attempt to infer full rank one from a leading phase relation.

## 5. Full forced exterior-power transport on a regular loop

Suppose the finitely many L_j under consideration have actual orders r_j>=1
and nowhere-zero highest coefficients c_(j,r_j) on the loop. Put
Y_j=(A_j,...,A_j^(r_j-1))^T. Equation (2.9) is

    Y_j'=B_jY_j+e_(r_j) f_j/c_(j,r_j).                  (5.1)

The last row of B_j is -(c_(j,0),...,c_(j,r_j-1))/c_(j,r_j). Earlier
derivatives appearing in f_j can be eliminated EXACTLY by differentiating
their already valid equations. Induction on the origin index expresses
every such derivative in the earlier states. This yields a real block lower
triangular matrix Bcal_J for the finite state Y=(Y_Q,...,Y_J):

    Y'=Bcal_J Y,
    (Bcal_J)_(j,j)=B_j.                                (5.2)

This is a homogeneous equation only because the complete older state is
part of Y. No source has been set equal to zero. The reduction is finite at
every cutoff, although differential orders and coefficient sizes can grow.

Writing Y=X+iZ with X,Z real, let

    W=XZ^T-ZX^T=Im(conj(Y)Y^T).

The product rule proves

    W'=Bcal_J W+W Bcal_J^T,
    W(s)=Phi_J(s) W(0) Phi_J(s)^T,                     (5.3)

where Phi_J'=Bcal_J Phi_J and Phi_J(0)=I. Phi_J is invertible, so the rank
of W (zero or two for this physical two-phase state) is preserved. If one
keeps an individual row rather than the whole state, its correct equation is

    W_j'=B_jW_j+W_jB_j^T
              +Im(conj(fvec_j)Y_j^T+conj(Y_j)fvec_j^T), (5.4)
    fvec_j=e_(r_j) f_j/c_(j,r_j).

For a mixed block W_(a,b) every lower coupling survives:

    W_(a,b)'=B_a W_(a,b)+W_(a,b)B_b^T
       +sum_(h<a) C_(a,h)W_(h,b)
       +sum_(h<b) W_(a,h)C_(b,h)^T.                    (5.5)

Thus W_(n,n)=0 at a leading row does not imply W=0. The first nonzero
mixed block can be supplied by a later homogeneous coordinate at the initial
point, and the full real evolution preserves it.

On a regular whole loop the two global possibilities are especially sharp.
If the first complex profile A_n has independent real and imaginary
functions, their initial states are independent and W_(n,n) is nonzero
everywhere. If they are dependent, one CONSTANT phase rotation makes A_n
real on the whole loop. Let m>n be the first origin with Im A_m not
identically zero. Then a=A_n and b=Im A_m solve the two homogeneous
equations L_n a=0, L_m b=0; their complete states never vanish. All earlier
imaginary rows are zero. The mixed block is

    W_(n,m)=Y_n^real (Y_m^imag)^T,                     (5.6)

which is nonzero at EVERY point. Real parts of later amplitudes and all their
forced terms cannot cancel this block. Formulas (4.4)--(4.6) provide its
physical original-source trace even where a(s) or b(s) vanishes. The first
vanishing orders satisfy h<=r_n-1 and l<=r_m-1 there.

B1's complete coefficient calculation gives the regular order r_j=Q-1
when tau is nowhere zero for even Q, or when

    G_alpha=(-1)^p sin(alpha)kappa1
             +(1-(-1)^p cos(alpha))kappa2
             +2[(-1)^p f_(2,2)-f_(1,2)]

is nowhere zero for odd Q. The precise leading coefficients are those of
B1(3.1)--(3.2); their finite-sum proof and R2's reconstruction were read.
The transport proof above only needs actual regularity of the displayed
finite operators. Where it fails, sections 2--4 remain valid undivided;
one cannot cross an arbitrary zero set by a companion-matrix formula.

## 6. The next forced row gives a NEW geometry test on every origin

Let n be a possible first origin and put m=n+Q. Through these two origins
the complete equations are

    L_n A_n=0,
    L_m A_m=-T_(m,n)A_n.                               (6.1)

No earlier amplitudes survive for a field with first origin n. Assume these
two equations are regular on the whole loop. Reduce the second equation by
the first as in section 5 to obtain

    Y_n'=B_nY_n,
    Y_m'=B_mY_m+C_(m,n)Y_n.                            (6.2)

All derivatives in T_(m,n) are included in C_(m,n); they are not replaced
by a bound or discarded. With Phi_j(0)=I and M_j=Phi_j(L), set

    V_n=M_m integral_0^L Phi_m(s)^(-1)
                                C_(m,n)(s)Phi_n(s) ds. (6.3)

Variation of constants gives the exact two-row periodic conditions

    (I-M_n)x=0,
    (I-M_m)y=V_n x.                                    (6.4)

Define the surviving first-origin subspace

    K_n^+= {x in ker(I-M_n):
             ell^T V_n x=0 for all ell in ker((I-M_m)^T)}. (6.5)

This definition is an explicit finite-dimensional test of the geometric
ODEs, not an assumed estimate. The elementary identity
Range A=(ker A^T)^perp proves that (6.5) is exactly the necessary and
sufficient condition for a leading periodic profile to extend through this
NEXT forced row. It does not assert extension through all later rows.

For the real vector space V spanned by the two actual physical phases,
filter by vanishing of all earlier transverse sections on the WHOLE loop.
The first-section map at n is injective on the corresponding quotient, and
now has image in K_n^+, rather than merely ker(I-M_n). The filtration
eventually vanishes by the carried finite-boundary-order lemma. Hence

    2=dim_R V <=sum_(n in Q*N) dim_R K_n^+.             (6.6)

For this all-degree assertion and the next criterion, every admissible L_n
is required to be regular on the whole loop as specified above. The
undivided hierarchy, rather than this criterion, is used otherwise.

The same proof applies to the entire real vector space of compatible smooth
periodic formal towers: if the sum in (6.6) is at most one, that space has
dimension at most one. A nonzero tower has a first nonzero section by the
well-ordering of transverse degree. Therefore the explicit condition

    sum_(n in Q*N) dim_R K_n^+ <=1                     (6.7)

forces FULL source-tower rank at most one via (3.3), and excludes the actual
same-plane equal-data pair. This is strictly a geometry CONDITION to check.
Unlike the old leading-kernel test, it keeps the next forced obstruction.
We do not assert (6.7) for arbitrary geometry, nor bound the sum by the
number of origins inspected in a finite calculation.

The highest new wall jet in this test is explicit at every rational angle.
T_(m,n) is the residual at degree n+2Q of the reconstructed n-column. Only
the direct first shift of P_n in (2.3) can contain f_(i,2Q+1). Thus

    T_(n+Q,n)=n(n+2Q)[f_(1,2Q+1)-f_(2,2Q+1)] I
                                  +T_(n+Q,n)^old,      (6.8)

where T^old uses wall jets only through order 2Q, with all their necessary
s derivatives. The sign follows from
cos((n+2Q)alpha)cos(n alpha)=1. This is not a guessed principal term:
P_(n+2Q-1) uses wall jets at most 2Q, and the PDE source at the final
degree uses only those earlier sections, so no other term contains the
displayed new wall coefficient.

For clarity, changing just this formal wall-jet difference by Delta(s),
while holding all lower coefficients fixed, changes (6.3) by exactly

    delta V_n=-n(n+2Q) M_m integral_0^L
       Phi_m^-1 e_(r_m) [Delta/c_(m,r_m)] e_1^T Phi_n ds. (6.9)

This is algebraic coefficient dependence, not a construction or search for
physical pairs. It identifies a concrete term which the full next-row
compatibility sees and the leading transport does not see at all.

## 7. Explicit orthogonal-loop test and its fifth-wall-jet moment

Now take Q=2, alpha=pi/2, and tau nowhere zero in the SAME frame as above.
Put

    d3=f_(1,3)+f_(2,3),
    psi(s)=integral_0^s d3(t)/tau(t) dt,
    a_n^scale=n(n+2)/(n+1), n=2,4,6,... .

The exact first-row equation in this normalization is

    L_n A=a_n^scale[ tau A'+(tau'/2+(n+1)d3)A].         (7.1)

This is the accepted e134 transport in the swapped wall-adapted axes:
its old twist is -tau, and its (beta1-beta2)/6 is d3. Its degree-n
harmonic changes by a nonzero real constant, irrelevant to the equation.
It also follows directly from (2.2)--(2.7) through degree n+2; the
curvature and quadratic-wall terms cancel as in that complete proof.

A nonzero periodic leading amplitude exists only when psi(L)=0. This is
the old cubic-jet period condition, not claimed as new. Suppose it holds.
Normalize the real positive periodic homogeneous solution by h_n(0)=1:

    h_n(s)=sqrt(|tau(0)|/|tau(s)|) exp[-(n+1)psi(s)].    (7.2)

Every possible first profile is C h_n. Its next forced row is

    L_(n+2) A_(n+2)=-C T_(n+2,n)h_n.                  (7.3)

Dividing by the ACTUAL nonzero leading coefficient and the periodic
integrating factor, then integrating once around the loop, proves that
this row has a smooth periodic solution if and only if

    C O_n=0,
    O_n=integral_0^L [T_(n+2,n)h_n]
                         /[c_(n+2,1) h_(n+2)] ds,
    c_(n+2,1)=(n+2)(n+4)tau/(n+3).                    (7.4)

This is also (6.5) with scalar diagonal monodromies equal to one. It is
independent of a periodic change of particular solution: adding such a
change replaces T h_n by T h_n+L_(n+2)v, whose integral in (7.4) is the
period of (v/h_(n+2))', namely zero.

To compute O_n there are exactly four transverse steps: start with
P_n=h_n H_n; determine P_(n+1) by (2.5); determine P_(n+2) by (2.6) with
A_(n+2)=0; determine P_(n+3) by (2.5); apply (2.7) at n+4. The old first
residual vanishes by (7.1). This procedure retains the entire forced
column and every lower geometric coefficient, including k^2.

By (6.8), and since h_n/h_(n+2)=exp(2psi), the exact decomposition is

    O_n = [n(n+3)/(n+2)] J5 + R_n,
    J5=integral_0^L exp(2psi)
                    [f_(1,5)-f_(2,5)]/tau ds,          (7.5)
    R_n=integral_0^L [T_(n+2,n)^old h_n]
                           /[c_(n+2,1)h_(n+2)] ds.     (7.6)

R_n is completely specified by the preceding finite recursion with the
displayed fifth-jet term subtracted; it uses only the curve/frame, k, and
wall jets through order four. No estimate or sign of it is assumed. The
coefficient n(n+3)/(n+2) is strictly nonzero. Thus (7.4) is a genuine new
full-row necessary condition, not the old condition psi(L)=0 in disguise.

Define the real numbers determined by those lower jets

    lambda_n=-(n+2) R_n/[n(n+3)].                      (7.7)

**Proved conditional geometric exclusion.** If tau is nowhere zero,
psi(L)=0, and

    #{n in 2*N: J5=lambda_n} <=1,                      (7.8)

then no original pair in this geometric class has the same complete far
field for the fixed unit plane. Under the same condition the complete
periodic source tower has real dimension at most one. To prove this, each possible first
real origin has one-dimensional leading kernel and must satisfy O_n=0 by
(7.4). Condition (7.8) leaves at most one such origin. Subtracting two
independent compatible towers with the same leading coefficient would
produce a later first origin, which (7.8) forbids. Two actual phases are
independent by the unit-plane asymptotic, giving the contradiction.

More precisely, if a hypothetical physical pair survives, there are distinct
even n<m and NONZERO real constants A,B such that its two first real
profiles after a constant phase rotation are A h_n and B h_m, and necessarily

    J5=lambda_n=lambda_m.                             (7.9)

This strengthens the old orthogonal-loop condition by a full next-row
resonance test. It does not prove that the numbers lambda_n are distinct,
that (7.8) holds for every geometry, or that an equality in (7.9) realizes
a physical field. No origin, root, donor or physical pair is being searched.

## 8. A second explicit rank-collapse certificate at curved third angles

For Q=3, let the full finite operator (2.9) be

    L_n=c_(n,2) partial_s^2+c_(n,1)partial_s+c_(n,0),
    c_(n,2)=n(n+3)G_alpha/[8(n+1)(n+2)].               (8.1)

Suppose G_alpha is nowhere zero, and the REAL geometrically computed
function v_n=c_(n,0)/c_(n,2) satisfies

    v_n<=0 on C for every n in 3*N,
    at most one n has v_n identically zero.            (8.2)

Here c_(n,0)=L_n1 is explicitly obtained by the three finite steps of
section 2 with A=1, so (8.2) is a coefficient sign condition with all
geometry retained. It requires no planar curve or vanishing twist.

A real periodic solution of a''+b_n a'+v_n a=0 is zero if v_n is not
identically zero, and is constant if v_n=0. Here is a direct proof which
does not require a zero drift period. If a is not identically zero and
has a positive maximum M, let w=M-a>=0. At a maximizing point w=w'=0,
and

    w''+b_n w'+v_n w=v_n M<=0.

On a sufficiently short interval, multiplication by the positive integrating
factor for b_n and two integrations show w cannot become positive from
these zero data: w(t)<=C integral_0^t (t-u)w(u)du implies w=0 by taking a
short interval where C t^2<1. The same argument works backwards, or use
the reversed coordinate. Thus the set where a=M is open and closed, so
a is a positive constant and v_n=0. If the solution has no positive value,
apply the argument to -a. This proves the claim. For v_n=0 the same
argument, or integrating a'=C exp(-integral b_n), gives only constants
under periodicity.

Therefore (8.2) leaves at most one one-dimensional leading periodic kernel.
Cancellation of that first real profile excludes every second origin,
including any later forced amplitude: its FIRST imaginary row is homogeneous
by (2.9). Full source rank collapses by (3.5), contradicting the actual
physical field. This is another sufficient geometric certificate, not an
assertion that arbitrary third-angle geometry satisfies the sign condition.

## 9. Actual progress and the remaining general arrow

The first phase is now followed through the full resonant tower, rather than
through one leading amplitude. Section 4 identifies the unavoidable second
origin at each curve point and prints its nonzero original-source current
jet. Section 5 shows exactly how all lower forcing appears in exterior-power
transport. Section 6 supplies the complete next-row obstruction for every
rational angle, and section 7 isolates its nonzero newest wall term in a
fully explicit orthogonal-loop integral. Conditions (6.7), (7.8) or (8.2)
are proved sufficient to collapse the entire source tower and hence exclude
the physical pair in their stated scopes.

The FIRST unpaid general arrow is now concrete: show for arbitrary allowed
geometry that the actual second phase cannot survive the complete sequence
of forced periodic extension conditions, or use an additional original-field
identity to rule out that survival. Neither the leading coefficient sign,
the first homogeneous kernel, nor the fact kappa_i|C=0 provides it. In the
orthogonal regular subclass the unclosed specific alternative is (7.9),
together with every still-later forced row. We have not proved it impossible.

General X, N, CB and SC remain OPEN. All source identities are identities of
the original unit-normal densities, and every continuation is within actual
fluid. There was no mathematical computation, descendant, native submission,
protected-file edit, external message or publication by this helper.
