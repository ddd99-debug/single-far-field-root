# Supplemental independent endpoint audit

RH_MODE=AUDIT_RH. Requested/inherited gpt-6-astra / ultra.
Visibility: current restored input and fresh work only.
This supplement reconstructs the additional branches directly from the supplied
definitions and proofs. Earlier acceptance, author AUDIT prose, and root's informal
assessment were not used as premises.

Scoped terminal verdict: PROVED.
Critical errors: none. Gaps: none.
No root aggregate verdict or canonical state is written.

## Model Laurent continuation

For each m, direct exponential coefficient summation gives
B(w^(m+1)e^(bw))=(m+1)!/(zeta-b)^(m+2).
For W coefficients bounded by CK^m/(m!)³, the subsequent complete sum has
absolute compact majorant C(m+1)K^m/[(m!)² epsilon^(m+2)] whenever
|zeta-b|>=epsilon. It is therefore a genuine single-valued holomorphic
continuation throughout C minus {b}, agreeing with the exterior Borel series.

Since W is nonpolynomial, infinitely many displayed Laurent coefficients
are nonzero. No analytic part can remove that infinite principal part.
The reflected term is -BH(-zeta), analytic near b because b>0; at -b the
roles reverse. Thus the two singularities are isolated and essential.

The elementary M upper bound is exp(b|w|+O(|w|^(1/3))).
If the type were less than b, Cauchy on radii n/T for some T<b would give
an exterior Borel series analytic near b, contradicting the continuation
just derived. The coefficient/type equality follows in the reverse direction
from Taylor exponential majorants. Evenness removes odd coefficients exactly,
so the limsup b occurs along unbounded even indices.

## Exact residual constants and R2

The precise constants satisfy
ell_b b²=a²/[b(1-c)] and alpha³ ell_a beta²=a/(1-c).
The prefactor alpha³ comes from alpha² in D_alpha and alpha w inside L_a.
Together with alpha beta=b, this gives
L_b-D_alpha L_a=Ev[w e^(bw)W(-w)].
The second reflected term has the minus sign caused by w changing to -w.
Consequently C=L+E and the displayed R formula give Psi0=M+R exactly.

From I5 at n+2,
n![w^n]U_r''=2C_r(n+2)gamma_r^n+O(gamma_r^n).
For P_r the coefficient is2C_r n gamma_r^n. Their difference obeys R2.
Likewise Dhat_b has n!-weighted coefficient
-2n b^(n-1)=-(2/b)n b^n, precisely the leading D_b coefficient.
D_a retains its bound at beta. Enlarging constants handles all finite n.

Products with F3 have upper exponential type gamma_r.
The complete Newton bound for Q applies first with every fixed type slack T,
then T decreases to gamma_r, proving contraction by alpha.
Hence all terms of R have type at most b. No relative smallness, smaller type,
or local Borel continuation for actual R is inferred from these facts.

## Complete radial-defect sum and logarithm

The differentiated Legendre equation gives the triangular operator
L=(1+w²)D²+4wD+2, with eigenvalues l(l+1) on S_l'.
Polynomial interpolation or the triangular resolvent gives the complete
divided-difference formula.

The nodes satisfy exactly
|lambda_(n+2h+1)-lambda_(n+2k+1)|
=2|h-k|(2n+2h+2k+3)>=(4n+10)|h-k|.
Combining the barycentric formula with
|Q_(n+2h+1)|<=M alpha^(n+2+2h) proves the full bound
M alpha^(n+2)(1+alpha²)^j/[(4n+10)^j j!].
This also supplies locally normal convergence and spectral/Taylor agreement
through polynomial limits; it does not identify Q with dilation.

For exp(beta w), the entire j>=2 sum normalized by alpha^(n+2)beta^n
is bounded by M(e^t-1-t)=O(n^-2), where
t=beta²(1+alpha²)/(4n+10). Every radial index is retained.

The j=0 correction is s/n, s=(b²-a²)/4; the j=1 correction is
beta²(c-1)/(4n). Their sum is
d/n=-(b²-a²)²/(4a² n), strictly negative.
Thus n![w^n]Z=alpha² b^n[d/n+O(n^-2)] and the exact type is b.

In the exterior Borel series, the remainder is uniformly bounded as
zeta decreases to b because sum n^-2 converges. The retained finite head
is analytic there. The leading sum is
-alpha² d/zeta log(1-b/zeta).
Replacing1/zeta by1/b makes only an o(1) change, since
(zeta-b)log(zeta-b) tends to zero.
The coefficient is therefore +(b²-a²)²/(4b³) times the negative logarithm.
This is the asserted negative unbounded divergence, confined to the specified
test Z rather than a singularity assertion about actual R.

## Complex-order quarter-disks and growing N

Off radius1/4 disks around positive integers, every falling-factor denominator
has magnitude at least1/4. For k>=N>=128 the next-term ratio is at most
64/(k+1)<1/2. For k<=N, the first omitted term bound requires only
N<=x'/2 at the point with real part x'.

For a point of real part x>=1024 inside a removed disk, write t=x-1/2.
Every boundary point has real part x'>=t, so the fixed admissible
N<=t/2 implies N<=x'/2. This is enough to reapply the raw off-disk
estimate even when x'<1024. The Gamma bound is already valid for x'>=1;
the monotonicity substitution for B needs only x'>=1023.
There is consequently no missing hypothesis at the lower edge.

The boundary remains inside the cone. S_N poles are only1 through N-1,
far outside that high-order disk. The full B functions are holomorphic across
integer order after the Y/H connection cancellation. Maximum modulus therefore
applies to B-S_N on each entire disk; it is not applied to singular S alone.

The two elementary cotangent cases check. For small imaginary part, the
real distance from an integer exceeds1/5, so sin²(pi Re nu)>4/25 and
|cot|² is bounded by5.25<9; for larger imaginary part the coth bound is<4.
The constants proving the1/16 estimate and the shifted quotient bound were
checked independently with exact integers/fractions, including the large
B(1023)<2^-6500 rational comparison. Their actual output is retained.

Finally N=floor(t/2) is allowed; logarithmic factorial bounds in the first
remainder give -x log x+O(x), while B(t) decays faster on that scale.
All nonnegative shifts preserve the cone and increase real part.
No integer-crossing pole term is deleted.

## Artifacts and scope

supplemental_statement_checks.json contains the four structured findings,
also appended to native statement_checks under forced_chain_audit_supplemental.
supplemental_exact_checks.py was run only using the installed permitted Python;
its actual stdout/stderr are retained. These finite checks establish only
the exact rational constants, not the infinite arguments above.

Reference verification of the surrounding primary definitions belongs to the
root's complete reference audit; no additional external theorem was imported.
The first unproved extension remains actual complete residual noncancellation.
Neither that extension nor the original physical endpoint is established here.

