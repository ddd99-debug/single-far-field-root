# Independent full review of third and fixed finite order realization

Reviewer: final_scope_audit, GPT-6 Astra/ultra, A-only continuation 008.
Verdict: no load-bearing mathematical gap found in the complete third-
order construction or its fixed finite-N companion, with the precise
entire-incidence and local-parameter scope stated by the authors.
This is an independent mathematical review, not native verification
or a conclusion about the original fixed-plane obstacle Goal.

The frozen curved_incident_test proof, statement and source binding were
read first in full. Its underlying first-order, full-kernel, radial
range, Bessel-symbol and physical two-jet carrying proofs had already
been fully read in the earlier reviews; no native verdict is used in
their place. The complete new third-order proof and complete seven-
section finite-order companion were then read, with independent
derivations of the flux and induction. Snapshots and final source hashes
are recorded separately; no author or previously frozen file was edited.

## 1. The frozen quadratic seed is sufficient in the claimed whole class

The seed uses the actual factorial A1 angular bound of the canonical
first-order field, not smoothness alone. Its quadratic loads are
finite sums of Psi, bar(Psi), Psi^3 times entire finite-type amplitudes
of t, so their full spherical coefficients are A1. Current conservation
between the fixed spheres implies that the Psi coefficient of the
degree-one trace mismatch is real. The explicit real constant and
quadratic correction give all other degree-one compatibilities. The
m=0 component is absent at that order by the actual azimuthal support.

The regular/irregular radial interpolation has the correct determinant
Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a). The only resonance is l=1, where
the real graph correction makes the traces proportional by tau.
The tail lower bound and A1 data give geometric regular coefficients
and factorial-square irregular coefficients. The identity

    (alpha+i beta)j_l+(-i beta)h_l=alpha j_l+beta y_l

checks both splitting signs. The regular expansion through homogeneous
harmonic polynomials is holomorphic on all of C^3; a shell solution
alone would not establish this. The irregular bound ensures convergence
on every real compact annulus r_0<=r<=M, r_0>0, after any fixed number
of derivatives. Thus the seed has the inward collar needed later.
Its entire incident coefficient is not asserted to be a finite-measure
Herglotz field or bounded in real space, and those properties are not
used by the scattering argument.

## 2. Exact third-order coefficient and the interpolation convention

Differentiating the l=1 radial equation at a zero gives

    j1''(R)=-2kappa_R/R,
    j1'''(R)=(8/R^2-1)kappa_R.

For d=epsilon f+epsilon^2 g+epsilon^3 h, the complete cubic coefficient
of U0(R+d)+epsilon W(R+d)+epsilon^2 Z(R+d)+epsilon^3 T(R+d) is

    T+f Z'+g W'+(f^2/2)W''+fg U0''+(f^3/6)U0'''+h U0'.

