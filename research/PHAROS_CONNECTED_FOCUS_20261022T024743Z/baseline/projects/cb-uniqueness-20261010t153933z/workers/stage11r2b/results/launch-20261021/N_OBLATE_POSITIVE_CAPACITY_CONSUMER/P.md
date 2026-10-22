# Complete proof of the conditional positive-capacity-core consumer

execution_backend: PHAROS. AUTHOR_UNVERIFIED. No fact_submit.
The two complete earlier proofs below are internal sections of this one
proof, with local symbols and equation labels. They are reproduced in
full, including their actual source conventions and scope boundaries.
No GM proof_attempt is an accepted predecessor. The new integration
follows both modules and derives every additional geometry/competitor
step. Native predecessor: f0504a2b98a31670, parts 2 and 4 only.

<!-- BEGIN MODULE_Z_PROOF -->
# Complete author proof: confined zero-volume cores and original sources

Execution backend: PHAROS. Status: AUTHOR_UNVERIFIED.
This proof keeps all new steps inside one object. No unverified sibling
lemma is used as a predecessor, and no native acceptance is claimed.

The notation and quantifiers are exactly those of S.md. The C043
phase032 foundation and its compactness proof are the methodological
baseline. The changed limiting argument is proved below rather than
attributed to its Mosco theorem. Precise historical access and reading
scope appear in SOURCE_SCOPE.md.

## 1. Fixed Sobolev space and whole-wall zero extension

For an individually smooth one-sided B, an H^1 function on its exterior
has zero inner trace if and only if its extension by zero to B belongs
to H^1 across the wall. In a flattened wall chart this is the
one-dimensional H^1 slice statement: the two traces of an ambient H^1
function agree; conversely, piecewise H^1 functions with equal traces
have distributional first derivatives equal to their piecewise first
derivatives, because the interface term is their trace difference.
Integration against smooth tests, a finite partition of unity, and
the individual smooth change of coordinates give the assertion on
the whole compact wall. Thus its zero extension has gradient zero
inside B, exterior gradient outside, and the norm specified in S.md
is exactly the physical exterior H^1 norm. This is not an extension
operator for arbitrary, nonzero-trace exterior functions.

V_B is closed in H: strong H convergence implies L^2 convergence on B,
so the condition of vanishing there passes to the limit. All outer
traces are now taken from the SINGLE ball D_L. Its trace bound and
compact embedding H^1(D_L)->L^2(D_L) have constants independent of B.
One can obtain these fixed-ball statements by a finite flattening and
reflection construction at S_L, followed by the one-dimensional trace
inequality and Fourier truncation on a fixed cube. For compactness,
the squared L^2 tail above Fourier frequency N is at most N^-2 times
the squared H^1 bound. No boundary chart for a varying B occurs in
this compactness argument.

We will also use the corresponding outer zero-extension statement:
if v in H^1(D_L) has gamma v=0, extension by zero outside D_L belongs
to H^1(R^3), and its weak gradient is the zero extension of grad v.
The same trace/gluing proof at the fixed sphere establishes it.

## 2. Full outgoing sphere operator, with every harmonic degree

This subsection gives the exact fixed-frequency foundation, including
its compact remainder, rather than an estimate for a truncated problem.
Let e_lm(L omega)=Y_lm(omega)/L, where Y_lm is orthonormal for ordinary
area on S^2. Equivalent sphere Sobolev norms are

    ||phi||_{H^s(S_L)}^2
       =sum_lm (1+l(l+1)/L^2)^s |phi_lm|^2.

The outgoing solution of the radial equation in degree l is

    h_l(z)=exp(iz) sum_{j=0}^l
       i^(j-l-1) (l+j)!/[2^j j!(l-j)!] z^(-j-1).          (2.1)

