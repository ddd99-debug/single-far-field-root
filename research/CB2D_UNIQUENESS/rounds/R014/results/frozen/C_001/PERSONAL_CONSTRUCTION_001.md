# R014 C — frozen first independent original-plane construction

Verdict: CHECKPOINT. This is an author calculation, not a terminal proof.

RH_MODE = RETHLAS_ONLY. History visibility: supplied isolated task and references
only; no P draft, no other current author's draft. Requested model/effort:
gpt-6-astra/ultra; actual backend weights UNKNOWN. No nested roles, service calls,
memory/search retries, Git or control-state changes. Fixed-file restoration only.

This file was saved progressively and is now the frozen first independent
draft. Its freeze receipt is in RESULT_001.md and CHECKSUMS_001.sha256.
This first-stage handoff does not stop the round.

## 1. Original object and normalization

The original coefficient-one field is always
\(p(x)=\exp(ikd\cdot x)\). Put \(y=kO^Tx\), with \(Oe_1=d\), and derive below
with \(k=1,d=e_1\). A constructed normalized material would be sent to
\(k^{-1}OD\). In the project's two-dimensional normalization,
\(F_{\rm physical}(\theta)=F_{\rm normalized}(O^T\theta)\); there is no extra
power of k because the denominator already contains \(\sqrt{kr}\).
No frequency is selected to fit a fixed physical obstacle.

The desired endpoint is two distinct bounded interiors of smooth embedded Jordan
curves, with one field \(U=p+s\), outgoing s and no source in either exterior,
zero on both entire curves. A common compact core must lie strictly inside both.
Existence of an arbitrary real nodal curve, or a finite Fourier match, is not
that endpoint.

## 2. Candidate I: two complete normal graphs with the actual disk field as base

Write \(H_n=H_n^{(1)}=J_n+iY_n\). For a>0 the exact actual disk solution is

\[
 U_a(r,\theta)=\sum_{n\in\mathbb Z}i^n
 \left[J_n(r)-\frac{J_n(a)}{H_n(a)}H_n(r)\right]e^{in\theta},
 \qquad r\geq a.                                      \tag{2.1}
\]

Here \(e^{ir\cos\theta}=\sum i^nJ_n(r)e^{in\theta}\), obtained by multiplying
the absolutely convergent exponential series in \(e^{i\theta}\) and
\(e^{-i\theta}\). The Hankel combination is outgoing. The Wronskian below
ensures \(H_n(a)\ne0\). The complete trace at r=a is zero.
Every angular order is retained.

The candidate variables are two real periodic normal graphs
\(r=a+h(\theta)\), \(r=b+g(\theta)\), b>a, and the common outgoing field.
For sufficiently small graph norms and a fixed positive margin, both boundaries
are embedded analytic Jordan curves with common core \(r\leq a-\epsilon\).
The exact trace equation is

\[
\begin{split}
0&=e^{i(a+h)\cos\theta}
 +\sum_{n\in\mathbb Z}c_n
 \frac{H_n(a+h)}{H_n(a)}e^{in\theta},\\
0&=e^{i(b+g)\cos\theta}
 +\sum_{n\in\mathbb Z}c_n
 \frac{H_n(b+g)}{H_n(a)}e^{in\theta}.                  \tag{2.2}
\end{split}
\]

The coefficients at the disk base are \(c_n^0=-i^nJ_n(a)\).
These are mathematical outgoing coefficients, never freely assigned physical
normal densities. At an exact first trace, exterior uniqueness identifies the
field with the actual field of the first material. At two exact traces it would
give the desired same-data pair.

Both h and c vary in (2.2), so the common far field may vary along a prospective
solution family. This is not a fixed-disk-far-field continuation. For a concrete
separated chart one can take a=1, b=4 and \(\|h\|_\infty,\|g\|_\infty<1/4\);
the gap is then at least 5/2. No small residual or favorable inverse is claimed
for that chart. The calculation below covers every a<b, and does not depend
on selecting a fortunate finite collection of modes.

### 2.1 A precise analytic sequence space