These are seven terms when T and the new h term are included. In
particular fg U0'' has coefficient one, and f^3 U0''' has coefficient
1/6. The author's Q3=f Z'+g W'+(f^2/2)W'' and
eta=h-2fg/R+(8/R^2-1)f^3/6 therefore give the exact required equation.
W is W_p-U0 throughout this calculation. No interpolation shift is
lost and the frozen g is not reselected.

## 3. Moving flux is legitimate, and has exactly one missing real condition

The canonical outgoing coefficients X_l/h_l(a), Y_l/h_l(a) are A2
because their boundary coefficients are A1 and |h_l(a)| has a double-
factorial lower bound. The constructed Z has A2 irregular coefficients.
Multiplying such coefficients by h_l(r) and its fixed derivatives
produces A1 summands uniformly on every r_0<=r<=M, with r_0>0.
Hence U0+epsilon W+epsilon^2 Z is a genuine finite Helmholtz polynomial
on the whole moving shell, including the inner inward collar. There
is no general assertion that a smooth outgoing field extends inward.

On the quadratic graph its trace first appears as epsilon^3 B. Its
normal derivative is kappa_R Psi+O(epsilon), the normal is
theta+O(epsilon), and the area is R^2+O(epsilon). All normal, area
and derivative corrections consequently start in the flux at order
four. The leading imaginary product is

    Im(conjugate(B) kappa_R Psi)
      =-kappa_R Im(conjugate(Psi) B).

The real multiple of kappa_R Psi inside B contributes zero. The
outward-from-ball normals give outer flux minus inner flux in the
shell divergence theorem, so equality gives the author's (3.5) with
the correct signs and R^2 factors. The Wronskian relation
tau=a^2 kappa_a/(b^2 kappa_b) converts it to Im delta_+=0.

The three complex degree-one equations have six real components.
For real eta, the Psi projection of Psi eta is real, so its real
image has codimension at least one. The explicit projections

    P1(Psi bar(Psi)^2)=(4/5)bar(Psi),
    P1(Psi t bar(Psi))=(2/5)t,
    P1(Psi^3)=P1(t Psi^2)=0

show that the image has real rank five, exactly that hyperplane.
The two nontrivial ratios are integral(1-t^2)^2/integral(1-t^2)=4/5
and integral t^2(1-t^2)/integral t^2=2/5. Thus the delta_- and delta_0
corrections in eta_a have the correct factors 5/4 and 5/2. The m=0
load is permitted and fully corrected at third order. The correction
is a global real sphere polynomial and divides by no polar zero of Psi.

## 4. Whole A1 estimates and the entire/outgoing interpolation remain valid

Finite azimuthal support with entire finite-exponential-type amplitudes
is an algebra, also closed under real conjugation: opposite signs of
azimuth merely insert an integer power of 1-t^2. Projection of the
Taylor tail beyond degree l-|m|-1 gives an A1 harmonic bound. Conversely,
the associated-Legendre polynomial coefficient bound and fixed-m
normalization give entire finite-type amplitudes from A1 coefficients.
All constants can depend on the finite azimuthal band.

At any fixed positive radius every fixed radial derivative of a field
with geometric regular coefficients and A2 irregular coefficients has
A1 harmonic coefficients. Thus f Z', g W', and f^2 W'' satisfy the
claimed all-degree bound. Their possible azimuthal orders lie in
{-2,-1,0,1,2,3,4}; in particular order zero need not vanish. The finite
real correction changes none of these convergence properties.

The same exact radial determinant solves all nonresonant degrees, with
every finite exception included. The l=1 coefficients use the compatible
y1 solution; the unused regular coefficient is set to zero as stated.
The coefficient estimates imply normal convergence of the regular
sum on every complex ball via

    j_l(r)Y_lm(theta)=H_lm(x)
      sum_(s>=0)(-1)^s(x.x)^s/[2^s s!(2l+2s+1)!!].

This is a holomorphic polynomial/series formula in the three complex
coordinates. The bar(Psi) used on the real sphere corresponds to the
polynomial x-iy in this continuation, not conjugation of a complex
coordinate. The outgoing sum is identified with the unique spherical
outgoing solution of its smooth trace. Its radiation property is not
deduced by interchanging an infinite series with a nonuniform far-radius
asymptotic. These arguments justify the true third-order fields.

## 5. Independent check of the new finite-Hankel tail argument

The finite-order companion independently proves the only fixed-radius
asymptotics needed for the determinant estimate. The reversed normalized
finite Hankel sum is exactly

    i r^(l+1)h_l(r)/D_l
      =e^(ir) sum_(s=0)^l (-ir)^s p_(l,s)/s!,
    p_(l,s)=product_(q=0)^(s-1) 2(l-q)/(2l-q).

Direct reversal of the factorial coefficient gives this product.
Each factor is positive and at most one; for every fixed s it tends
to one as l tends to infinity. Extend p_(l,s) by zero for s>l.
The summable majorant M^s/s! is uniform on 0<r<=M. Dominated
convergence therefore gives the complete normalized limit one,
uniformly on fixed radial compacts. Its real part is exactly
-r^(l+1)y_l(r)/D_l. This proves U_l tends to one with the whole finite
sum controlled. The regular series proves J_l tends to one directly.

For the positive Hankel polynomial, its coefficient backward ratio is
2q/[(2q-1)(l+q)(l-q+1)], at most 2/[(l+1)(l-q+1)]. Summing backward
and taking the square root gives the stated all-degree Hankel bound.
The l=0 determinant is sin(b-a)/(ab), which is nonzero (and negative
here). For l>=2 the positive polynomial strictly exceeds Q1; hence its
continuous phase increment is strictly between zero and pi and the
determinant is positive. These arguments exclude every finite resonance
other than l=1, without a sampled-degree inference.

The eventual bounds 1/2<=J_l,U_l<=2 give the small-product ratio
at most 16xi^(2l+1). Once that is below 1/2, the determinant lower
bound (b/a)^l/[8a(2l+1)] follows with the stated constant. This makes
the geometric/A2 interpolation estimates uniform in l, while allowing
constants to depend on the current fixed finite stage.

## 6. The finite induction closes without any missing shape freedom

I independently derived the following induction before reading the
companion. Given finitely many valid lower fields and real lower graph
coefficients, take their finite Helmholtz polynomial P_<n and its true
lower graph. Its first nonzero trace coefficient L_n is the finite
Taylor coefficient of degree n. The author's explicit formula (5.2)
contains all compositions k1+...+ks=n-j, with the factorial 1/s!;
there is no s=0 contribution because j<n. The upper restriction
k_i<=n-1 correctly excludes the new graph coefficient.

Every product in that formula remains in the angular algebra and has
A1 coefficients and finite azimuthal support. The exact moving-shell
flux now starts at epsilon^n. The same normal/area argument gives
Im delta_+=0, with all corrections delayed to order n+1. The rank-five
polynomial corrects all l=1 data. Setting rho_(b,n)=0 is a permissible
new choice for n>=4; the fixed earlier choices are not changed. The
radial interpolation then constructs the new entire incident and common
outgoing total coefficient in the same field class.

Adding the new rho_(R,n) contributes at degree n only
kappa_R Psi rho_(R,n), and adding epsilon^n U_n contributes only
U_n(R). All its other Taylor terms have degree at least n+1. Thus
the new full coefficient vanishes and all lower coefficients are
preserved. The companion starts this step at n=4, retaining precisely
the direct third-order seed rather than substituting its different
raw rho_(b,n)=0 choice at order three.

This verifies the induction with no hidden requirement of infinitely
many angular modes being negligible, no bound uniform in n, and no
loss of the r>0 collar. The finite angular band may grow with n;
each fixed stage has a finite band and its own finite constants.

## 7. Actual physical far fields and the endpoint quantifiers

For fixed N, P_N is an actual finite sum of Helmholtz fields on r>0,
with the exact incident I_N and a finite sum of common outgoing
coefficients. Its trace on each actual polynomial graph is
O(epsilon^(N+1)) in every fixed Cm norm by finite Taylor's theorem
on the genuine collars. This is stronger input than an unproved
formal infinite expansion.

The fixed-domain exact-DtN form is invertible at the sphere by the
coercive mass shift, compactness and zero-kernel outgoing argument.
Its nearby pullbacks remain uniformly invertible. A fixed bounded
extension of the nonzero inner trace supported away from the outer
sphere gives a uniform H1 bound for the error solution. Consequently
its outer H1/2 trace is bounded by the pulled-back residual norm.
Both its incident parts cancel exactly, so this error is genuinely
outgoing on the actual exterior. The fixed-sphere Green formula is
bounded into every observation-direction Cm norm. Subtraction proves
the actual O(epsilon^(N+1)) far-field difference, with a common
outgoing polynomial through order N. The same H1 bound and local
regularity identify the finite Eulerian coefficients if desired.

The additional incident term -epsilon^(N+1)sum_(j=2)^N v_j has that
same order in the fixed-sphere forcing. Linearity and the uniform
inverse keep the far-field change at that order. At epsilon=1 its
algebraic value cancels the finite sum and yields p exactly. No graph
admissibility or equality of data at epsilon=1 follows.

The statement only quantifies over each fixed finite N. It asserts no
uniform epsilon interval or uniform analytic norm as N grows. The
endpoint-preserving polynomials vary with N and are not one fixed
analytic path. No limiting passage to exact same data or to the
coefficient-one plane endpoint is justified. The original Goal remains
open, and the curved incident coefficients change precisely the
hypothesis responsible for the earlier linear-path obstruction.

## 8. Independent finite computation and minor wording feedback

A new standard-library Fraction script checks the full cubic Taylor
coefficient, both nontrivial rank-five projection ratios, the reversed
Hankel coefficients and their product bounds, and the positive-Hankel
backward ratios/bounds through l=40. One actual run exited zero with
3366 exact checks. These are finite transcription checks; the all-degree
identities, dominated convergence, flux and induction are established
by the analytic arguments above, not by the computation.

One pre-freeze wording comment was sent to the author: a title claiming
that every finite-order jet can be realized could be read as allowing
arbitrary prescribed incident jets, whereas the theorem selects the
higher v_j. The mathematical statement itself has the correct existential
quantifiers. The author accepted this wording revision before freezing.
This is not a substantive mathematical repair or native rejection. The
final third-order source was compared to the initial snapshot: only the
final discussion of the now completed companion changed, with no formula
changes. The complete final finite-order companion and statement were
read again; the companion's added smooth-inverse/Eulerian-coefficient
paragraph is justified by the same fixed-compact residual estimate in
Section 7 of this review. FINAL_BINDING.json records 11 byte-exact final
snapshots and 18 checked source rows across the two author packets
(13 third-order rows and five entire-space rows, with shared sources
deliberately counted once per author binding). Every recorded source
hash matched.