Substitution into h''+2h'/z+[1-l(l+1)/z^2]h=0 gives this finite
recursion, with leading outgoing coefficient (-i)^(l+1).
For positive real z, writing h_l=j_l+i y_l, the radial equation
gives (z^2(j_l y_l'-j_l' y_l))'=0. The leading real sine and cosine
coefficients of (2.1) at infinity fix its value to one. Hence

    j_l y_l'-j_l' y_l=1/z^2,
    h_l(z)!=0,
    Im(k h_l'(kL)/h_l(kL))=1/[k L^2 |h_l(kL)|^2]>0.       (2.2)

All low degrees are included in this strict positivity statement.

To check the high-degree operator bound and compactness, reverse the
finite polynomial (2.1). For l>=1,

    h_l(z)=-i(2l-1)!! z^(-l-1) exp(iz) b_l(z),
    b_l(z)=sum_{m=0}^l (-iz)^m/m!
             product_{h=0}^{m-1} 2(l-h)/(2l-h).           (2.3)

The products are in [0,1]. Their distance from one is at most
m(m-1)/(2l), since each factor is 1-h/(2l-h), and the sum of these
h/(2l-h) is at most m(m-1)/(2l). For m>l the missing coefficient
is bounded by m^2/l. Summing m^2 Z^m/m! gives, uniformly on |z|<=Z,

    b_l(z)=exp(-iz)+O_Z(1/l).

Cauchy estimates on the disk of radius Z+1 give the same bound for
each fixed derivative on |z|<=Z. In particular, for high l,
b_l is nonzero there and b_l'/b_l=-i+O_Z(1/l). Therefore

    t_l=-(l+1)/L+k(i+b_l'(kL)/b_l(kL)),
    t_l+(l+1)/L=O_{k,L}(1/l).                            (2.4)

Together with the finite nonzero low denominators, this proves that
T_k is bounded H^(1/2)->H^(-1/2). Define the static operator T_0 by
the multiplier -(l+1)/L. Then R_k=T_k-T_0 is compact between these
trace spaces: truncation through degree N is finite rank, and (2.4)
bounds the norm of its omitted tail by C/(N+1)^2.

For clarity, the exact outgoing realization of boundary trace phi is

    E_k phi(t omega)=sum_lm phi_lm h_l(kt)/h_l(kL)
                                      Y_lm(omega)/L,   t>L.   (2.5)

On any fixed annulus, (2.3) bounds the high-degree ratios by
C(L/t)^(l+1), and their first radial derivatives by that expression
times C(l+1). Integrating the squared radial/tangential terms up to
the sphere gives a bound by C sum_lm(l+1)|phi_lm|^2; low degrees are
finite in number. Consequently the partial sums converge in H^1 on
bounded exterior annuli up to S_L, with trace phi and conormal T_k phi.
Away from the sphere the same estimates give every fixed derivative.
They represent the outgoing solution; alternatively Green representation
on a slightly larger sphere gives its usual outgoing asymptotic.

These formulas also prove the only Rellich implication used below.
An outgoing homogeneous solution outside a sphere has an expansion
s(t omega)=sum_lm a_lm h_l(kt)Y_lm(omega). In FF4 normalization its
coefficient of Y_lm in F is exactly
4pi(-i)^(l+1)a_lm/k. In (2.5), a_lm=phi_lm/[L h_l(kL)].
Zero complete far field forces EVERY coefficient to vanish, hence
the field vanishes outside the sphere. Analytic unique continuation
then propagates equality wherever the relevant common domain is
connected. No finite collection of moments is substituted for FF4.

## 3. A fixed coercive form and the complete compact remainder

Define on the full H, before choosing any B,

    a_0(u,v)=integral_D_L grad u dot grad conjugate(v)
                    -<T_0 gamma u,gamma v>,
    c(u,v)=-k^2 integral_D_L u conjugate(v)
                    -<R_k gamma u,gamma v>.

Then a=a_0+c, and

    a_0(v,v)=||grad v||_2^2
                 +sum_lm (l+1)/L |(gamma v)_lm|^2.       (3.1)

This positive Hermitian form is equivalent to the H norm. For the
lower bound, a contrary sequence with H norm one and a_0 energy
tending to zero has a strongly L^2 convergent subsequence and weakly
H^1 convergent limit. Its gradient is zero, so it is constant on the
ball. Its trace is zero, because (3.1) controls the L^2 sphere trace
and the trace map is weakly continuous. The constant is zero. Strong
L^2 convergence and the vanishing gradients contradict H norm one.
The upper bound is the fixed trace theorem. Thus, for fixed c_0>0,

    a_0(v,v)>=c_0 ||v||_H^2.                             (3.2)

The operator C:H->H' associated with c is compact: its volume part
factors through the compact embedding into L^2, and its boundary
part is gamma' R_k gamma with R_k compact by (2.4).

One obtains the full fixed Gårding estimate

    Re a(v,v)>= (c_0/2)||v||_H^2-C_G||v||_{L^2(D_L)}^2,  v in H. (3.3)

Here is a justification that its constants are independent of V_B.
For each eta>0, compactness of C implies
|c(v,v)|<=eta||v||_H^2+C_eta||v||_2^2. If this failed, homogeneous
normalization would give H-unit vectors with L^2 norms tending to
zero and |c(v,v)|>eta. Their weak H limit is zero, so compactness
gives Cv->0 in H', a contradiction. Take eta=c_0/2 in (3.2).
This proves (3.3) on the ambient ball itself. Every V_B inherits it.

Restriction of a_0 to any closed V_B is coercive. Its Riesz operator
is an isomorphism; composition of A_B with its inverse is identity
plus compact on V_B. Such an operator is Fredholm of index zero:
finite-rank approximation of the compact operator gives index zero,
and the usual approximate-null-vector compactness argument gives
closed range and a finite-dimensional kernel and cokernel. Thus
injectivity of A_B will also give surjectivity onto its ENTIRE anti-dual.

## 4. Individual injectivity and the exact original-p load

Suppose v in V_B and a(v,w)=0 for every w in V_B. Taking w=v and
using (2.2) yields

    0=-Im a(v,v)=sum_lm Im t_l |(gamma v)_lm|^2.

All summands are nonnegative, and every coefficient Im t_l is strictly
positive. Hence gamma v=0. Extend v by zero outside D_L, calling the
result v^0. Section 1 makes it an ambient H^1 function. For any
psi in C_c^infinity(G_B), its restriction to D_L is in V_B.
The variational equation and T_k gamma v=0 give

    integral_R3 (grad v^0 dot grad conjugate(psi)
                             -k^2 v^0 conjugate(psi))=0.

This also treats tests crossing S_L: it proves the zero exterior
extension glues with the correct conormal, rather than inferring
a Cauchy condition from zero trace alone. Thus v^0 solves Helmholtz
on connected G_B and vanishes on the open region outside D_L.

The constant-coefficient unique continuation used here has a direct
analytic basis. If (Delta+k^2)w=0 distributionally, exp(kt)w(x)
is weakly harmonic in one more real variable. Interior harmonic
regularity and mean-value derivative estimates make it real analytic.
Its restriction w is real analytic, and the identity theorem along
overlapping balls propagates a zero open set throughout a connected
domain. Apply this to v^0. It is zero on G_B and already zero inside
B. The smooth wall has measure zero, so v=0 in H. Section 3 now
proves that A_B is an isomorphism, including at every interior resonance.

For the actual total field, whole-wall zero trace removes the inner
boundary term when testing against V_B. On S_L its scattered part
satisfies partial_r(U_B-p)=T_k(gamma U_B-gamma p). Green's formula
therefore gives exactly

    a(u_B,v)=<partial_r p-T_k gamma p,gamma v>=ell_p(v),
                                                        v in V_B. (4.1)

Conversely, the solution of (4.1) has the homogeneous interior-fluid
equation and whole inner zero trace. Formula (2.5) applied to its
outer trace minus gamma p glues its scattered part to an outgoing
exterior solution with the same conormal; the load in (4.1) is exactly
what pays this gluing. Individual uniqueness identifies it as U_B.
Thus no auxiliary incident field or arbitrary source density enters.

## 5. Uniformity under one-sided confinement: the new step

Assume (U) is false. By individual invertibility, there are positive
epsilon_j tending to zero and admissible B_j with
closure(B_j) contained in N_epsilon_j(K), and w_j in V_B_j such that

    ||w_j||_H=1,
    rho_j:=||a(w_j,.)||_{V_B_j'} ->0.                     (5.1)

For example, choose inverse norms tending to infinity in each of
the neighborhoods with epsilon<=1/j and normalize the corresponding
solutions. We may assume all obstacles lie in D_r. A subsequence has

    w_j weakly ->w in H,
    w_j strongly ->w in L^2(D_L).                        (5.2)

We do NOT put w in a capacitary Dirichlet space at K.

Self-testing (5.1) gives |a(w_j,w_j)|<=rho_j. Its imaginary part
is precisely the full outgoing quadratic form:

    0<=sum_lm Im t_l |(gamma w_j)_lm|^2<=rho_j.           (5.3)

For each FIXED l,m, weak trace convergence in H^(1/2) gives convergence
of that coefficient to (gamma w)_lm. Its strictly positive weight
in (5.3) forces the limit coefficient to vanish. Every coefficient
of gamma w is therefore zero. This argument does not claim a
uniform positive lower bound for Im t_l over high degrees, and it
does not exchange an uncontrolled infinite sum with a limit.

Let w^0 be the zero extension of w outside D_L. It belongs to
H^1(R^3) by gamma w=0. Fix any psi in C_c^infinity(R^3\K).
Its compact support has positive distance from K. Therefore
v=psi|D_L belongs to V_B_j for all sufficiently large j, regardless
of whether B_j contains K or of how B_j meets other confined sets.
The fixed norm ||v||_H and (5.1) give a(w_j,v)->0; weak continuity
in the first entry gives a(w,v)=0. Because gamma w=0,

    integral_R3 (grad w^0 dot grad conjugate(psi)
                             -k^2 w^0 conjugate(psi))=0. (5.4)

Equation (5.4) includes sphere-crossing tests, so the complete outer
conormal gluing is paid. It says that w^0 solves Helmholtz on all
of G_K. That fixed domain is connected, and w^0 is zero on its
open exterior portion. The analytic continuation argument in
Section 4 gives w^0=0 on G_K. Finally |K|=0 implies w^0=0 almost
everywhere on R^3, so w=0 as an H^1 vector.

By (5.2), ||w_j||_2->0. Apply the full, fixed Gårding estimate (3.3)
and the self-test bound in (5.1):

    c_0/2 <= Re a(w_j,w_j)+C_G||w_j||_2^2 ->0,

a contradiction. Equivalently, the compact remainder c(w_j,w_j)
vanishes and would force a_0(w_j,w_j)->0. This is the step that
rules out concentration of gradient energy after the weak limit
has vanished. Vanishing outside K or small volume alone would not
pay it.

The negation argument proves there is ONE epsilon_0 and ONE M
working for EVERY confined admissible B. Shrink epsilon_0 if
needed to keep its closed neighborhood inside D_r. Inverse norms
and all intermediate constants use only k,K,r,L. No reference A,
direction d, matching data, limiting space, or unknown response
appears in this choice. This proves (U).

## 6. Actual response and the full original normal-source budget

The fixed smooth plane and fixed sphere trace theorem make ell_p
an element of H'. Restriction to V_B cannot increase its anti-dual
norm. Applying (U) to the ACTUAL equation (4.1) proves (P) with
its original, unnormalized amplitude.

To check the source and its sign, take a smooth compactly supported
test phi. Integrate on G_B, where its outward normal at the inner
wall is -nu_B. Green's formula and U_B=0 on the whole wall give

    <(Delta+k^2)u_B,phi>
       = integral_partial B (partial_nu_B U_B) conjugate(phi) dS. (6.1)

The zero extension solves Helmholtz away from that wall, so this
is the ENTIRE supported distribution. It is not only an exposed
patch or one component of the wall. No normalization changes it.

Since chi equals one on a neighborhood of every such wall, for an
arbitrary phi in H^1(R^3) the source is paired by

    <T_B,phi>=-integral_D_L grad u_B dot grad conjugate(chi phi)
                         +k^2 integral_D_L u_B conjugate(chi phi).

Cauchy-Schwarz and the multiplier norm give

    |<T_B,phi>| <= (1+k^2) C_chi ||u_B||_H ||phi||_{H^1(R^3)}.

Combining with (P) proves (S). In particular all source bounds
are obtained before selecting any hypothetical matching B.

For a confined sequence with epsilon_j->0, any weak H^1 subsequential
limit of its actual u_B_j solves Helmholtz off K, because every fixed
compact interior test there is eventually admissible in (4.1).
The corresponding weak H^(-1) source cluster is supported on K:
tests a positive distance from K eventually miss every complete
wall. Nothing here makes that source zero, identifies a capacity
trace on K, or proves strong gradient or source convergence.

## 7. Complete consumer for an independently known reference continuation

Assume (C1)-(C2) and suppose no positive epsilon_A gives (C).
Choose epsilon_j->0, eventually below epsilon_0 and below half
dist(K,R^3\A), and legal CB B_j with closure(B_j) contained in
N_epsilon_j(K) and F_B_j=F_A. All these are the actual fields for
the SAME coefficient-one p. Then closure(B_j) is compactly contained
in A. The uniform estimate gives an H^1(D_L)-bounded sequence
u_j=u_B_j, so after extraction u_j weakly converges to some u in H
and strongly in L^2(D_L).

For any phi in C_c^infinity(D_L\K), the test belongs to V_B_j
eventually, and its sphere trace is zero. Equation (4.1) gives

    integral_D_L (grad u dot grad conjugate(phi)
                                 -k^2 u conjugate(phi))=0. (7.1)

Thus u solves Helmholtz on the WHOLE D_L\K. Every compact region
there is genuinely fluid for B_j at sufficiently large j. Equation
(7.1) therefore retains all limiting regions; it does not compare
the two fields in an inaccessible finite-j common-fluid component.

The far-field equality, the outgoing nature of s_B_j-s_A, and
Section 2 give U_B_j=U_A outside a sufficiently large sphere.
Since G_A is connected and contained in G_B_j, unique continuation
gives this equality on all of G_A. In particular it holds on a
FIXED open collar inside S_L. Its weak limit there is U_A, so
u=U_A on that collar.

Glue u in D_L to U_A outside D_L. The two functions coincide
in a collar, so the glued function v is in H^1_loc(R^3) and solves
Helmholtz on all of G_K by (7.1) and the actual exterior equation.
It equals H_A on a nonempty exterior open set by (C1). Both are
single-valued Helmholtz solutions on connected G_K. Therefore

    v=H_A on G_K.                                       (7.2)

But u=v|D_L is an H^1(D_L) extension of H_A across K, contradicting
(C2). This establishes the positive epsilon_A in (C), independent
of the unknown B. Shrinking it gives the stated containment in A.

The whole original source accounting is consistent with this
argument. The fixed cutoff formula in Section 6 gives weak
H^(-1)(R^3) convergence T_B_j ->(Delta+k^2)v, with support of that
limit contained in K. The reference source remains
T_A=(partial_nu_A U_A)dS_partial A. For every finite j,

    T_B_j-T_A=(Delta+k^2)(u_B_j-u_A).

No wall source is removed. If one uses the shell notation, nesting
and the full G_A comparison give exactly
u_B_j-u_A=1_(A\closure(B_j))u_B_j. These are the old full-shell
identities, not a new mass/mask or strong two-source result. The
contradiction here is the nonexistent ambient H^1 extension (7.2),
not an unsupported assertion that the limiting source on K vanishes.

For the weaker fixed-domain version stated in S.md, the same
bounded sequence and (7.1) apply. On the fixed outer seed Q it
equals U_A by the far-field comparison. Thus u-H_A solves Helmholtz
on connected Omega and vanishes on Q; it vanishes on all Omega.
Since O\K is contained in Omega, u|O supplies the forbidden H^1(O)
extension. This proves that variant without assigning H_A anywhere
outside its independently supplied domain.

## 8. What the independent continuation premise must actually supply

Only H^1_loc regularity OFF K and a distributional homogeneous
equation on the complete specified continuation domain are needed;
elliptic regularity then supplies analyticity and unique continuation.
Equality on a nonempty fixed open physical seed is sufficient when
the domain is connected. A local wall germ or an exterior-only
function, without extension to the punctured neighborhood where
nonextendibility is asserted, is insufficient. Monodromy or omitted
fluid cannot be hidden in the phrase "continuation".

Condition (C2) is a separate assertion about this known reference
field. It could be certified, for example, by divergent local
H^1 energy off K. It could also follow from a nonzero jump of two
well-defined one-sided traces across a smooth open patch of K:
an ambient H^1 function has a single trace there by Section 1.
The latter obstruction need not be described as divergent energy
on the punctured domain. Neither certificate is supplied for a
new physical reference family in this round.

The uniform bound is compatible with the previously identified
failure of one-sided confinement to select V_K. Small balls near
one point of a positive-capacity disk and whole-disk approximations
need not have the same response; a common finite bound does not
claim they do. Similarly, W for the exterior of a smooth reference
is not W for a screen exterior. Neither W occurs in the present proof.

The connectedness of R^3\K is used exactly in (5.4) to reach all
of that fixed domain from the exterior zero set. Zero volume is
used only after that propagation to kill the ambient weak vector.
The compact Gårding remainder then excludes concentrated energy.
These are separate steps; none is replaced by small capacity.

C142's precise relevant original theorem is Lemma 5.1, equations
(5.2)-(5.3): its full normally convergent W on
(C\[-1,1]) times Q, Q={omega in C^3:omega dot omega=1}, gives the
actual original-p field on R^3\Sigma through its real coordinate
inverse. For a1>a3 and 0<=alpha<1,

    f=sqrt(a1^2-a3^2), alpha=(a1^2-a2^2)/f^2,
    Sigma={y3=0, y1^2/f^2+y2^2/[f^2(1-alpha)]<=1},
    y_i=(x-c) dot e_i.

This is a compact zero-volume focal disk with connected complement;
the alpha=0 case is the circular oblate disk. The original domain
record explicitly assigns no value on Sigma and does not assert
that it is the smallest singular set. Lemma 5.1 and the inspected
original review do not establish failure of ambient H^1 extension.
Their off-disk normal convergence is only on compact subsets away
from the cut, which supplies no such boundary conclusion. Thus they
provide (C1) for those exact references, but not the further input
(C2) needed for THIS consumer. Exact C142 reference uniqueness is
already proved by its separate rigidity/whole-wall mechanism and
is not reproved or advertised as a consequence here.

The new uniform estimate removes the independent possible blow-up
of arbitrary confined inner responses. It supplies a complete
conditional core consumer with a fixed known-reference hypothesis.
It does not yet supply a new unconditional strong-analytic perturbed
oblate/triaxial family, select a limiting screen field, or settle
general CB. The prolate focal segment is already handled by the
earlier absolute-small-capacity route. R019's actual disconnected
material examples remain intact: this argument neither removes
their remote original sources nor asserts exclusion without the
fixed confinement and independent nonextension premises.
<!-- END MODULE_Z_PROOF -->

<!-- BEGIN MODULE_O_PROOF -->
# Complete author proof: the original-plane oblate focal-disk jump

execution_backend: PHAROS. AUTHOR_UNVERIFIED. No fact_submit.
All new steps below belong to this one proof; no unverified partial
result or previous worker packet is adopted as a predecessor.

## 0. Exact historical input and what is newly proved

The reference and its field are exactly those in S.md, with \(k,d\)
fixed first. We use the following portions of the reviewed original
C142, fixed commit f4788f132341cad3e94de5e98ab789add29b72bb,
paper_id local-C142, PROOF.md sections 1–5 and 9.1:

* At the oblate endpoint \(\alpha=0\), its physical coordinates are
  \(x=c+a\operatorname{diag}(z,z,\sqrt{z^2-1})\omega\), \(z>1\),
  \(\omega\in\mathbb S^2\). They cover \(\mathbb R^3\setminus K\).
  Its commuting angular operators are
  \(A=-\Delta_{\mathbb S^2}+q^2(1-\omega_3^2)\) and
  \(B=-L_{12}^2\), on the entire sphere space, including all
  multiplicities and both physical axes.
* For joint eigenvalues \(\lambda,\beta\), the outgoing solution
  \(R^+(z)\sim e^{iqz}/z\), with its differentiated asymptotic,
  solves
  \[
   z^2(z^2-1)R''+(2z^3-z)R'
       +(q^2z^4-\lambda z^2+\beta)R=0.                 \tag{17}
  \]
  Its flux is
  \(z\sqrt{z^2-1}\operatorname{Im}(\overline R R')=q\).
  Normalization by \(R^+(z_0)\) is legitimate on every real \(z_0>1\).
* For \(r=R^+/R^+(z_0)\), Lemma 3.2 gives a finite fixed-domain
  constant \(C_*\ge1\), independent of the angular mode, such that
  \[
   z_0\sqrt{z_0^2-1}|r_z(z_0)|\le C_*(1+\lambda).     \tag{18}
  \]
  It is paid by the actual exterior Dirichlet inverse, a fixed collar
  lift, the exact normal/area pairing, and the full physical trace
  norms. It is not defined by an unknown continued-field norm.
  Applying this same estimate in the dimensionless physical variable
  \((x-c)/a\) lets \(C_*\) be chosen as a function of \(q,s\) alone:
  the reference semiaxes become \(\sqrt{1+s^2},\sqrt{1+s^2},s\) and
  the wave number in those coordinates is \(q\). This is a rescaling
  of the same boundary-value problem, not new illumination data.
* Lemma 5.1 identifies the complete normally convergent series
  \(e^{ikd\cdot c}[e^{iqd\cdot D_0(z)\omega}
       -\sum_j a_jr_j(z)Y_j(\omega)]\), where
  \(a_j=\int_{\mathbb S^2}e^{iqd\cdot D_0(z_0)\omega}Y_j\),
  with the actual coefficient-one total field on the full exterior
  and its single-valued continuation off \(K\). Its continuation is
  a real physical field, not a selected single separated solution.

These are historical analytic inputs, not a new C142 uniqueness claim.
The actual original review is correct with no errors or gaps, run
20261015T174455Z_bf98fee39a42. SOURCE_SCOPE.md gives the original
paths, hashes, actual reading ranges, and source/review distinction.

The fixed-domain foundation behind (18) is C048 Appendix F, fixed
commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848, paper_id local-C048.
Its complete used statement is: for a fixed bounded smooth obstacle
with connected exterior and an enclosing sphere, the Helmholtz
variational form with exact outgoing spherical Dirichlet-to-Neumann
map is an isomorphism on the space with zero whole inner trace, for
every real \(k>0\). It yields the unique outgoing Dirichlet solution,
the usual local Sobolev bounds, smooth traces for smooth data, and
the full-far-field Rellich implication. The original Appendix F was
read, including the coercive comparison, compact perturbation, and
strict positive outgoing flux. It supplies neither a disk jump nor
an oblate nonextension statement.

The new transition is to the regular radial coordinate
\(\xi=\sqrt{z^2-1}\) and the two physical disk faces. Compact
convergence away from C142's cut does not give convergence at those
faces. Sections 3–5 below pay that transition and prove nonvanishing
for the entire fixed-parameter family.

## 1. The actual axial sector, without deleting any active mode

Take \(e_3=d\). This chooses the orientation of the already prescribed
symmetry axis; it does not change the incident wave. Put
\(z_0=\sqrt{1+s^2}\), \(z=\sqrt{1+\xi^2}\), and
\(\eta=\omega_3\). The C142 plane is exactly
\[
 e^{ikd\cdot c}e^{iq\xi\eta}.                          \tag{19}
\]
In particular its whole-wall angular loading is \(e^{it\eta}\).

The circle of rotations around \(d\) commutes with the angular
operator. The \(B=0\) subspace consists precisely of the functions
independent of longitude. On it, under the isometry
\(S(\eta)\mapsto Y(\omega)=S(\omega_3)/\sqrt{2\pi}\), the
operator \(A\) is exactly (3). The projection of the plane onto every
nonzero longitude order is zero, by integration in \(\phi\). Thus
its C142 expansion has all and only the \(B=0\) coefficients; no
physical active azimuthal mode has been truncated. A basis change
inside a repeated full-sphere joint eigenspace leaves the projection
sum unchanged. In this sector
\[
 Y_n=S_n/\sqrt{2\pi},\quad \lambda_n=\Lambda_n,
 \quad \beta_n^{\rm joint}=0,\quad
 a_n^{\rm C142}=\sqrt{2\pi}\,b_n.                     \tag{20}
\]
The symbol \(\beta_n^{\rm joint}\) in (20) is unrelated to the
positive bound \(\beta_N\) of S.md.

Changing variables in (17), with joint value zero, gives (4).
Indeed
\[
 r_z=(z/\xi)r_\xi,\qquad
 r_{zz}=(z^2/\xi^2)r_{\xi\xi}-r_\xi/\xi^3.
\]
After dividing (17) by \(z^2\), the second-derivative term is
\((z^2-1)r_{zz}\), and the first-derivative term is
\((2z-z^{-1})r_z\). Their sum is
\((1+\xi^2)r_{\xi\xi}+2\xi r_\xi\). This proves the stated
regular radial equation, including its sign and constant shift.

Equivalently, the metric of (2) gives, for axisymmetric fields,
\[
 a^2(\xi^2+\eta^2)(\Delta+k^2)
 =\partial_\xi((1+\xi^2)\partial_\xi)
  +\partial_\eta((1-\eta^2)\partial_\eta)
  +q^2(\xi^2+\eta^2).                                 \tag{21}
\]
The difference between \(q^2\xi^2\) and \(q^2(1+\xi^2)\) in the
radial equation is accounted for by the \(q^2(1-\eta^2)\) convention
in (3). No prolate equation or sign of the spheroidal parameter has
been transferred without this check.

## 2. Real parity and the full plane's factorial loading

Here are the spectral details and estimates used at the disk. They
also make the normalization in (20) explicit.

On the axisymmetric sphere subspace, the nonnegative form of (3) is
the Legendre form plus a bounded real multiplication operator
\(V(\eta)=q^2(1-\eta^2)\), with \(0\le V\le q^2\). The normalized
Legendre polynomials
\(L_\ell=\sqrt{(2\ell+1)/2}\,P_\ell\) give a complete orthonormal
basis with unperturbed eigenvalues \(\ell(\ell+1)\). Their
completeness follows from polynomial density and Gram–Schmidt, or
from the restricted spherical-harmonic construction in C142.
The corresponding form unit ball has squared \(L^2\) tail at most
\([L(L+1)]^{-1}\) times its energy above degree \(L\). Finite-head
compactness and the bounded potential give a compact resolvent.
The real selfadjoint spectral construction gives a complete real
basis; min–max gives
\[
 n(n+1)\le\Lambda_n\le n(n+1)+q^2.                    \tag{22}
\]
Eigenfunctions are smooth invariant functions on the whole sphere,
by fixed-chart elliptic regularity. In the variable \(\eta\) they
and their derivatives extend to \(\eta=\pm1\): in a polar chart a
smooth rotation-invariant function is a smooth function of the
squared transverse radius, which is a smooth local coordinate
equivalent to \(1\mp\eta\).

If two such eigenfunctions have the same eigenvalue, their weighted
Wronskian \((1-\eta^2)(S T'-S'T)\) is constant. It tends to zero at
an endpoint by this smoothness, so the constant is zero. At any
interior point where one solution is nonzero, the other is a scalar
multiple, and ODE uniqueness extends this dependence. Thus every
axisymmetric eigenvalue is simple, even when other longitude orders
share a full-sphere eigenvalue.

Reflection \(\eta\mapsto-\eta\) commutes with (3), so simplicity
makes its action on each real eigenline either (+1) or (-1).
Consider the bounded perturbation \(u(1-\eta^2)\), \(0\le u\le q^2\).
The min–max eigenvalues are Lipschitz in \(u\), and simple eigenlines
are locally continuous: a small circle around an isolated eigenvalue
defines its projection by the resolvent integral, and the resolvent
varies continuously by its Neumann series under a small bounded
perturbation. This rank-one projection provides a continuous local
unit eigenvector. Its reflection sign is continuous and takes only
the two values \(\pm1\), hence is constant. At \(u=0\) it is the
Legendre sign \((-1)^n\). The sign is therefore \((-1)^n\) for all
real \(q\), proving the exact parity used below, including low modes.

For explicit bounds put
\[
 N_0=\max\{2,\lceil q^2\rceil+2\},\qquad
 B_I=e^{t+q^2},\qquad
 C_I=\sqrt2e^t[1+e^t\max(1,t)]+\sqrt2 N_0!.           \tag{23}
\]
We verify the first estimate in (10), using the same compressed
spectral method as C142 Lemmas 2.1–2.3. Multiplication by \(V\) has
Legendre degree bandwidth two: multiply by \(\eta\) twice using the
three-term recurrence. Its operator norm is at most \(q^2\).
Let \(E_j=\|\Pi_{\le j}S_n\|_2\). The compression of the angular
operator to degrees at most \(j\) has spectrum at most
\(j(j+1)+q^2\). Projecting the eigen-equation and inverting that
finite compression, when its gap is positive, gives
\[
 E_j\le \frac{q^2 E_{j+2}}
                   {\Lambda_n-j(j+1)-q^2}.
\]
For \(n\ge N_0\), \(j=n-2r\ge0\), the denominator is at least
\(2r(2n-2r+1)-q^2\ge nr\). Iterating yields
\[
 E_{n-2r}\le (q^2/n)^r/r!,\qquad
 0\le r\le\lfloor n/2\rfloor.                        \tag{24}
\]

The coefficient of \(e^{it\eta}\) in degree \(\ell\) has modulus
at most \(\sqrt2e^t t^\ell/\ell!\): subtract its Taylor polynomial
of degree \(\ell-1\), orthogonal to \(L_\ell\), and bound the
remainder in \(L^2(-1,1)\). Exact parity removes the other degrees
from \(S_n\). By (24) the contribution through degree \(n\), divided
by \(\sqrt2e^t\), is bounded by
\[
 \sum_{r=0}^{\lfloor n/2\rfloor}
 \frac{(q^2/n)^r t^{n-2r}}{r!(n-2r)!}
 =[v^n]\exp(tv+q^2v^2/n)
 \le n^{-n}e^{(t+q^2)n}\le B_I^n/n!.                 \tag{25}
\]
The coefficient bound follows by evaluating the nonnegative
generating series at \(v=n\). The degrees above \(n\), using each
coefficient of the unit vector \(S_n\) bounded by one, contribute at
most
\(\sqrt2e^{2t}t^{n+1}/(n+1)!\), which is bounded by
\(\sqrt2e^{2t}\max(1,t)B_I^n/n!\), since \(t\le B_I\).
For \(n<N_0\), use \(|b_n|\le\sqrt2\) and \(n!\le N_0!\).
Equations (23)–(25) prove the claimed bound at every mode.

For later holomorphy we also spell out the complementary angular
bound. The compression to degrees at least \(j\) has spectrum at
least \(j(j+1)\). With
\(F_j=\|\Pi_{\ge j}S_n\|_2\), the same projection argument gives
\[
 F_{p+2r}\le\frac{(q^2/2)^r}
                  {r!(p+1)\cdots(p+r)}
 \le\frac{(q^2/2)^r}{(r!)^2},
 \quad p\ge\max(n,N_0),\ r\ge0.                      \tag{26}
\]
In fact the successive denominator is at least
\(2r(2p+2r+1)-q^2\ge2r(p+r)\), by (22).

For \(|\eta|\le R\), the Legendre recurrence, starting with \(1,\eta\),
gives \(|P_\ell(\eta)|\le[2(1+R)]^\ell\). To check the induction,
put \(M_R=2(1+R)\); the recurrence coefficients are at most \(2R\)
and (1), and \(2R/M_R+1/M_R^2\le1\). Thus
\(|L_\ell(\eta)|\le\sqrt{\ell+1}M_R^\ell\).
For \(n\ge N_0\), the head through \(n\) is bounded, by
Cauchy–Schwarz, by \((n+1)M_R^n\). Equations (26) and parity bound
the remaining sum by
\[
 \sqrt{n+1}M_R^n
 \sum_{r\ge1}\sqrt{2r+1}
      \frac{(q^2M_R^2/2)^r}{(r!)^2}
 \le\sqrt{n+1}M_R^n e^{2qM_R}.                        \tag{27}
\]
Here \(\sqrt{2r+1}\le2^r\) for \(r\ge1\), and
\(\sum x^r/(r!)^2\le e^{2\sqrt x}\), by the elementary comparison
\((2r)!/(r!)^2\le4^r\). For \(n<N_0\), choose \(p=N_0\) or \(N_0+1\)
of the same parity as \(n\), retain the head through \(p\), and use
(26) on that tail. These estimates prove normal convergence of the
Legendre expansion on every complex compact, so each \(S_n\) is
entire. At \(R=2\) the explicit choice
\[
 C_S=2(N_0+2)6^{N_0+1}e^{12q}                         \tag{28}
\]
gives the third estimate of (10). Cauchy's formula on larger disks
gives all fixed angular derivatives. These are full tails, not
large-mode formal asymptotics.

## 3. Outgoing radial flux through the disk parameter

Set \(O_n(\xi)=R_n^+(\sqrt{1+\xi^2})\) initially for real \(\xi>0\).
C142's normalization at infinity gives exactly (4), since
\(\sqrt{1+\xi^2}=\xi+O(\xi^{-1})\) and its derivative tends to one.
The regular equation (4), whose finite complex singularities are
only \(\xi=\pm i\), extends this solution and its derivative
analytically to a neighborhood of the whole interval \([0,s]\).
This is ordinary ODE continuation of the actual outgoing solution.
It does not assume that the physical field is already regular on
the disk.

Since the coefficients of (4) are real on the real line,
\[
 \frac{d}{d\xi}\left[(1+\xi^2)
       \operatorname{Im}(\overline{O_n}O_n')\right]=0.
\]
The outgoing asymptotic makes the limit at infinity equal to \(q\).
Continuity at zero proves (6). It also follows by changing variables
in C142's original flux, because
\(z\xi R_z=z^2O_\xi=(1+\xi^2)O_\xi\).
If either \(O_n(0)\) or \(O_n'(0)\) were zero, (6) at zero would
give \(q=0\). If \(O_n(s)=0\), its value at \(s\) would give the
same contradiction. All three values are therefore nonzero for
every mode and every allowed fixed parameter. In particular
\[
 |r_n(0)|^2\ge
 \frac{q^2}{|O_n(s)|^2|O_n'(0)|^2}>0.                 \tag{29}
\]
This conclusion does not require a nonzero incident coefficient,
nonresonance of an interior problem, or a large-order estimate.

Joint convergence still requires a bound uniform in \(n\); fixed-mode
ODE regularity alone is insufficient. Write
\(\sigma_n=\sqrt{1+\Lambda_n}\le n+1+q\) and
\(P_\xi=1+\xi^2\). The state
\[
 Z_n=(r_n,P_\xi r_n'/\sigma_n)
\]
satisfies the exact first-order system
\[
 Z_n'=\begin{pmatrix}
     0&\sigma_n/P_\xi\\
     (\Lambda_n-q^2P_\xi)/\sigma_n&0
    \end{pmatrix}Z_n.                                \tag{30}
\]
There is no lost derivative of \(P_\xi\); it is incorporated in the
second component. Under the change of variables, (18) becomes
\[
 (1+s^2)|r_n'(s)|\le C_*\sigma_n^2,
 \quad \|Z_n(s)\|_1\le(1+C_*)(1+q)(n+1).             \tag{31}
\]

For an explicit common neighborhood use the closed rectangle
\[
 \mathcal R=\{\xi:-1/4\le\Re\xi\le s+1/4,
                         |\Im\xi|\le1/4\}.
\]
On it \(|P_\xi|\ge9/16\), \(|P_\xi|\le P_*=1+(s+1)^2\).
The matrix in (30) has induced \(\ell^1\) norm at most
\(C\sigma_n\), where \(C=2+q^2P_*\). The straight path from \(s\)
to each point of \(\mathcal R\) has length at most \(s+1\) and stays
in the rectangle. Complex ODE existence on a slightly larger
rectangle and Gronwall along this path give
\[
 |r_n(\xi)|\le C_R(n+1)H_R^n\quad(\xi\in\mathcal R),
 \quad H_R=e^{C(s+1)},
 \quad C_R=(1+C_*)(1+q)e^{C(s+1)(1+q)}.                \tag{32}
\]
Cauchy estimates on any smaller rectangle give every fixed radial
derivative. The constants use fixed actual boundary data estimates
before continuation; they are independent of \(n\).

## 4. All-mode identification and the two physical faces

Insert (20) into the actual C142 expansion. Its two factors of
\(\sqrt{2\pi}\) cancel, giving exactly (7), with the original phase
\(e^{ikd\cdot c}\). This identifies the whole sum with the same
physical continuation on \(\xi>0\); there is no choice of a new
incident field or a free source density.

On \(\mathcal R\) times any fixed complex angular disk, (23),
(27), and (32) bound the \(n\)-th scattered summand by
\(C(n+1)^2D^n/n!\), for finite fixed \(C,D\). This series converges.
Enlarge the angular disk and use a smaller radial rectangle to
apply Cauchy's derivative estimates. Every fixed mixed derivative
then converges normally, including at \(\xi=0\). Therefore
\[
 W(0,\eta)=1-\sum_{n\ge0}b_nr_n(0)S_n(\eta)           \tag{33}
\]
is an entire function of \(\eta\), and the convergence also holds
uniformly with all real derivatives on \([-1,1]\).

Fix a physical disk point with radius \(\rho\) satisfying
\(0<\rho<a\). Put \(\eta_+=\sqrt{1-\rho^2/a^2}\).
At that point the upper physical face has coordinates
\((\xi,\eta)\to(0,\eta_+)\), whereas the lower face has
\((\xi,\eta)\to(0,-\eta_+)\), always with physical \(\xi>0\).
They are not the same angular sheet.

This limiting assertion also gives actual smooth one-sided traces,
not just a limit along coordinate curves. Near \((0,\eta_+)\)
allow signed \(\xi\). In the meridian plane,
\[
 \rho=a\sqrt{1+\xi^2}\sqrt{1-\eta^2},\quad z=a\xi\eta.
\]
At \(\xi=0\), the Jacobian in \((\xi,\eta)\) has determinant
\(a^2\eta^2/\sqrt{1-\eta^2}\ne0\) for \(0<|\eta|<1\).
The azimuthal direction is nonzero because \(\rho>0\).
The inverse-function theorem gives physical analytic charts across
each face separately; (33) and normal convergence give analytic
extensions from the respective half-neighborhoods. A finite cover
of any compact annulus inside the disk gives uniform convergence to
these one-sided traces. No invertibility at the rim \(\eta=0\) or
at the longitude pole \(|\eta|=1\) is invoked.

Subtracting the two limits of (33), and using the exact parity in
section 2, gives (8). The plane contributes (1-1=0), and the even
terms cancel exactly. In particular the value jump, not merely a
normal-derivative jump, is the quantity being measured.

## 5. A guaranteed nonzero active coefficient for every parameter

The numbers \(b_n\) are real for even \(n\) and purely imaginary for
odd \(n\), directly by integrating the cosine and sine parts against
their respective parity. Completeness of the odd eigenfunctions is
completeness of the odd reflection subspace; hence
\[
 i\sin(t\eta)=\sum_{n\ \mathrm{odd}}b_nS_n(\eta)
 \quad\hbox{in }L^2(-1,1).
\]
Parseval and elementary integration give
\[
 \sum_{n\ \mathrm{odd}}|b_n|^2
 =\int_{-1}^1\sin^2(t\eta)d\eta
 =1-\sin(2t)/(2t)=B(t)>0.                             \tag{34}
\]
The positivity follows because \(t>0\) and the continuous function
\(\sin(t\eta)\) is not identically zero on any neighborhood of zero.
Thus at least one actual odd coefficient is nonzero for every fixed
parameter. This conclusion includes all possible zeros of individual
modal loadings; it does not presume a particular first mode survives.

Normal convergence and (23), (32) imply
\(\sum |b_nr_n(0)|^2<\infty\). Orthonormality applied to the full
series (8) therefore gives
\[
 \int_{-1}^1|J|^2=4\sum_{n\ \mathrm{odd}}|b_n r_n(0)|^2.
                                                               \tag{35}
\]
At least one summand is strictly positive by (29) and (34), and
different modes cannot cancel this norm. The entire odd function
\(J\) is nonzero. This rules out total cancellation on the disk
without exchanging an incomplete series with a trace or discarding
its high modes.

For the more explicit certificate (11), the tail estimate
\[
 \sum_{n>N}|b_n|^2
 \le C_I^2\left(\sum_{n>N}B_I^n/n!\right)^2
 \le C_I^2 e^{2B_I}\frac{B_I^{2N+2}}{((N+1)!)^2}       \tag{36}
\]
follows by factoring the first power from the exponential tail.
The right side tends to zero, so \(N\ge1\) as specified exists.
Equations (34), (36) give
\(\sum_{n\le N,\ n\text{ odd}}|b_n|^2\ge B(t)/2\).
In particular a nonzero odd coefficient occurs among this finite
set, with no frequency exclusion. Each of its radial weights has
the positive lower bound in (29). By oddness of \(J\), (35) now gives
\[
 \int_0^1|J|^2
 =2\sum_{n\ \mathrm{odd}}|b_nr_n(0)|^2
 \ge\beta_N B(t)=L_*.                                \tag{37}
\]
The finite set is used only to lower-bound the exact nonnegative
Parseval sum. The field and its trace still contain every mode.

## 6. A fixed physical patch, a stable jump, and ambient H1 obstruction

Equations (23), (28), (32) give, on \(|\eta|\le2\),
\[
 |J(\eta)|\le 2C_IC_RC_S
       \sum_{n\ge0}(n+1)^2T^n/n!
 =2C_IC_RC_S(T^2+3T+1)e^T\le M.                       \tag{38}
\]
Cauchy's formula on the unit circle about any \(\eta\in[0,1]\),
contained in \(|\zeta|\le2\), also gives \(|J'(\eta)|\le M\).
Consequently the mass lost by deleting the two endpoint intervals
of length \(\epsilon\) is at most \(2\epsilon M^2\le L_*/4\).
By (37), the remaining interval has squared norm at least
\(3L_*/4\). Its length is at most one, so its maximum is at least
\(\sqrt{3L_*/4}\), and in particular is at least
\(\gamma=\sqrt{L_*/2}\). Choose a maximum point \(\eta_0\) there.
For \(|\eta-\eta_0|\le h\), the derivative bound and (13) give
\[
 |J(\eta)|\ge |J(\eta_0)|-Mh\ge\gamma/2=j_*.
\]
The interval stays in \([\epsilon/2,1-\epsilon/2]\), hence away
from the rim and center. In the physical disk,
\(\rho=a\sqrt{1-\eta^2}\) gives
\(\rho|d\rho|=a^2\eta d\eta\). Thus the complete annulus \(P\)
has area
\[
 2\pi a^2\int_{\eta_0-h}^{\eta_0+h}\eta d\eta
       =4\pi a^2\eta_0h,
\]
which proves (15). The translation phase has modulus one and is
retained throughout; it cannot remove this jump.

The trace-stability assertion is the triangle inequality:
\[
 |h_+-h_-|\ge|H_A^+-H_A^-|
                -|h_+-H_A^+|-|h_--H_A^-|\ge j_*/2.
\]
It assumes the two actual limiting traces have been supplied on the
same physical patch. It does not claim they follow from closeness
of obstacle walls alone.

For the filling estimate, the two analytic face charts from section 4
give uniform convergence
\(H_A(y\pm\delta d)\to H_A^\pm(y)\) for
\(y\in\overline P\). Choose \(\delta_0>0\) so both errors are at
most \(j_*/4\) for \(0<\delta<\delta_0\). The two height values then
differ by at least \(j_*/2\). For an \(H^1\) filling on the normal
cylinder, Fubini's Sobolev slicing property and the one-dimensional
fundamental theorem for almost every normal segment give
\[
 |v(y,\delta)-v(y,-\delta)|^2
 \le 2\delta\int_{-\delta}^{\delta}|\partial_dv(y,z)|^2dz.
\]
Integrating over \(P\) proves (16). Slicing follows, for example,
by approximating in \(H^1\) by smooth functions on this Lipschitz
annular cylinder and applying Fubini to the function and its normal
weak derivative. This bound concerns the attempted filling. No
claim about the actual edge-energy integral has been used.

Finally let \(V\) be a bounded open neighborhood of \(K\), and
suppose \(v\in H^1(V)\) equals \(H_A\) almost everywhere off \(K\).
The compact set \(\overline P\) is contained in \(V\), so some
normal cylinder about it lies in \(V\). On each of its open upper
and lower halves, \(v\) equals the respective smooth physical
branch from section 4. For almost every \(y\in P\), its normal
slice is a one-dimensional \(H^1\) function and therefore has a
continuous representative through zero. Equality almost everywhere
to the two smooth half-slices forces their one-sided limits to
equal that same representative's value. Hence
\(H_A^+(y)=H_A^-(y)\) for almost every \(y\in P\), contradicting
the pointwise bound \(|H_A^+-H_A^-|\ge j_*>0\).
This proves the asserted ambient nonextension.

## 7. Parameter and downstream boundaries

Every positive parameter is retained: \(q=ka>0\), \(t=qs>0\),
and arbitrary translation \(c\). Interior resonances do not affect
the outgoing flux or the fixed exterior inverse. No odd loading
may be assumed nonzero individually; (34)–(36) pay the existential
nonzero coefficient for every parameter. The constants are fixed
reference constants, not uniform as \(q\) or \(s\) degenerates.
At \(s=0\), the odd plane loading becomes zero; that zero-thickness
object is not an allowed obstacle here. At \(a=0\) the coordinate
family degenerates, and \(k=0\) is outside the original problem.

This proof assigns no ambient value on the rim. The analytic odd
jump has \(J(0)=0\) in the angular parameter, which is consistent
with the need to stay away from that rim when making physical face
charts. The nonextension is already forced on the fixed interior
annulus and needs no edge blow-up assertion. The longitude singularity
at the disk center is likewise avoided, without restricting any
allowed reference parameter.

The unverified zero-volume uniform-source theorem of the preceding
round is not used anywhere above. If that independent consumer is
later accepted at its stated scope, this theorem supplies its missing
actual reference non-\(H^1\) input for each exact axial oblate
spheroid. Exact ellipsoid uniqueness was already proved in C142;
that consequence would not be new exact-oblate uniqueness.

A new perturbed-oblate uniqueness family still requires production
of the actual same-\(p\) continuation on the requisite whole domain,
control of its two traces by a margin such as \(j_*/4\), the required
outer-wall/competitor access argument, and a complete permitted gate
for the combined theorem. Ordinary exterior convergence, coordinate
cut notation, or finite \(C^1\) wall closeness does not supply any
of those missing assertions. No arbitrary-incidence statement,
general CB theorem, or new physical counterexample is claimed.
<!-- END MODULE_O_PROOF -->

# Integration: fixed-height exit and all-competitor localization

All statements in this section are internal to the single conditional
theorem. Z and O refer to the complete proofs just reproduced, not to
unverified GM facts. Native fact f0504a2b98a31670 is cited only at its
accepted statement scope. Historical C142 inputs are specified below,
with exact original review and source identities in SOURCE_SCOPE.md.

## I. Physical oblate coordinates and the order of fixed choices

Use the final statement's k,d,c,a,s. Set q=ka and theta0=kd·c.
For y=x-c write v=(y·d)/a and R=(y·y)/a². For real x outside K put

    D=(R-1)²+4v²,
    t=(R-1+sqrt(D))/2,
    xi=sqrt(t),
    omega=y_perp/[a sqrt(1+xi²)]+v d/xi.               (I.1)

The roots in this real formula are positive. Indeed t is the unique
positive solution of

    |y_perp|²/[a²(1+t)]+v²/t=1.                       (I.2)

For v!=0 the left side decreases strictly from infinity to zero.
For v=0 outside K, |y_perp|>a and t=|y_perp|²/a²-1>0.
Multiplication by t(1+t) yields t²+(1-R)t-v²=0, giving (I.1).
The inverse angular vector has norm one by (I.2), and substitution
recovers X exactly. The derivative in t of (I.2) is strictly negative,
so the inverse is real analytic, including on the axis. Conversely
X has this inverse on (0,infinity)×S² and is a real analytic
diffeomorphism. In particular dxi never vanishes off K.

At a physical point X(xi,omega), eta=d·omega, algebra gives

    R=1+xi²-eta²,  v=xi eta,  D=(xi²+eta²)².           (I.3)

As xi decreases to zero these points approach K. Formula (I.1)
extends xi continuously by zero on K; the expression for t is
continuous and vanishes at every point of K. Thus xi has a maximum
on the closure of every bounded obstacle, including ones meeting K.

The complete closed sublevel K_b is exactly the closed ellipsoid in
the statement. For every point in it,

    dist(x,K)<=a b+a(sqrt(1+b²)-1)<=3ab/2   (0<b<=1), (I.4)
    |x-c|<=a sqrt(1+b²),      |(x-c)·d|<=ab.

For (I.4), project first to the disk plane and then radially onto the
closed radius-a disk. The two displacement lengths are bounded by
ab and a(sqrt(1+b²)-1); sqrt(1+b²)-1<=b²/2<=b/2.
This also covers interior points, by their smaller xi values.

The disk K has zero three-dimensional volume. Its complement is
connected because it is the image of the connected product
(0,infinity)×S² under X. These pay the two DIFFERENT hypotheses of Z.
Choose ell,r,L as in S.md and then use the whole proof Z to obtain
epsilon_0 and M_res, shrinking epsilon_0 if necessary as Z allows.
Its full original-plane equation gives the uniform bound

    ||u_B||_H1(B_L)<=C_B=M_res ||ell_p||                (I.5)

for every admissible B confined in N_epsilon_0(K). This estimate is
fixed before B, before a matched-data condition, and before any
choice of the smaller confocal core. The full source bound of Z is

    ||(Delta+k²)u_B||_H^-1(R3)
        <=(1+k²)C_chi C_B,                             (I.6)

with precisely the whole-wall positive source
(partial_nu_B U_B)dS. We do not replace (I.5) by (I.6) in the
slice argument, nor require this finite bound to tend to zero.

The complete O proof supplies P,j_*, and the actual two physical
face charts for H0. Call its angular majorant M_J. Pick delta as
in (C.2); the two face errors are at most j_*/8. Then pick b_c as
in that equation. By (I.4),

    K_b_c subset N_epsilon_0(K),      a b_c<delta/4.    (I.7)

The reference cylinder closure(P)+[-delta,delta]d is inside B_r:
its distance to c is at most a+1, whereas the chosen r has a
strict margin beyond |c|+a+1. This fixes the domain in which the
later H1 contradiction will be measured.

For x=y±delta d on either observation sheet, y in closure(P),

    xi(x)>=delta/a>4b_c,
    xi(x)²<=R(x)<=1+delta²/a²,
    xi(x)<=1+delta/a<1+1/a<ell-1/2.                    (I.8)

The middle inequality follows from R=1+xi²-eta²>=xi².
Both compact sheets therefore lie strictly inside
X((b_c,ell)×S²) and inside
X((b_c/2,ell-1/2)×S²). In particular they have neighborhoods
there; there is no trace on a boundary of the continuation region.

Here are exact path statements for the disk and this core. For any
two points X(xi_1,omega_1), X(xi_2,omega_2) with b_c<xi_i<ell,
choose h with max(xi_1,xi_2)<h<ell. Move radially at fixed omega_i
to h, then along any sphere path on the entire level xi=h, then
radially back. All segments stay in Omega_c, and hence outside
K_b_c. The same construction connects each sheet to Q_ext.
One can choose h also greater than s+3/2 when needed. Thus Omega_c
is connected and reaches an actual exterior seed around the rim
of the disk. This proves precisely the required connectivity;
we make no assertion about an arbitrary N_epsilon(K) or about
G_B with K deleted. After B is proved contained in K_b_c,
all these paths and neighborhoods are actual own fluid for B.

## II. The exact reference C142 inputs, with oblate signs and branches

This section pays C0–C4 for A0 before using the native reference
reduction. Write z_s=sqrt(1+s²), Omega=C\[-1,1]. In C142's
principal frame (e1,e2,d), the oblate endpoint has alpha=0, f=a,

    X_C(z,omega)=c+a(z omega_perp+sqrt(z²-1) eta d),
    Phi(z,omega)=q sqrt(z²-1) eta.                     (II.1)

The square root is the single-valued branch on Omega with quotient
by z tending to one at infinity. It is positive for real z>1
and is fixed by coefficient conjugation. The variables relate
by z=sqrt(1+xi²) for real xi>0. Their complex branch points differ:
the C142 radial cut is [-1,1] in z, while the regular xi equation
has singularities ±i. No prolate sqrt(xi²-1) is used.

The exact reviewed C142 result used here is PROOF.md §§1–6 and
Lemma 8.1, with the direct alpha=0 endpoint in §9.1, at commit
f4788f132341cad3e94de5e98ab789add29b72bb; proof SHA-256
f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353.
Its actual original run 20261015T174455Z_bf98fee39a42 returned
correct with no critical errors and no gaps. This is historical
credit, not a verdict on this new integration.

Here is its complete used continuation/growth assertion. There is
a real complete joint orthonormal basis Y_j of the WHOLE sphere
for A=-Delta_S²+q²(1-eta²), B=-L_12², with joint eigenvalues
0<=beta_j<=lambda_j. At every index the actual outgoing radial
mode r_j=R_j^+/R_j^+(z_s) is nonzero in its normalization, and

    z²(z²-1)r_j''+(2z³-z)r_j'
          +(q²z⁴-lambda_j z²+beta_j)r_j=0.             (II.2)

The actual wall-plane coefficients are
a_j=integral_S² exp(iqs eta)Y_j dOmega. The full sums

    S0(z,omega)=sum_j a_j r_j(z)Y_j(omega),
    W(z,omega)=exp(iPhi(z,omega))-S0(z,omega)            (II.3)

and every fixed derivative converge normally on compact subsets of
Omega×Q, with all multiplicities retained. They are single-valued.
The physical field e^(i theta0)W(z(x),omega(x)) is Helmholtz on
ALL R3\K and equals U_A0 on its complete exterior.

With F^sharp(z,omega)=overline(F(bar z,bar omega)), the two amplitudes
defined BEFORE any restriction satisfy

    max(|e^(-iqz)S0|,|e^(iqz)S0^sharp|)
         <=C_A exp(B_A(1+||omega||))/|z|,
         |z|>=R_*, omega in Q.                        (II.4)

C142 pays these constants from actual fixed exterior data and full
modal estimates, not from an unknown norm of a continued field.
Its choices, in its locally defined notation, are
R_*=16(1+z_s), gamma=2+sqrt(2)q,
C_A=max(1,2 C_I C_G gamma C_S), B_A=2(a_S+8B0),
B0=exp(qs+q²), N=max(2,ceil(q²)+2),
C_S=6(N+2), a_S=N+2+2q, and
C_I=sqrt(4pi)e^(qs)[1+e^(qs)max(1,qs)]+sqrt(4pi)N!.
The constant C_G=sqrt(4pi)C_ker C_src is paid there by the actual
two Green layers with the fixed physical trace and conormal norms
and explicit kernel disk |1/z|<=1/[16(1+z_s)].
The preceding full reference module O uses that same fixed inverse
only for the initial derivative estimate, and proves its disk
limit separately. This new packet does not derive any perturbed
forward inverse or replace stage11a26's task.

For the exact C0 criterion set sigma=1, b0=z_s, Sigma=K.
Formula (I.1) together with z=sqrt(1+xi²) proves the required real
diffeomorphism and nonsingular Jacobian for all z>1, including the
axes. K is planar, compactly inside A0, at positive distance from
its wall. The reference ellipsoid has connected material, boundary
and own exterior and is legal CB. This pays C0.

Equation (II.3), its actual identification, homogeneous equation,
full derivative convergence and whole z_s-layer zero trace pay C1.
They specify the field throughout R3\K, not a formal separated germ.

For C2 use q>0, v=d, theta0=kd·c and exactly (II.1).
Both phases are retained: Phi^sharp=Phi and

    Phi-qz(d·omega)=q(sqrt(z²-1)-z)eta,
    |Phi-qz(d·omega)|<=q||omega||.                    (II.5)

The last inequality follows from the infinity-normalized root identity
sqrt(z²-1)-z=-1/[z+sqrt(z²-1)], whose modulus is less than one
on Omega (the exterior-disk Joukowski parametrization).
Thus C_Phi=q is valid; it is not zero in the oblate case.
Equation (II.4) pays C2a with C=C_A,B=B_A,Z=R_* on ALL Q.

For C3 choose real omega0!=±d and a real orthonormal tangent pair
u1,u2. The complete two rulings are

    e_±=u1±i u2,
    omega_±(mu)=omega0+e_±(mu-d·omega0)/(d·e_±).        (II.6)

Because omega0·e_±=e_±·e_±=0, both full lines lie in Q.
If d·e_±=0, reality gives d·u1=d·u2=0, forcing omega0=±d.
Their denominators are consequently nonzero, and
||omega_±(mu)||<=1+sqrt(2)(|mu|+|d·omega0|)/|d·e_±|.
The Jacobian near every real point was paid above. Both complete
functions W and W^sharp are restricted to the SAME line. This
pays C3 without inferring reflected data from a different incidence.

For C4 the exact C142 Lemma 8.1 applies at alpha=0. We reproduce
its whole-layer mechanism to fix its range. If W(u,.)=W(v,.)=0
on S² for 1<u<v, the complete joint coefficients rho_j of W obey

    (T rho_j')'+(q²z⁴-lambda_j z²+beta_j)rho_j/T=0,
    T=z sqrt(z²-1),   rho_j(u)=rho_j(v)=0.

Multiplication by conjugate(rho_j) and integration give

    integral_u^v T|rho_j'|²
      +integral_u^v (lambda_j z²-beta_j)|rho_j|²/T
       =q² integral_u^v z⁴|rho_j|²/T.                 (II.7)

Since 0<=beta_j<=lambda_j, every mode with
lambda_j>q²v⁴/(u²-1) vanishes exactly. Compact resolvent leaves
finitely many modes, with every multiplicity included. Their
nonsingular real ODEs continue to z>1. With
V_j=(z²(z²-1))^(1/4)rho_j, the equation is
V_j''+(q²+potential_j)V_j=0, where potential_j is real and
O_j(z^-2). The energy |V_j'|²+q²|V_j|² has derivative bounded
in modulus by |potential_j| times that energy divided by q.
Gronwall bounds it at infinity, hence rho_j=O_j(1/z).
The resulting FINITE exact sum is a smooth Helmholtz field off K
and O(1/|x|). It equals the full actual continuation on the open
shell. Unique continuation in the connected exterior of the
smaller whole confocal ellipsoid carries this equality to infinity,
where the actual field is p+O(1/|x|), |p|=1: a contradiction.
Thus a second whole layer cannot vanish. This is exactly the
current-coordinate C142 certificate, not an extension of C048's
prolate-only whole-layer statement. It gives C4 on either side
of z_s, since the z_s-layer already vanishes.

The remaining reviewed analytic input in f0504 part 4 is also
available at exactly its stated scope: a closed connected pure
analytic curve in C_mu×(C_z\[-1,1]), radially bounded over bounded
mu disks and satisfying
|Im(q_*(mu-1)z)|<=L_*(1+|mu|), q_*>0, r_*>=4,
L_*>=q_*r_*, has constant z if it contains a point with real z>1.
Its accompanying local-branch statement includes the closed pure
curve part, all ramified branches and closed connected curve
components. This is C142 Lemma 6.1's full reconstruction of C140
Lemmas 5.1–5.2 and C139 §2.2. Its compact-cut maximum comparison
retains nonzero costs at all added segment ends; it assumes no
global proper projection or finite sheet count. The exact original
carrying proof and original review were read.

All C0–C4 and declared analytic inputs of native fact
f0504a2b98a31670 part 4 have now been certified. That accepted
part gives that the actual exterior nonzero set
G_A0\{U_A0=0} is polygonally path connected and contains a full
far exterior. In particular every complete component is unbounded.
This is exactly condition (W) needed by its part 2. Bare
ellipsoid identifiability was not substituted for (W).

## III. One reference physical complex tube, including both axes

Work on the fixed compact Acal of (C.3). On its real points,
the discriminant D of (I.1) is strictly positive and the positive
root t is strictly positive. Compactness gives positive minima.
The polynomials R,v,D are now evaluated using the complex bilinear
dot. By uniform continuity, choose tau_geom>0 so that on a
neighborhood of closure(T_(2tau_geom)(Acal)) the principal square
root of D is defined by Re D>0, t has positive real part, xi=sqrt(t)
has positive real part, and sqrt(1+xi²) is the branch positive on
the real shell. Decrease this width to make z=sqrt(1+xi²) have
Re z>1 throughout. All operations in (I.1) are holomorphic there
and commute with conjugation. The angular inverse lies in Q by
the same algebra as (I.2); the real inverse identities extend
holomorphically.

Define H0 there by the actual C142 composition (II.3). It is
holomorphic. Its holomorphic Helmholtz expression vanishes on the
real open shell, so successive one-variable identity theorems
give zero on a complex neighborhood; then identity on the connected
tube gives zero throughout. The tube is connected because it is
the union of intersecting balls centered along the connected shell
Acal. This supplies the reference realization requested in C.3.

For every holomorphic physical field F on one of these conjugation-
invariant domains define F^sharp(zeta)=overline(F(bar(zeta))),
where zeta is the physical point in C3. This is holomorphic on the
same domain. This physical reflection agrees with coefficient
reflection after composition with the inverse coordinates, which
commute with conjugation. It is distinct from an extra incident field.

Now fix the S,tau of F1. Set
b_-=b_c/2, b_+=ell-1/2, I=[b_-,b_+] and
K_w=X(I×S²). Let R_h={xi in C:dist(xi,I)<h}.
Choose h,tau_ang>0 so small that

    closure(R_4h) is in Re xi>0 and |Im xi|<1/2,
    4h<b_-/4, 4tau_ang<min(S,b_-/4),
    a[(M_r+1)4h sqrt(1+32tau_ang²)
       +sqrt(1+b_+²)(4tau_ang+8tau_ang²)]<tau/2.       (III.1)

Here M_r is a fixed bound on the derivative of sqrt(1+xi²)
on a preliminary closed convex neighborhood of I avoiding ±i.
All these choices exist by decreasing h,tau_ang. For j=2,3,4 let

    U_j=R_(jh)×Q_(j tau_ang),       Omega_j=X(U_j).     (III.2)

For omega=u+iv in Q_4tau_ang, u·v=0, |u|²=1+|v|².
With e=u/|u|, one has
||omega||<=sqrt(1+32tau_ang²),
||omega-e||<=4tau_ang+8tau_ang².
Comparison to X(xi_r,e), xi_r in I with |xi-xi_r|<=4h,
then gives exactly the upper displacement in (III.1).
Thus closure(Omega_4) is compactly contained in T_tau(Acal).

We verify that these are physical biholomorphic domains, not only
parametrized images. On U_4, using eta=d·omega,

    Re(xi²+eta²)
       >=(b_--4h)²-(4h)²-(4tau_ang)²>0.

Equations (I.3) hold algebraically. The physical principal root
sqrt(D) equals xi²+eta², because this root has positive real part.
Formula (I.1) therefore yields t=xi² and then the same xi, as
Re xi>0. Its angular formula recovers exactly omega. Hence X
has a holomorphic inverse and full rank on U_4, including the two
real axes. Its derivative obstruction xi²+eta²=0 is excluded
explicitly. Consequently Omega_j are open, conjugation invariant,

    K_w subset Omega_2,
    closure(Omega_2) compactly inside Omega_3,
    closure(Omega_3) compactly inside Omega_4.          (III.3)

The sets Q_t are connected: for u+iv as above the path
lambda ->sqrt(1+lambda²|v|²)e+i lambda v joins it to e in Q_t,
and S² is connected. All products are bounded. Their definition
uses the SAME supplied H_g on the one tube, by restriction; no
new germ or new inner depth is requested.

## IV. The reference quotient: meridional carriers and axial fibers

Axial symmetry of the reference and the ORIGINAL plane puts the
full reference field in the B=0 sector. The detailed proof and
normalizations are internal module O, §1. In C142 variables this
means

    W(z,omega)=w(z,eta),    eta=d·omega,                (IV.1)

where w is single-valued holomorphic on Omega×C; normal convergence
follows either from O's entire angular bounds on each compact
and C142's radial compact bounds, or directly by restriction of
the full field to the fixed ruling

    omega(mu)=e1-i mu e2+mu d.                         (IV.2)

It lies in Q, satisfies d·omega(mu)=mu, and is exactly (II.6)
with omega0=e1, u1=e2, u2=d and the plus sign. The B=0 expansion
is a sum of entire functions of eta, so (IV.1) holds on all Q.
The reflected field likewise equals w^sharp(z,eta).
In particular restricting W^sharp to (IV.2) is the SAME meridional
w^sharp; one is not reflecting the line in place of the full field.

Every nonconstant common curve germ of w,w^sharp through any
(z,eta) with real z>1 has constant z. To see the exact premises,
(II.4) on (IV.2) gives the two amplitudes and local radial
boundedness, and (II.5) retains the oblate phase correction.
At common zeros,

    exp(i(Phi-qz))=e^(-iqz)S0,
    exp(-i(Phi-qz))=e^(iqz)S0^sharp.

The larger modulus, followed by logarithms and the bound (II.5),
gives |Im(qz(mu-1))|<=L_line(1+|mu|) with finite fixed L_line,
including bounded z by direct estimation. The common set is
proper, since at mu=0 and large positive real z the incident
value has modulus one and S0=O(1/z).
The local analytic branch statement produces a closed connected
pure curve carrier for any common curve germ. The compact-cut
law in II makes z constant on that carrier. This argument is the
exact same-line C142 Lemma 6.2, with no reality condition on mu.

Since w(z_s,eta)=0 on the real interval and is entire in eta, it
vanishes identically there. Define the holomorphic quotients on
Omega×C, removing the apparent wall pole,

    r0(z,eta)=w(z,eta)/(z-z_s),
    r0^sharp(z,eta)=w^sharp(z,eta)/(z-z_s).             (IV.3)

The radial integral of the derivative defines them jointly across
z=z_s. Moreover r0(z_s,.) is not identically zero. Otherwise the
reference field and its full gradient would vanish on its entire
wall: the angular derivatives of the zero wall trace vanish, and
the radial derivative would vanish as well. The real coordinate
map has full rank, so both physical Cauchy traces would be zero.
Extending the actual field by zero through a small wall patch
would produce a distributional Helmholtz solution (both interface
terms vanish). Its harmonic lift exp(kt)U(x) in one extra real
variable is weakly harmonic, hence real analytic; zero on the
material side would continue to the whole connected own exterior.
This contradicts U=p+O(1/|x|), |p|=1.
This proves generic wall multiplicity one while permitting arbitrary
individual higher-multiplicity or critical angular zeros.

At every (b,eta_*) with real b>1 the common-zero germ of
r0,r0^sharp is empty or zero dimensional. A nonisolated common
zero would contain a nonconstant local analytic curve branch,
also common to w,w^sharp. The previous carrier argument forces
z=b constant. If b!=z_s its nonconstant angular projection makes
w(b,.) identically zero, contrary to C4. If b=z_s it instead
makes r0(z_s,.) identically zero, contrary to the Cauchy argument.
This handles singular and ramified branches as well as smooth ones.

On Omega_4 let h0=H0∘X and define the actual reference quotients

    P0=H0/(xi-s),       Q0=H0^sharp/(xi-s).

They extend holomorphically across the known wall. On product
coordinates their relation to (IV.3) is

    P0∘X=e^(i theta0) [(xi+s)/(z+z_s)] r0(z,eta),
    Q0∘X=e^(-i theta0)[(xi+s)/(z+z_s)] r0^sharp(z,eta),
    z=sqrt(1+xi²).                                   (IV.4)

The multiplier is a holomorphic unit near the whole real shell.
The derivative dz/dxi=xi/z is nonzero there. Thus at a real
common zero the meridional common-zero germ is isolated also in
(xi,eta). Locally the full common-zero set is contained in one
fiber of (xi,omega)->(xi,d·omega). In the frame e1,e2,d that fiber is

    xi=b, omega3=eta_*, omega1²+omega2²=1-eta_*².      (IV.5)

It has complex dimension one. At eta_*=±1 it is the union of
the two lines omega1+i omega2=0 and omega1-i omega2=0; their
intersection and projection criticality are retained. At other
values it is a complex curve. Biholomorphy from III therefore gives

    dim_C({P0=Q0=0},x)<=1 for EVERY x in K_w.           (IV.6)

This is the required three-variable assertion. It follows from
the exact oblate full field and its wall quotient, not from the
bare exact-ellipsoid uniqueness conclusion and not from a claim
that all reference zeros are regular.

## V. Fixed proper projections and stability for the full complex pair

We give the local dimension argument for changing functions, rather
than interpreting a fixed-map semicontinuity theorem as a theorem
about arbitrary shape parameters.

The exact complex-analysis inputs are the following. In a complex
space whose global holomorphic functions separate points, every
compact analytic subset is finite. A proper holomorphic map with
finite fibers has source dimension at most target dimension.
These are Jean-Pierre Demailly, Complex Analytic and Differential
Geometry, version 2012-06-21, Chapter II Theorem 5.9 and Lemma 8.1(a),
printed pp.104,116; the side-boundary method is in the full proof of
Proposition 8.2, pp.116–117. Here the fibers lie in an open ball in C²,
whose two coordinate functions separate points, and “finite map”
means precisely proper with finite fibers. All source spaces are
analytic subsets of finite-dimensional complex manifolds.
The exact statements, definitions and these proofs were read from
the fixed primary text; no infinite-dimensional parameter theorem
or smooth-transversality assumption is being invoked.

At x in K_w with (P0,Q0)(x) nonzero, choose a small ball with compact
closure in Omega_2 on which the norm of the pair has a positive
minimum. Small uniform pair perturbations are zero-free there.

At a common zero x, (IV.6) gives finitely many local positive-dimensional
irreducible components, each a complex curve. Choose a complex
linear coordinate w, centered at x, which is not identically zero
on any of these finitely many germs. Forbidden linear forms constitute
a finite union of proper linear subspaces, so such a coordinate
exists. Complete it to coordinates (w,zeta), zeta in C².
The intersection of the reference analytic set with w=0 is isolated
at x. Choose a sufficiently small closed fiber ball Bbar_beta in
that plane containing no other zero. Its boundary has a positive
joint margin. Continuity then gives alpha>0 such that

    closure(Delta_alpha)×closure(B_beta) compactly inside Omega_2,
    m_x=min_(closure(Delta_alpha)×partial B_beta)
                       (|P0|²+|Q0|²)^(1/2)>0.        (V.1)

A zero-dimensional reference germ has the same construction.
No differential of the pair is required to be nonzero.

For any holomorphic P,Q on Omega_2 with
sup_Omega_2(|P-P0|+|Q-Q0|)<m_x/2, the common zero set misses the
entire side boundary in (V.1). Its projection from
Delta_alpha×B_beta to Delta_alpha is proper: the preimage of a
compact base set is closed in its product with the closed fiber
ball and cannot meet the fiber boundary. Each fiber is consequently
a compact analytic subset of the open ball B_beta. The stated
compact-analytic-set result makes it finite. The finite-map dimension
bound gives complex dimension at most one. Equivalently a hypothetical
component of dimension at least two has, on its regular maximum-rank
stratum, positive-dimensional fibers over a one-dimensional base,
contradicting finiteness. This argument includes all singular points
and all components.

Take smaller neighborhoods compactly inside these products or
zero-free balls. A finite collection covers the compact K_w.
The minimum of their positive margins gives eta_*>0, and their
union gives an open V, K_w subset V compactly inside Omega_2, such that

    sup_Omega_2(|P-P0|+|Q-Q0|)<eta_*
       implies dim_C({P=Q=0},z)<=1 for every z in V.   (V.2)

Every chart, projection, side boundary, and positive tolerance has
now been fixed from the reference and the supplied positive tube
width, before g,H_g or B.

## VI. The actual moving-wall division and both conjugate equations

Let e=||g||_S. Initially require

    e<min(epsilon_F,s/4,1/4,h/2).                     (VI.1)

The known material (C.1) is legal. Its wall is the embedded smooth
graph of S² under the real diffeomorphism X. Since s+g>=3s/4>0,
the complete material includes N_(s/2), so it is open at K.
Decreasing xi at fixed omega reaches this connected open ellipsoid,
proving material path connectedness. The full wall is connected,
and increasing xi reaches one outer level from every exterior
point, proving its complete exterior connected. These facts
also identify the entire boundary, with the stipulated one-sided
property. In particular K_b_c is compactly inside D_g.

For the wall identity we must use the actual field, not merely the
formal graph equation. The real region

    E_g={X(xi,omega):s+g(omega)<xi<ell, omega in S²}

is connected: increase xi to a fixed level above s+1/4, connect on
that sphere, then decrease. It lies in the true G_D_g and in the
supplied tube, and contains Q_ext. F3 and F4 give H_g=U_D_g on
E_g by unique continuation. Smooth actual Dirichlet traces and
holomorphic continuity to the wall give

    H_g(X(s+g(omega),omega))=0 for all real omega.     (VI.2)

Write h_g=H_g∘X on U_4. Since e<h/2, the complex graph s+g
lies in R_h. The function h_g(s+g(omega),omega) is holomorphic
on Q_(4tau_ang). A holomorphic function vanishing on the real
sphere vanishes on that connected quadric neighborhood: in local
charts omega=(u1,u2,sqrt(1-u1²-u2²)) after a real rotation,
apply the one-variable identity theorem in u1 and then u2, and
then continue over the connected Q_(4tau_ang). The same argument
on Q_S gives g^sharp=g. Therefore (VI.2) holds for every complex
omega in Q_(4tau_ang), for h_g and h_g^sharp.

Define the actual known-wall factor in the physical coordinates by

    f_g(z)=xi(z)-s-g(omega(z)).                        (VI.3)

It is holomorphic on Omega_4 and fixed by sharp. On U_2 set

    P_g∘X(xi,omega)
       =integral_0^1 partial_xi h_g
          (s+g(omega)+u[xi-s-g(omega)],omega)du,
    Q_g∘X(xi,omega)
       =integral_0^1 partial_xi h_g^sharp
          (s+g(omega)+u[xi-s-g(omega)],omega)du.        (VI.4)

The radial stadium R_2h is convex and contains both endpoints
of each segment. Holomorphic parameter integration therefore
defines holomorphic quotients, and the fundamental theorem of
calculus and the exact complex wall identity give

    H_g=f_g P_g,      H_g^sharp=f_g Q_g on Omega_2.    (VI.5)

Thus division is paid jointly THROUGH the known wall, even at its
critical field zeros. No positive lower bound on |f_g| or on the
known conormal is used.

Put d_H=sup_T_tau(Acal)|H_g-H0|<=m(e), and let

    M2=sup_(closure(R_3h)×closure(Q_2tau_ang))
                                  |partial_xi² h0|<infinity.

For every xi in R_2h the radial disk of radius h is contained in
R_3h. The same full-tube error and Cauchy's estimate give
|partial_xi(h_g-h0)|<=d_H/h on R_2h×Q_2tau_ang.
In the baseline integral with g=0, the reference arguments in
(VI.4) differ by (1-u)g(omega). Their joining segment remains in
R_2h. Integrating its derivative bound gives

    sup_Omega_2 |P_g-P0| <=d_H/h+(M2/2)e,
    sup_Omega_2 |Q_g-Q0| <=d_H/h+(M2/2)e.               (VI.6)

Conjugation invariance makes the reflected bound identical. The
integral formula is proved here directly; it is not a black-box
division assertion for an unspecified parameter topology.

If

    e<eta_*/[4(1+M2)],       m(e)<h eta_*/8,            (VI.7)

the sum of the bounds in (VI.6) is less than eta_*. By (V.2),

    dim_C({P_g=Q_g=0},z)<=1 for every z in V.           (VI.8)

This is the entire perturbed off-core common-zero estimate,
including the axial and critical strata identified in IV.

## VII. Full ambient C1 realization and the native all-competitor entry

Choose a fixed real smooth chi with compact support in
(s/2,s+1/2), values in [0,1], equal to one near s. For real
xi>0, omega in S² set

    t_g(xi,omega)=xi+chi(xi)g(omega),
    Psi_g(X(xi,omega))=X(t_g(xi,omega),omega).          (VII.1)

Set Psi_g to the identity near K. The definitions agree, because
chi vanishes on a full neighborhood of the lower radial end.
If e<[2(1+||chi'||_infinity)]^-1, then partial_xi t_g>1/2.
At each fixed angle t_g is a smooth increasing diffeomorphism of
(0,infinity) onto itself, equal to the identity near both ends;
its inverse is smooth in the angle by that strict derivative.
Formula (I.1) consequently makes Psi_g a global smooth ambient
diffeomorphism, identity off the fixed compact support shell.
No coordinate singularity at K is differentiated.

Since chi(s)=1, monotonicity sends (0,s) exactly onto
(0,s+g(omega)); it fixes K. Thus

    Psi_g(A0)=D_g                                    (VII.2)

for the entire material, not only the boundary.

For every fixed S>0, finitely many sphere charts with complex
polydisk closures in Q_S give by Cauchy's estimate a fixed
C'_S bounding the first real angular chart derivatives of g
by C'_S e. Each g is smooth, with no uniform higher derivative
bound needed. On the support shell enlarge the xi interval to
[s/4,s+1] and require e<min(s/4,1/4). In each of a fixed finite
atlas write Y=X^-1 and F_g(xi,u)=(xi+chi(xi)g(u),u).
Let M_X,M_Y>=1 bound DX,D²X and DY on these fixed enlarged
chart domains, including all chart metric constants. Then

    |F_g-id|<=e,
    ||DF_g-I||<=(||chi'||+||chi|| C'_S)e,
    D Psi_g-I
       =[DX(F_g)-DX]DY+DX(F_g)(DF_g-I)DY.             (VII.3)

Integration of D²X along the radial segment bounds the first
difference by M_X e, and |Psi_g-id|<=M_X e.
Taking the finite maximum and using identity outside the support
gives the FULL ambient norm bound

    sup_R3 |Psi_g-id|+sup_R3 ||D Psi_g-I||<=C_map e,
    C_map=M_X[1+M_Y(1+||chi'||+||chi|| C'_S)].          (VII.4)

All these constants are fixed before g. The support and
closure(D_g) lie inside B_r(0), by the explicit level ell and
r choices in S.md. Take the three distinct origin-centered radii
for the native theorem to be R_native=r, S_native=r+1,
L_native=L=r+3. Psi_g is the identity outside B_(r+1).

Section II established the EXACT condition (W) for A0 using
native f0504a2b98a31670 part 4 only after all C0–C4 inputs.
Its accepted part 2, with these radii, now supplies a fixed
delta_amb>0 such that

    sup|Psi-id|+sup||D Psi-I||<delta_amb

for a smooth map identity outside B_(r+1) gives, for every legal
matching B of D=Psi(A0),

    O_D=empty,
    B!=D implies closure(B) compactly contained in D. (VII.5)

Here E(D,B) is the unbounded component of G_D intersection G_B,
and O_D=G_D\closure(E(D,B)) is the COMPLETE known-side filled
open region, including all hidden common-fluid components.
That accepted theorem has no initial B size, norm, topology,
analytical regularity, focal-containment or nesting premise.
Its part 0 pays the actual zero-extension H1 and material-volume
continuity used in part 2. We do not infer a small closed-defect
capacity from the C1 bound.

Imposing e<delta_amb/[2(1+C_map)] pays the native hypothesis
by (VII.4). We have now earned strict nesting for every distinct
matching B without presuming any unknown response bound.

## VIII. Every distinct matching competitor is forced into the fixed core

Suppose B is a legal competitor with the same full FF4 data as D_g,
and B!=D_g. Section VII gives closure(B) compactly inside D_g.
The outgoing difference has zero full far field, so Z §2's
complete harmonic Rellich implication gives equality outside a
large sphere. Since G_D_g is connected and contained in G_B,
unique continuation gives

    U_B=U_D_g on ALL G_D_g.                           (VIII.1)

Only this paid actual domain is compared at this stage.

Let b_B=max_closure(B) xi, using the continuous extension of xi.
Since D_g has xi<s+g off K, compact strict nesting gives
b_B<s+e<ell-1/2. Also b_B>0 because a nonempty open material
cannot be contained in the zero-volume K.

If b_B>b_c, let x_* be a maximizing point. It lies off K.
It lies on partial B: if it were interior material, increasing
the nonsingular xi coordinate a little would contradict the
maximum. The entire open confocal shell

    S_B={x:b_B<xi(x)<ell}                             (VIII.2)

is actual own fluid for B, lies in the supplied real tube and
is connected by the explicit paths of I. It contains Q_ext,
because b_B<s+1/4. On that seed, F4 and (VIII.1) identify
H_g with U_B. Both solve Helmholtz on all S_B, so they agree
there by unique continuation.

Write x_*=X(b_B,omega_*). Its increasing radial path
X(b_B+t,omega_*), t>0, stays outside the WHOLE closure(B)
by maximality. Its initial part is in S_B and it reaches
the actual known exterior. Choose a sufficiently small actual
one-sided wall box at x_*, with compact closure in

    D_g intersection V intersection {b_c/2<xi<ell-1/2}.

Its exterior half-box is connected. The initial radial path
lies in it for small positive t and intersects S_B in an open
set. Unique continuation from that intersection gives H_g=U_B
throughout that actual fluid half-box. On its open wall patch M,

    H_g=0,       grad H_g=q_B nu_B,
    q_B=partial_nu_B U_B,                             (VIII.3)

with the original unnormalized field and material-to-fluid normal.

The actual q_B cannot vanish on all M. Otherwise the same
zero-extension Cauchy argument proved in IV, now for the actual
connected own exterior G_B, would give U_B=0 everywhere there,
contrary to its coefficient-one incident plane at infinity.
Choose y in M with q_B(y)!=0. Pick a constant unit phase alpha
so Re(alpha q_B(y))!=0. The real analytic function
Re(alpha H_g) has nonzero gradient there and a real analytic
zero surface. The smooth wall contained in that surface has
the same tangent dimension and projects diffeomorphically to
the common tangent plane; uniqueness of the implicit graph
makes them equal locally. This DERIVES a real analytic actual
wall patch. No analyticity hypothesis on B was used.

The holomorphic function

    A_h=(alpha H_g+bar(alpha) H_g^sharp)/2

has nonzero differential at y and is fixed by sharp. Its
complex zero graph is a smooth complex hypersurface of
dimension two. Its real graph is the wall just obtained.
Restrict H_g and H_g^sharp to this graph. They vanish for both
real graph parameters, so two successive identity theorems
make them vanish on the whole complex hypersurface germ.
Both equations, and both wall parameters, have been retained.

Because y is strictly inside D_g and off K, f_g(y)<0 in
(VI.3). It is a holomorphic unit on a small neighborhood.
Equation (VI.5) therefore puts this complex hypersurface in
{P_g=Q_g=0}, contradicting (VI.8) at y in V.

This rules out b_B>b_c. Hence every such distinct matching
competitor would have

    closure(B) subset K_b_c.                         (VIII.4)

The maximum was taken over the ENTIRE compact obstacle.
No radial representation of B, second whole confocal wall,
regularity of every zero, removal of hidden material, or
containment of the focal disk has been assumed. Its small
wall box and nonzero-conormal point may depend on B; no
constant or threshold in the proof depends on those choices.

## IX. Fixed-height energy excludes the whole core-contained competitor

By (VIII.4) and (I.7), the uniform inverse applies to this actual
B and gives (I.5). The fixed domain Omega_c of (C.4) lies wholly
in its actual G_B. It is connected and contains Q_ext and
neighborhoods of both observation sheets, by the explicit
radial/sphere paths in I. On Q_ext, (VIII.1) and F4 give equality.
Unique continuation of the SAME H_g and actual U_B on Omega_c gives

    U_B(y±delta d)=H_g(y±delta d) for y in closure(P), (IX.1)

including neighborhood traces. This argument does not claim
G_B\K is connected and does not assign values in a hidden
component by analytic continuation without a path.

If also m(e)<j_*/8, reference face approximation (C.2) and F5
give, for every y in P,

    |H_g(y+delta d)-H_g(y-delta d)|
      >= |H0^+(y)-H0^-(y)|
         -|H0(y+delta d)-H0^+(y)|
         -|H0(y-delta d)-H0^-(y)|
         -|H_g(y+delta d)-H0(y+delta d)|
         -|H_g(y-delta d)-H0(y-delta d)|
      >= j_*/2.                                     (IX.2)

There are four separate errors, each at most j_*/8.
The finite height delta was fixed before core, tube and g.

The actual material-zero extension u_B is in H1 on the ENTIRE
normal cylinder C=P+(-delta,delta)d by Z §1. It fills any
material pieces by zero and retains the actual field on every
fluid piece. No homogeneous equation through a material wall
is asserted. Its upper and lower traces equal (IX.1), since
the sheets have neighborhoods in actual fluid. For almost every
y in P its normal slice is a one-dimensional H1 function and

    |u_B(y+delta d)-u_B(y-delta d)|²
         <=2delta integral_(-delta)^delta
                             |partial_d u_B(y+td)|²dt.

This is the one-dimensional fundamental theorem and
Cauchy–Schwarz; Sobolev slicing follows by H1 approximation
on this fixed Lipschitz annular cylinder and Fubini.
Integrating and using (IX.2), the inclusion C subset B_L,
and (I.5) gives the impossible chain

    C_B² >= ||u_B||_H1(B_L)²
          >= integral_C |partial_d u_B|²
          >= |P|j_*²/(8delta)
          > C_B².                                   (IX.3)

Thus no distinct core-contained matching B exists.
Together with VIII and the native reduction this proves (C.6).

The entire source accounting is preserved. For each such
hypothetical strict pair,

    T_B=(Delta+k²)u_B=(partial_nu_B U_B)dS_partial B,
    T_D=(Delta+k²)u_D=(partial_nu_D U_D)dS_partial D,
    T_B-T_D=(Delta+k²)(u_B-u_D).

Equality on G_D and the zero materials give
u_B-u_D=1_(D_g\closure(B))U_B almost everywhere on R3.
This retains the WHOLE shell and all original source walls.
Estimate (I.6) is still valid for the entire T_B, but the
contradiction uses the actual H1 budget, not a source norm
substituted for a slice energy. No limiting screen, vanishing
source on K or Mosco convergence has been selected.

## X. Final thresholds, quantifiers and precise remaining input

Here is the complete admissible order, including every shrinking step.

1. Fix k,d,c,a,s, then ell,r,L, the disk K and the original plane.
   Use the internal Z proof to choose epsilon_0,M_res and C_B.
2. Use the internal O proof to choose P,j_*,M_J. Choose one
   reference approximation height delta as (C.2), with
   |P|j_*²/(8delta)>C_B².
3. Choose b_c satisfying (C.2), and fix Acal, Omega_c,
   Sigma_±, Q_ext, I,K_w. Establish their exact containment and
   paths as I. Choose tau_geom by III. All of these precede g.
4. Obtain S,tau,epsilon_F,m and the actual field supply F1–F5
   from the independent forward task. A smaller positive tau
   may be obtained by restriction; all errors concern the same
   actual H_g. There is no requirement to shrink b_c or delta
   after this supply.
5. For that fixed tau and S choose h,tau_ang and Omega_2,3,4
   by III. Fix the baseline zero-set products, V,eta_* in V
   and M2 in VI. Certify C0–C4/W as II; choose chi,C_map and
   delta_amb for the actual global ambient map as VII.

Let

    epsilon_geom=min(s/4,1/4,h/2,
                         [2(1+||chi'||)]^-1),
    epsilon_pair=eta_*/[4(1+M2)],
    epsilon_map=delta_amb/[2(1+C_map)],
    theta_H=min(j_*/8,h eta_*/8).

Because m(e)->0, choose epsilon_error>0 with
m(e)<theta_H for every 0<=e<epsilon_error.
Finally choose any positive

    epsilon<min(epsilon_F,epsilon_geom,epsilon_pair,
                                        epsilon_map,epsilon_error). (X.1)

All inequalities in VI–IX are then strict as needed for all
||g||_S<epsilon. The only dependence on the forward quantitative
constant is through this last size choice. For m(e)=C_F e one
may take epsilon_error<=theta_H/[2(1+C_F)].
No radius, height, core or complex domain is chosen from B.
Constants may deteriorate at a fixed small positive core or
height; the proof never sends delta to zero after selecting g.

This completes the author proof of the conditional consumer
for EVERY fixed genuine axial oblate reference. The only
independent mathematical interface remaining in this result is
F1–F5 for the actual perturbed original-plane field. The off-core
quotient, both conjugate equations, finite projection stability,
critical and axial fibers, actual accessible nonzero conormal
patch, all-competitor reduction and positive-capacity exit have
all been supplied internally or through the exact accepted
native theorem with its hypotheses paid.

This last completeness assessment is author judgment, not a
verifier verdict. The modules and this integration are still
unverified; no native fact has been written. The exact C142
ellipsoid theorem, C048 fixed-domain foundation and C043phase032
mass/mask/two-source result keep their original scopes. The
accepted prolate theorem 536348d713ad1b11 supplies architectural
comparison only; its small-capacity exit is not used. General
CB uniqueness and nonaxial known-reference perturbations remain
outside this conditional theorem.