Use \(\mathcal A_\sigma^m=\{f=\sum f_ne^{in\theta}:
\sum(1+|n|)^me^{\sigma|n|}|f_n|<\infty\}\), m>=2; the real subspace has
\(f_{-n}=\bar f_n\). Multiplication is bounded, by convolution and
\(1+|j+l|\leq(1+|j|)(1+|l|)\). Choose positive margins and a thinner strip
\(\sigma'<\sigma\) so every complex graph argument stays away from r=0,
the chosen Hankel cut, and the source core. Radial evaluation in (2.2) may lose
analytic width: the large-n factor is approximately
\((a/(a+h))^{|n|}\). It is not a bounded map in an unspecified unchanged width.
Taking enough width margin makes the series and its first two derivatives
absolutely convergent in \(\mathcal A_{\sigma'}^{m-2}\).
More explicitly, take \(\rho\) with \(ae^{-\sigma}<\rho<a-\epsilon\)
and keep the real inner graph above a-epsilon. The outgoing series converges
with all fixed derivatives for r>rho; its singular set is confined to the
common compact core \(\overline{B_\rho}\), strictly inside both proposed
materials. Outgoingness follows either from its exterior Fourier solution
on a larger fixed circle or its convergent boundary Green representation
there. This restricts the candidate family; it does not represent every
smooth obstacle by assertion.

Thus the trace map is differentiable as a real map between these specified
width-separated spaces. This assertion is a termwise analytic-series result;
it does not claim an inverse for the nonlinear equations.

### 2.2 Exact second phase and real physical first variation

At the disk base put \(T(\theta)=U_a(b,\theta)\) and
\(b_0(\theta)=\partial_rU_a(b,\theta)\). The symbol b_0 is a derivative,
not the outer radius b.

Using
\[
 J_nH_n'-J_n'H_n=2i/(\pi r),
\]
the actual inner normal derivative is
\[
q_a(\theta)=\sum q_ne^{in\theta},\qquad
q_n=-\frac{2i\,i^n}{\pi aH_n(a)}.                       \tag{2.3}
\]

Differentiate the first full trace in (2.2), keeping h real. Its Eulerian
outgoing field variation W has coefficients
\(\dot c_n=-(hq_a)_n\); hence
\[
 W_h(r,\theta)=-\sum_{n\in\mathbb Z}
   (hq_a)_n\,\frac{H_n(r)}{H_n(a)}e^{in\theta}.           \tag{2.4}
\]

This is the actual physical linear response: it is outgoing, solves Helmholtz,
and has whole Dirichlet trace \(-hq_a\) at r=a. Exterior uniqueness identifies
it with the Eulerian shape derivative whenever the actual shape path is used.
In particular it is not the response to an independently selectable complex
boundary load. Formula (2.2) proves the necessary derivative directly without
assuming a nonlinear right inverse.

The second trace derivative is exactly
\[
 D T[h,g]=W_h(b,\theta)+g(\theta)b_0(\theta).             \tag{2.5}
\]
At each point with \(b_0\ne0\), a real g solves the linear correction equation
\(T+W_h+gb_0=0\) if and only if
\[
 \Im((T+W_h)\bar b_0)=0,\qquad
 g=-\Re((T+W_h)\bar b_0)/|b_0|^2.                       \tag{2.6}
\]
This is just multiplication by \(\bar b_0\) followed by its two real parts,
so it verifies, rather than assumes, the task's projection formula.
Where \(b_0=0\), the equation is \(T+W_h=0\) as a COMPLEX equation.
No such points are deleted or divided through.

The real second-phase operator is therefore the concrete full convolution
\[
 {\cal L}_\perp h
 =-\Im\!\left[
  \bar b_0(\theta)\sum_n\frac{H_n(b)}{H_n(a)}
             \sum_\ell h_\ell q_{n-\ell}e^{in\theta}
 \right].                                               \tag{2.7}
\]
Its required right-hand side is \(-\Im(T\bar b_0)\). The convolution, the
real coefficient constraint, and both n signs are essential.

### 2.3 Exact failure of the concentric subfamily

For b>a, the nth trace coefficient in (2.1) is
\[
T_n=i^n\frac{i[J_n(b)Y_n(a)-J_n(a)Y_n(b)]}{H_n(a)}.
                                                               \tag{2.8}
\]
For fixed positive a<b and n tending to infinity,
\[
 J_n(z)=\frac{(z/2)^n}{n!}(1+O_z(n^{-1})),\qquad
 Y_n(z)=-\frac{(n-1)!}{\pi}(2/z)^n(1+O_z(n^{-1})).
                                                               \tag{2.9}
\]
Consequently
\[
 \frac{J_n(a)H_n(b)}{H_n(a)J_n(b)}
       =(a/b)^{2n}(1+O_{a,b}(n^{-1}))\longrightarrow0,
 \qquad
 \frac{T_n}{i^nJ_n(b)}\longrightarrow1.                  \tag{2.10}
\]
For all sufficiently large n, \(J_n(b)>0\) by its alternating series and
\(T_n\ne0\). Thus no b>a is a second complete concentric zero wall, even
if finitely many low-order annular determinants are set to zero.
This is a full-tail obstruction, not finite sampling.

Proof of the estimates used here: in the J series, the absolute sum of
nonleading terms relative to the first is bounded by
\(\exp(z^2/[4(n+1)])-1=O_z(1/n)\). The integer Y series has a finite negative
part with leading term \(-(n-1)!(2/z)^n/\pi\). The ratio of its jth term
to the leading term is
\((z^2/4)^j(n-j-1)!/[j!(n-1)!]\).
The j<=n/2 terms sum to \(1+O_z(1/n)\); for j>n/2 the factorial denominator
makes their total smaller than every fixed inverse power of n.
The remaining logarithmic-J and digamma series have factorially small
ratios to that leading term. This proves (2.9), uniformly on any fixed
compact positive radial interval. It also proves absolute convergence of
the traces and all fixed derivatives on separated real circles.

Scope: this failure rules out ONLY the concentric subfamily. It does not
exclude noncircular graph corrections, nonnested pairs, or the original class.
No fixed-fiber finiteness premise has been used.

### 2.4 First obstruction that survives real shape freedom

For b>a, \(H_n(b)/H_n(a)=(a/b)^{|n|}(1+O(1/|n|))\).
Thus propagation of the real inner-wall correction to the outer wall is
exponentially smoothing. Multiplication by the fixed smooth q_a and b_0
preserves compactness on every fixed periodic Sobolev H^s space.
Hence \({\cal L}_\perp:H^s_\mathbb R\to H^s_\mathbb R\) is compact.
It cannot possess a bounded right inverse onto that whole infinite-dimensional
space: otherwise the identity, its product with that right inverse, would
be compact, contradicting the orthonormal Fourier sequence.

This is not a proof that its particular required right-hand side is outside
the range. Analytic spaces with a controlled width loss or a right-hand-side
specific inverse remain possible. The first unproved implication is precisely
that such real corrections exist with costs permitting the nonlinear iteration
and positive wall separation. A finite singular-value calculation does not
pay this implication.

## 3. Historical carrying boundary

R013 MAIN002 section 9 was read completely. It proves conditionally that a second
whole exterior zero wall already realizes the original second obstacle.
It retains the nonzero annular remainder
\[
 S_{\Gamma_{\rm out}}q_{\rm out}
 -S_{\Gamma_{\rm in}}q_{\rm in}=\mathbf1_AU,
\quad
(\Delta+1)(\mathbf1_AU)
=q_{\rm in}\delta_{\Gamma_{\rm in}}
-q_{\rm out}\delta_{\Gamma_{\rm out}}.
\]
Nothing in the present calculations sets this remainder to zero.
The R013 finite-fiber proof itself is not used or re-proved.

The entire supplied C095 excerpt was read. It is an excerpt of source lines
1–30 and 1594–2044, not the complete old proof. Its source-binding hash agrees.
Its actual illumination mechanism uses large common solid tori in three
dimensions, their complete coupled physical inverse, a local-input section
with real controls, larger-space compact coefficient tails, and simultaneous
feedback and control-zero degree. Those estimates and the omitted Module I
are not planar premises here. Disconnected tori, meridian geometry, a free
complex incident perturbation, or a finite-dimensional degree by itself do
not solve (2.2).

The exact obligations extracted from that excerpt are as follows.

1. The original plane is imposed on every common component. A block
   combined-field inverse solves the complete density, including each
   diagonal singularity, opposite arc, off-diagonal blocks and repeated
   scattering. Real changes of the torus locations produce the desired
   complex local coefficients; prescribed complex surface densities do not.
2. The central local-input section must work for every small input in a
   specified infinite analytic space, produce real whole walls and real
   finite controls c, and retain a positive geometry neighborhood.
   Its omitted old inverse cannot be replaced by the word “section.”
3. With S_C[f] the actual outgoing correction of the entire common material
   C, the full system in the excerpt is
   \(v=U_C[p]-q_\lambda+S_C[w(v,\lambda)+c(v,\lambda)Q]\)
   AND \(c(v,\lambda)=0\). At a root, its global physical field is
   \(p+w+S_C[p+w]\). Discarding central-to-common feedback changes this
   equation.
4. The degree is applied only after boundary avoidance is proved on both
   the parameter annulus and input ball. Its finite-dimensional zeros
   pass to a full-function limit using the quantitative tail
   \(\|(I-P_N)v\|_{X_L}\leq2^{-N-1}\|v\|_{X_{2L}}\).
   A separate, arbitrary choice of a feedback fixed point need not be
   continuous, and is not the excerpt's argument.
5. All distances and tube radii are finite and positive at the endpoint.
   For planar Jordan materials, separated common disks/tori and a central
   component are not an admissible material, and a connection changes
   every affected wall and the physical response.

There is also a concrete dimensional cost before topology. For a fixed
planar disk B translated to R omega, its actual original-plane scattered
field on a fixed compact near the origin has leading term
\[
 \frac{e^{i\pi/4}}{\sqrt{8\pi R}}\,
 e^{iR(1+d\cdot\omega)}F_B(-\omega;d,1)\,
 e^{-i\omega\cdot x}+O(R^{-3/2}).                       \tag{3.1}
\]
This follows by translating the ACTUAL disk solution and expanding
\(|x-R\omega|=R-\omega\cdot x+O(R^{-1})\); it retains the unit plane.
For a fixed finite separated collection with separations comparable to R,
the exact combined-field block inverse differs from the fixed isolated
disk blocks by O(R^{-1/2}). Consequently the total local illumination
still tends to zero like O(R^{-1/2}), while central outgoing feedback
has two propagation factors and is O(R^{-1}).
These estimates follow from separated Hankel kernels and a finite block
Neumann series, with disk sizes and count fixed. They do not apply with
sizes/count varying without further bounds. The old three-dimensional
ring's order-one local illumination therefore has no automatic
fixed-finite-planar-disk counterpart. This observation is a transfer
boundary, not a theorem forbidding any connected planar illumination
device.

The operator space in this diagnostic is the finite product of C(Gamma)
spaces on the fixed disk circles, and the representation is
\(D-i\eta S\), eta>0. Its diagonal trace operator is \(I/2+K-i\eta S\).
The logarithmic kernels are compact by truncating a uniformly integrable
diagonal strip. If its density lies in the kernel, the exterior potential
has zero Dirichlet data and outgoingness, hence vanishes by the circle
flux/ODE argument. The jump relations give the interior field
\(\partial_\nu w=i\eta w\); the imaginary Green identity forces w's
boundary trace zero, then both Cauchy data zero, so the density is zero.
Finite-rank approximation gives invertibility of this Fredholm
index-zero operator. Separated cross kernels and their source-normal
derivatives are uniformly O(R^{-1/2}) in absolute value on the fixed
circles. This supplies the stated planar block estimate directly.
No three-dimensional torus inverse is imported.

## 4. Current source facts

The Bessel definitions, outgoing asymptotic, Wronskian and large-order forms
were checked against the primary NIST DLMF, with the necessary uses derived
above. Source identifiers: paper_id=NIST-DLMF; arXiv_id=not applicable;
formula_ids=10.2.1, 10.2.2, 10.2.5, 10.5.3, 10.8.1–10.8.2,
10.19.1–10.19.2.
Links: https://dlmf.nist.gov/10.2 ,
https://dlmf.nist.gov/10.5 , https://dlmf.nist.gov/10.8 ,
https://dlmf.nist.gov/10.19 .
These are special-function identities, not an imported inverse-scattering
theorem or an imported planar nonlinear inverse.

## 5. A calculated nonlinear phase residual for Candidate I

Let t=b-a tend to zero only for this diagnostic. It is NOT a construction
allowed to lose distinctness. The polar Helmholtz equation and U_a(a)=0 give
\[
 U_{rr}(a)=-q_a/a,\qquad
 U_{rrr}(a)=(2/a^2-1)q_a-q_a''/a^2=:C_a.
\]
All derivatives here are complete convergent Fourier series. Therefore
\[
 \begin{split}
 T&=tq_a-\frac{t^2}{2a}q_a+\frac{t^3}{6}C_a+O(t^4),\\
 b_0&=q_a-\frac t a q_a+\frac{t^2}{2}C_a+O(t^3),\\
 \Im(T\bar b_0)&=\frac{t^3}{3a^2}\Im(q_a''\bar q_a)+O(t^4).
 \end{split}                                                \tag{5.1}
\]
The remainders hold in every fixed C^m norm for t in a small fixed interval,
by the radial analytic-series bounds. This computes the second phase instead
of treating it as a free complex error. Moreover
\[
 \Im(q_a''\bar q_a)=\partial_\theta\Im(q_a'\bar q_a).
\]
Its angular average vanishes; that scalar compatibility alone says nothing
about its whole function. Shrinking t makes the raw residual small while
collapsing the pair, so this diagnostic cannot be counted as N.

For an actual real perturbation h=cos(l theta), formula (2.4) becomes
\[
 (W_h)_n(b)=-\tfrac12
 \frac{H_n(b)}{H_n(a)}(q_{n-l}+q_{n+l});                 \tag{5.2}
\]
for h=sin(l theta), replace the parenthesis/2 by
\((q_{n-l}-q_{n+l})/(2i)\). These are explicit responses of REAL physical
shape controls, including their infinite off-diagonal coupling to the
original illumination. They cannot be replaced by one independent complex
coefficient per outer mode.

The remaining scalar flux must not be misreported as a new obstruction.
Green's identity for the actual annulus a<r<b gives, with arclength measures,
\[
 \int_{r=b}\Im(T\bar b_0)\,ds=0,\qquad
 \int_{r=b}\left(W_h\bar b_0-\partial_rW_h\,\bar T\right)ds
       =-\int_{r=a}h|q_a|^2\,ds\in\mathbb R.             \tag{5.3}
\]
The inner annular normal is -e_r and W_h=-h q_a, which fixes the sign.
In particular
\(\int{\cal L}_\perp h\,ds=
\Im\int\partial_rW_h\,\bar T\,ds\).
At an exact outer zero wall the range has zero mean, but away from a
root the second term cannot be dropped. This is classical compatibility,
not an extra condition disproving or constructing a pair.

## 6. Candidate II: symmetric two-source interference in a common material core

This is a different exact field ansatz, not another disk radius. Put source
points \(z_\pm=(0,\pm a)\), a>0, and define
\[
 V_a(x,y)=e^{ix}-
 \frac{H_0(\sqrt{x^2+(y-a)^2})+
       H_0(\sqrt{x^2+(y+a)^2})}{2H_0(a)}.                \tag{6.1}
\]
The incident coefficient remains exactly one. The two added terms are
outgoing mathematical sources; with the fundamental solution convention
\(\Phi=iH_0/4\), each coefficient multiplying Phi is \(2i/H_0(a)\).
No physical source may remain in the final fluid. The intended endpoint
would require two closed curves enclosing BOTH z_+ and z_- with positive
source distance and V_a identically zero on both.

For parametrized whole candidate walls \(X_j(\theta)=(x_j(\theta),y_j(\theta))\),
the exact equation is
\[
 e^{ix_j(\theta)}
 -\frac{H_0(|X_j(\theta)-z_+|)+H_0(|X_j(\theta)-z_-|)}
 {2H_0(a)}=0,\quad j=1,2,\quad\theta\in\mathbb S^1.    \tag{6.2}
\]
Both real and imaginary parts are imposed. This finite source sum is an exact
function and its full far field is
\[
 F_a(\vartheta)=\frac{4i}{H_0(a)}\cos(a\vartheta_2),
 \qquad \vartheta\in\mathbb S^1.                        \tag{6.3}
\]
Thus there is no uncomputed far-field angular tail in this candidate.
The issue is whether its exact zero set contains suitable whole walls.

The concrete attempted first wall is pinned through the source midpoint:
\(V_a(0,0)=0\) exactly. That point is a positive distance a from both
sources. The proposed wall has local graph \(x=f(y)\). Failure of this
seed does not exclude zero curves elsewhere or arbitrary two-source fields.

### 6.1 Full local calculation; the phase graph is actual, not formal

Set \(H=H_0^{(1)}(a)\), \(z=H'/H=u+iv\) and
\(A=1+z/a\). The Wronskian gives
\[
 v=\frac{2}{\pi a|H|^2}>0.
\]
At the midpoint direct differentiation of (6.1) gives
\[
 V=0,\quad V_x=i,\quad V_y=0,\quad
 V_{yy}=A,\quad V_{xx}=-A,\quad V_{xyy}=0,\quad
 V_{yyyy}=-H^{(4)}/H.                                  \tag{6.4}
\]
Since \(\partial_x\Im V=1\), the real analytic implicit-function theorem
applied to ONLY Im V supplies a unique real analytic local graph
\(x=f_a(y)\), with Im V identically zero there. Reflection y->-y makes
f_a even. Every C-infinity complex-zero arc through the midpoint would
lie on this same graph. It remains to check
\(B_a(y)=\Re V_a(f_a(y),y)\).

Write \(f_a(y)=\alpha y^2+\beta y^4+O(y^6)\), with real alpha,beta.
Its second-order equation is
\[
 i\alpha+A/2=0.                                        \tag{6.5}
\]
Consequently a full complex arc first requires
\[
 \Re A=1+u/a=0,\qquad \alpha=-v/(2a).                   \tag{6.6}
\]
At such a parameter the fourth-order equation is
\[
 i\beta-\tfrac12A\alpha^2-\frac{H^{(4)}}{24H}=0.
                                                               \tag{6.7}
\]
The first two terms in (6.7) are purely imaginary. The Bessel ODE gives
\[
 \frac{H^{(4)}}H=1-\frac3{a^2}
       +\left(\frac2a-\frac6{a^3}\right)\frac{H'}H.
\]
Substituting u=-a yields
\[
 \Re(H^{(4)}/H)=-1+3/a^2.                              \tag{6.8}
\]
Thus simultaneous second- and fourth-order vanishing would require a^2=3.

### 6.2 Exact full-function inequality excludes that repair

For all a>0,
\[
 -\frac1{2a}<\Re\frac{H_0'(a)}{H_0(a)}<0.               \tag{6.9}
\]
A self-contained derivation is given in section 7; no unvalidated special
function numerical sign is used. By (6.6) and (6.9), any parameter solving
the quadratic condition must instead have \(a^2<1/2\).
This is incompatible with a^2=3. Indeed, at every quadratic root,
\[
 B_a(y)=\frac{1-3/a^2}{24}y^4+O(y^6),\qquad
 (1-3/a^2)/24<-5/24.                                  \tag{6.10}
\]
Analyticity and the positive distance to the two sources make this a genuine
Taylor expansion with a bounded local remainder. For each fixed a satisfying
(6.6), reduce the neighborhood so the remainder is smaller than half the
nonzero quartic term for y!=0. Hence the exact second phase is nonzero
there. No C^4 complex-zero arc, and in particular no smooth wall, passes
through the midpoint for ANY a>0.

This is a scoped failure of the chosen normalized symmetric two-source seed,
not a theorem about all common-core source representations or all original
obstacles. The field was never identified as an actual obstacle field,
because even its proposed first complete wall was not obtained.

### 6.3 The real control acts, but cannot remove the next residual

This seed does have a genuine scalar repair of its quadratic phase; it does
not merely fail by parameter counting. Let
\(C_2(a)=1+u(a)/a\). The small-a series gives C_2(a)->-infinity, whereas
(6.9) gives C_2(1/sqrt(2))>0. At least one quadratic root therefore exists.
At every such root the real Riccati equation
\[
 u'=-1-u/a-u^2+v^2
\]
gives
\[
 C_2'(a)=(v^2+1-a^2)/a>0.                              \tag{6.11}
\]
The real distance a thus moves the second-order phase transversely.
The fourth-order residual (6.10) survives this actual correction with an
explicit strict sign.

For completeness its exact control derivative includes BOTH moving sources
and the change in their normalization. Put
\(r_\pm=\sqrt{x^2+(y\mp a)^2}\), \(C=H_0(r_+)+H_0(r_-)\). Then
\[
 \partial_a V_a=
 -\frac{H_0'(r_+)(a-y)/r_+
        H_0'(r_-)(a+y)/r_-}{2H_0(a)}
 +\frac{C H_0'(a)}{2H_0(a)^2}.                         \tag{6.12}
\]
Source positions are real. Source strength is a mathematical representation
parameter, not a freely imposed actual boundary density. Formula (6.12)
therefore is not mislabelled as a physical obstacle shape response.
The physical response required in the task was explicitly computed in
(2.3)–(2.7) and (5.2). Only a successful whole-wall endpoint could make
Candidate II an actual physical pair.

### 6.4 Costs and safety at this failure

No full wall was obtained, so no second legitimate material, positive
Hausdorff separation between two actual materials, reach bound for their
limits, or all-wall zero certificate is claimed. There are exactly two
known singularities; any eventual endpoint must enclose both strictly.
The local obstruction uses exact derivatives and a controlled analytic
remainder, so an infinite omitted angular/Taylor tail cannot repair it.
Changing to unequal source strengths or adding sources changes the family
and requires solving its new full equations. Those unsolved extensions
are not a hidden assertion of existence.

## 7. Proof of the Hankel modulus inequality used in Candidate II

This section proves the required special-function dependency, rather than
using a quoted Nicholson formula as an opaque carrying lemma.

Define the positive function
\[
 K(t)=\int_0^\infty e^{-2t\cosh s}\,ds,\quad t>0.
\]
Differentiation and integration of
\(\partial_s(\sinh s\,e^{-2t\cosh s})\) give
\[
 K''+t^{-1}K'-4K=0.
\]
The integral gives exponential decay at infinity and logarithmic growth
at zero, with K'=O(1/t) there. These bounds justify the integrations below.
Also, by positive Fubini,
\[
 \int_0^\infty K(t)\,dt
 =\frac12\int_0^\infty(\cosh s)^{-1}ds=\pi/4.
\]
Define
\[
 M(a)=\frac8{\pi^2}\int_0^\infty
                  \frac{K(t)}{\sqrt{a^2+t^2}}\,dt.     \tag{7.1}
\]
Let
\(\mathcal L=\partial_a^3+3a^{-1}\partial_a^2+
(4+a^{-2})\partial_a+4a^{-1}\), and \(g=(a^2+t^2)^{-1/2}\).
Straight differentiation gives, with R=a^2+t^2,
\[
 \mathcal Lg=\frac{18a}{R^{5/2}}-\frac{15a^3}{R^{7/2}}
 -\frac4{aR^{3/2}}+\frac{4t^2}{aR^{3/2}}.
\]
Use \(4K=K''+K'/t\) in its final integral term, and integrate by parts
twice with \(v=t^2/(aR^{3/2})\). The resulting kernel is
\[
 v''-(v/t)'=
 \frac1{aR^{3/2}}-\frac{12t^2}{aR^{5/2}}
 +\frac{15t^4}{aR^{7/2}},
\]
which cancels the first three terms of the preceding display after their
common denominator is taken. Boundary terms vanish at zero because
v=O(t^2), v'=O(t), K=O(1+|log t|), K'=O(1/t), and at infinity by decay.
Thus \(\mathcal LM=0\).

Products of two solutions of \(w''+a^{-1}w'+w=0\) solve this same
third-order equation, by differentiating the product three times.
The three solutions \(J_0^2,J_0Y_0,Y_0^2\) are linearly independent:
on an interval where Y_0!=0 a linear relation would make a quadratic
polynomial vanish at all values of J_0/Y_0; its derivative is nonzero
by the Wronskian, so the polynomial is zero. They therefore span the
three-dimensional solution space.

Dominated convergence and the preceding integral evaluate
\(M(a)=2/(\pi a)+o(1/a)\) at infinity. The defining real-axis
Hankel asymptotic gives
\[
 J_0(a)=\sqrt{2/(\pi a)}(\cos(a-\pi/4)+O(1/a)),\quad
 Y_0(a)=\sqrt{2/(\pi a)}(\sin(a-\pi/4)+O(1/a)).
\]
A nonzero real linear combination of their three products cannot be o(1/a):
evaluate along sequences with phases 0, pi/2 and pi/4. Hence
\[
 |H_0(a)|^2=J_0(a)^2+Y_0(a)^2=M(a).                   \tag{7.2}
\]
This proves the needed version of Nicholson's identity.

Differentiating (7.1) under its integrable positive kernel gives M'<0 and
\[
 (aM)'=\frac8{\pi^2}\int_0^\infty
       \frac{t^2K(t)}{(a^2+t^2)^{3/2}}\,dt>0.
\]
Since \(u=M'/(2M)\), these two strict inequalities are precisely (6.9).

Primary cross-checks: NIST DLMF 10.9.30 (Nicholson's identity for real
a>0 and nu=0), and 10.32.9 (K_0's positive integral) have been read in
their actual domains. paper_id=NIST-DLMF; theorem/formula_ids=10.9.30,
10.32.9; arXiv_id=not applicable. The proof needed here is supplied above.
Links: https://dlmf.nist.gov/10.9#E30 and
https://dlmf.nist.gov/10.32#E9 .

## 8. First-stage mathematical boundary

The two independent original-p attempts now have concrete outcomes:

* Actual disk and moving whole graphs: exact full trace equation, true
  real shape response, projection including its singular points, full-tail
  failure of the concentric seed, and an unclosed analytic inverse problem.
* Common-core symmetric two-source interference: full field and far field,
  exact scalar phase repair, then a strict quartic obstruction to its chosen
  local first wall. This attempt fails before global closedness can be claimed.

Neither calculation establishes original U or B, a certified non-diagonal
near-root N, or a complete general branch exclusion P. Their grade is D.
No complete original theorem candidate exists to submit for whole verification.

The single first open arrow retained for handoff is:
**For a separated original-p candidate, solve
\({\cal L}_\perp h=-\Im(T\bar b_0)\) with h real, retaining
\(T+W_h=0\) at zeros of b_0, with a correction bound that closes the
full tails and nonlinear remainder while preserving positive geometry.**
For the moving-graph family this is (2.7) together with (9.2);
its solvability with these costs has not been proved.

## 9. Actual shape differentiability and the local nonlinear cost

This supplies the physical differentiability justification behind (2.4)–(2.5);
it does not promote their compact real projection to an invertible map.

Fix a<b<R and an integer m>=2. Let the inner and outer real graphs h,g range
in a sufficiently small ball of \(C^{m+2}(\mathbb S^1;\mathbb R)\).
Their traces are considered in the real Banach space
\(H^m(\mathbb S^1;\mathbb C)\). This avoids any claim that real controls
can be chosen independently in a complex space. The analytic subspace in
section 2.1 embeds continuously into each fixed such C^m space.

### 9.1 Invertibility on a fixed truncation, including all resonances

On r=R define the exact outgoing map by the full Fourier multiplier
\[
 \Lambda_R f=\sum_{n\in\mathbb Z}
   \lambda_n f_ne^{in\theta},\qquad
 \lambda_n=H_n'(R)/H_n(R).
\]
It is bounded \(H^{1/2}\to H^{-1/2}\), since
\(\lambda_n=-|n|/R+O(1/|n|)\) at large |n|. Its imaginary part is
\[
 \Im\lambda_n=\frac{2}{\pi R|H_n(R)|^2}>0.
\]
No division by J_n or an interior eigenvalue is involved.

On the fixed annulus \(\Omega=\{a<r<R\}\), take
\(\mathcal H=\{v\in H^1(\Omega):v|_{r=a}=0\}\) and the form
\[
 \mathfrak a_0(v,w)=
 \int_\Omega(\nabla v\cdot\nabla\bar w-v\bar w)
 -\langle\Lambda_Rv,w\rangle_{r=R}.                    \tag{9.1}
\]
The large-order estimate for lambda_n and the trace inequality show that
its real part plus \(C\|v\|_{L^2}^2\) controls \(\|v\|_{H^1}^2\).
One can see the trace step explicitly by integrating |v(r,theta)|^2
over a short fixed radial collar and applying the fundamental theorem of
calculus and \(2ab\leq\epsilon a^2+\epsilon^{-1}b^2\).
Thus a sufficiently large mass shift makes the form coercive. Lax–Milgram
and the compact inclusion \(H^1(\Omega)\to L^2(\Omega)\) make (9.1)
Fredholm of index zero.

If v is in its kernel, taking its imaginary part gives
\(\sum_n\Im\lambda_n|v_n(R)|^2=0\), including every n.
Hence v(R)=0 and the boundary equation gives its normal trace zero.
Fourier separation in the circular annulus makes each radial coefficient
solve a second-order ODE with both endpoint data zero; all coefficients
vanish. Thus (9.1) is injective and has a bounded inverse
\(\mathcal H^*\to\mathcal H\). This proof keeps all annular and interior
resonant modes: none was projected out.

The elementary functional-analytic facts used in this paragraph have the
following precise content. A bounded sesquilinear form on a complex Hilbert
space whose real part is at least c times the squared norm, c>0, represents
an isomorphism to its dual: its Riesz operator and adjoint are both bounded
below, so its range is closed and dense. A bounded H^1 sequence on this
smooth bounded annulus has an L^2-convergent subsequence: extend by bounded
radial reflections to a fixed box, then use a Fourier cutoff, whose
high-frequency L^2 tail is bounded by the H^1 bound divided by the cutoff.
Finally, I-K for compact K on a Hilbert space is onto if it is injective:
approximate K in norm by finite-rank K_N, factor off
I-(K-K_N) using its Neumann series, and reduce the remaining finite-rank
factor to a finite-dimensional square system. These arguments establish
the coercivity/compactness/Fredholm steps used here without an imported
scattering theorem or a hidden resonance assumption.

### 9.2 Pullback, actual first derivative, and second derivative bound

Choose a smooth radial cutoff chi equal to one near a and zero before b.
The map
\[
 \Psi_h(r,\theta)=(r+\chi(r)h(\theta))(\cos\theta,\sin\theta)
\]
is a diffeomorphism for small \(\|h\|_{C^1}\), is the identity near b and R,
and maps the inner circle to the actual whole inner wall.
After pullback the volume coefficients in (9.1) are the usual real
Jacobian factors
\[
 A_h=|\det D\Psi_h|D\Psi_h^{-1}D\Psi_h^{-T},
 \qquad J_h=|\det D\Psi_h|.
\]
They depend twice continuously differentiably on h in operator norm
\(\mathcal H\to\mathcal H^*\), with
\(\|\mathfrak a_h-\mathfrak a_0\|\leq C\|h\|_{C^1}\);
the outer DtN is unchanged. The physical forcing on r=R is exactly
\[
 f=(\partial_r-\Lambda_R)p,
\]
also unchanged because the map is the identity there.
The Neumann series around the bounded inverse of \(\mathfrak a_0\)
therefore gives the unique actual pulled-back total field v_h and its
first two derivatives in H^1 for small h. Extending with
p plus the outgoing DtN solution beyond R gives the original exterior
problem, rather than an absorbing-boundary approximation.

For smooth h the Eulerian derivative
\(W=\dot v-(\chi h e_r)\cdot\nabla U_a\)
satisfies the homogeneous Helmholtz equation at fixed interior points,
the homogeneous outgoing condition at R, and
\(W|_{r=a}=-hq_a\), by differentiating the zero trace of v_h.
The Fourier solution is exactly (2.4). This proves actual shape
differentiability and identifies the physical derivative, not merely a
formal necessary coefficient relation.

On a fixed collar of r=b the pullback is the identity. The field and all
its first two h derivatives solve the constant-coefficient Helmholtz
equation there, so interior elliptic estimates bound their derivatives
of every fixed order by their H^1 bounds on a slightly larger collar.
For this particular use those estimates follow by the cutoff energy
identity for Delta w=-w (Caccioppoli), then difference quotients and
iteration on nested smaller collars; every Cartesian derivative solves
the same equation. Thus no regularity of an unobserved field inside a
material is being assumed.
The moving evaluation \(r=b+g(\theta)\), with g in C^{m+2}, is consequently
twice differentiable into H^m. Taylor's integral remainder yields, for
a sufficiently small fixed ball,
\[
 \left\|U_{D_h}(b+g,\cdot)-T-W_h(b,\cdot)-gb_0\right\|_{H^m}
 \leq C_{a,b,R,m}
       \big(\|h\|_{C^{m+2}}+\|g\|_{C^{m+2}}\big)^2.     \tag{9.2}
\]
This is a local finite remainder bound, not a numerically evaluated
contraction radius. The first trace remains exactly zero because U_Dh
is the actual exterior solution at every h.

### 9.3 What this does and does not pay

The real derivative and a local quadratic remainder are justified in
explicit physical spaces. Formula (2.6) is an equivalent pointwise
linear condition only where b_0 is nonzero; global bounded division
requires a proved positive lower bound, which has not been obtained.
The unprojected equation remains at every zero of b_0.

The small graph ball supplies embedded whole Jordan curves and a fixed
positive gap at the level of the candidate chart. A uniformly small C^2
ball about two fixed circles has a positive tubular-radius bound, by
its normal-coordinate Jacobian and separation of nonadjacent curve
segments. If the complete nonlinear equations were solved inside that
ball, these would give geometry safety; no such solution has been shown.

There is no bound for a real inverse of (2.7) on its required right-hand
side, no smallness comparison of that cost with (9.2), and no construction
of a positive analytic-width limiting pair. Those missing costs block N
and B. The compactness finding in section 2.4 explains why a finite-mode
inverse cannot be silently inserted at this point.
