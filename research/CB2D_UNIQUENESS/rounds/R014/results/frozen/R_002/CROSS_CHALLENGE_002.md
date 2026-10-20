# R014 R — actual cross-challenge 002

Verdict: CHECKPOINT. RH_MODE=RETHLAS_ONLY. Participating nonleading
challenger, after four frozen first drafts; not a fresh terminal auditor.
Original problem `cb2d/CB2D-R001-20261016`; TERMINAL_DUAL_TRACK.
Activation `CB2D-R014-20261020T150352Z-e3558c10`; hard end
2026-10-20T21:03:52Z. Requested Astra/ultra; actual backend UNKNOWN.

The immutable pre-repair report is FIRST_REPORT_002.md, SHA256
`d849d8c2472901b242bd1b3e3bac41cda7094bb5b378f02e31180e2e0f8e4f34`,
receipted at 2026-10-20T15:49:53.6674010Z. Everything added below is
subsequent participating reconstruction or author-side repair. It is not
two-fresh, service, formal, or terminal acceptance. All 001 bytes are preserved.
Exact input hashes and read boundaries are in READ_LEDGER_002.md.

## 1. P's amplitude cutoff: reconstruction, including arbitrary components

### 1.1 Exact lemma and dependencies

Let V be bounded and open, and
`U∈C(cl V)∩H¹₀(V;C)∩C∞(V)`, with `(Δ+k²)U=0` and U zero on
the entire boundary. Let C be any connected component of `{U≠0}∩V`.
If every phase period on C vanishes, U has constant phase on C.
No regularity of ∂C, isolation of the zeros, nonzero normal derivative,
simple annular eigenvalue, or bound on an unwrapped phase is required.
For the actual original field restricted to such a V, constant phase is
impossible. Therefore each nonzero component has a loop with nonzero
integer phase degree.

This statement is conditional on the displayed complete-domain hypotheses.
The elementary calculation below proves it. Its application to an arbitrary
nonnested comparison cell additionally needs the complete cell theorem:
P cites R001_GEOMETRY and R001_ACTIVE_CELLS, which are not in this R packet.
Their full proofs are not silently inferred from P's summary. The nested
smooth-annulus application needs no such missing cell classification.

### 1.2 Phase lift and compact support on ONE component

On C put R=|U|, `J=Im(bar U ∇U)` and
`ω=Im(dU/U)=J·dx/R²`. Local logarithms give `dω=0`; a closed loop
has period `2π times degree(U/R)`. If all periods vanish, path integration
from a basepoint defines a single smooth real φ with `dφ=ω` and, after
one additive constant, `U=R e^{iφ}`. An open connected subset of the plane
is path connected, so this construction covers all of C.

Choose smooth χ, zero on [0,1], one on [2,∞), with `|χ'|≤M`, and set
`ηε=χ(R/ε)`. The set `{R≥ε}` is compactly contained in V: continuity
on compact cl V and U=0 on all of ∂V exclude boundary accumulation.
The subset

    Kε = C ∩ {R≥ε}

is itself closed in that compact set. Indeed, if xn∈Kε tends to x, then
R(x)≥ε and a small ball about x is contained in `{R>0}∩V`. That ball
contains some xn and is connected, so it lies in the same component C.
Thus x∈C. This proves Kε compactly contained in C, not merely in V.

Consequently `ηε² arctan φ∈C∞_c(C)`. Possible infinitely many other
components or complicated zero boundaries have no effect on its support.
This is the point at which a cutoff only by distance to ∂V would have
been insufficient.

### 1.3 Exact shell estimate and limit

Because k² is real, `div J=Im(bar U ΔU)=0`. On C,
`J=R²∇φ` and
`|∇U|²=|∇R|²+R²|∇φ|²`. Testing by the preceding compact function gives

    ∫C ηε² R² |∇φ|²/(1+φ²)
      = −2∫C ηε arctan(φ) J·∇ηε.                    (P1)

The right side is supported on `ε<R<2ε`. Since
`|J|≤R|∇U|`, `|∇R|≤|∇U|`, `|arctan φ|≤π/2`, it is at most

    2π M ∫C∩{ε<R<2ε} |∇U|²                         (P2)

in absolute value. At every point of C the shell indicator tends to zero;
`|∇U|²` is integrable. Dominated convergence makes (P2) tend to zero.
The left integrand of (P1) converges pointwise and is bounded by
`|∇U|²`. Hence

    ∫C R² |∇φ|²/(1+φ²)=0.

R>0 and φ is finite at each point of C. Smoothness gives ∇φ=0 everywhere,
and connectedness makes φ constant. No regular-level choice or separate
contour limit is needed; no zero contour has been assumed to vanish.
The estimate is a volume-shell estimate for a globally defined phase.

For an actual U=p+s on its connected physical exterior, a constant phase
on C forces `Im(e^{-iα}U)=0` throughout that exterior by real Helmholtz
unique continuation. On `x=t d`, for all sufficiently large t,

    sin(kt−α)=O(t^{-1/2}),

contradicted by `kt−α=π/2+2πn`. This uses precisely the original
coefficient-one p and its outgoing remainder. It introduces no illumination.

**Finding:** P's cutoff proof is valid under its displayed domain
hypotheses. No repair of that proof was needed.

### 1.4 Actual cell consequences and historical comparison

If a complete comparison cell V is simply connected and U has no interior
complex zero, all periods vanish and the preceding lemma is a contradiction.
Thus such a cell has an interior complex zero. This does not establish
an isolated zero, its multiplicity, its index sign, or equality of the two
actual fields in hidden common fluid. For any cell satisfying the lemma's
hypotheses, each component after removing ALL its zeros has a nonzero
period. The proof does not classify those components.

For a strict nested pair, A is a smooth annulus and its actual restricted U
has all the displayed hypotheses. If U is zero-free in A, its only generator
has degree m≠0. This statement now allows zeros of q on either boundary.
If U has interior zeros, apply the componentwise statement; do not pretend
the annulus has remained zero-free.

The fully read R006 C002 and recovery section 8 prove:

    0<Ephase=∫A\Z |J|²/|U|²≤∫A |∇U|²;
    Ephase=limε ∫∂{|U|>ε} ψ Im(dU/U), with ALL contours;

and, only under zero-free A and nowhere-zero q on BOTH walls,

    Ephase=2πm(ψ+−ψ−)>0.                              (P3)

They did not eliminate general zero contours or assert a global phase.
P1–P2 establish a stronger zero-period exclusion without the wall-q
nonvanishing assumption and on arbitrary nonzero components. They do NOT
establish (P3) with its old collar hypotheses removed: that quantitative
stream-constant formula would need its own passage to the boundary.
Strict phase-energy positivity and the qualified zero-free annulus
conclusion are old; the componentwise cutoff extension is new relative to
these supplied historical statements only. Global novelty is unassessed.
The R001 boundary-order file itself points to older phase-lift work; a
source-map pointer is not full reading of that older proof.

The surviving period is compatible with Helmholtz: take two consecutive
zeros of a real radial solution
`f''+f'/r+(k²−m²/r²)f=0`, m≠0, and U=f(r)e^{imθ}.
Then `J=m f² eθ/r`,
`Ephase=2πm²∫ f²/r>0`, and winding is m. The radial solution has a next
zero because y=√r f solves `y''+V y=0`, with `V≥ω²>0` eventually;
the angle of `(y',ωy)` has derivative
`ω(y'²+V y²)/(y'²+ω²y²)≥ω`. This is the same old diagnostic, not an
original-plane obstacle field. Zero winding at infinity still does not
control loops separated from infinity by the actual zero set.

**First unsupported source implication:** the original source conditions
force all the retained component periods to vanish, or otherwise exclude
their realization. Neither old C002 nor new P proves it.

## 2. P's strict boundary tensor with the original constants

Write `Φk=(i/4)H₀^(1)(k|x−y|)`,
`c_k=e^{iπ/4}/√(8πk)`, so `s=c_k e^{ikr}F(θ)/√r+O(r^{-3/2})`.
Put `γ=1/(8π)`, `β=1/(4π)=2γ`. For an outgoing v with boundary trace
f and far field Fv, the original complete-source identity is

    ∫Γ f bar q = Fv(d) − iβ∫S¹ Fv bar F.               (P4)

The plane contribution in the exterior Green integral is −Fv(d); the
outgoing/conjugate-outgoing contribution is `iβ∫Fv bar F`, since
`2ik |c_k|²=i/(4π)`. The sign of the inner normal then yields P4.
Also `F(d)=−∫Γ bar p q`. Taking v=s in P4 gives
`Im F(d)=γ||F||²`. With `v=a·∇s`,

    f=(a·ν)q−ik(a·d)p,       Fv=ik(a·θ)F.

Thus

    a·Q+ik(a·d)bar F(d)
      =ik(a·d)F(d)+βk∫(a·θ)|F|²,
    Q:=∫Γ ν|q|²=−βk∫(d−θ)|F|².                      (P5)

This checks the actual source normalization rather than importing a
three-dimensional force constant.

Take τ=Jν, arclength s oriented by τ, and
`ν_s=κτ`, `τ_s=−κν`. Set `ρ=Im(bar q q_s)`. On a zero wall,

    Hess U(τ,τ)=κq,  Hess U(ν,ν)=−κq,
    Hess U(ν,τ)=q_s.

The first equation follows by twice differentiating U along Γ; the second
uses `(Δ+k²)U=0`; the mixed one follows by differentiating q, because
`∇U=qν` makes `∇U·ν_s=0`.

The annihilator `Va=(a·∇−ik a·d)U` equals the same differential operator
applied to s, hence is outgoing without an added plane. Its boundary and
far-field data are

    Va=(a·ν)q,
    ∂νVa=−κ(a·ν)q+(a·τ)q_s−ik(a·d)q,
    FVa=ik a·(θ−d) F.

The full outgoing flux, `k|c_k|²=γ`, therefore gives

    ∫Γ (a·ν)(a·τ)ρ − k(a·d)(a·Q)
       =γk²∫ [a·(θ−d)]² |F|².                        (P6)

Insert P5, with β=2γ. The integrand on the right becomes
`(a·θ−a·d)²+2(a·d)(a·θ−a·d)=(a·θ)²−(a·d)²`.
Consequently

    ∫Γ ρ sym(ν⊗τ)
       =γk²∫S¹ (θ⊗θ−d⊗d)|F(θ)|² dθ.                 (P7)

For a=Jd, its quadratic form is
`γk²∫(a·θ)²|F|²>0`. The material is nonempty, so F cannot be zero:
Rellich would give s=0 and the original wall would require p=0.
The smooth nonzero F is nonzero on an open arc, while `a·θ` has only
two zeros. For a=d the quadratic form is strictly negative. This
strictness is exact and uses the complete original far field.

**Compensation:** at a hypothetical nested same-data pair the stress

    S=Re(∇U⊗∇bar U)−½(|∇U|²−k²|U|²)I

has zero divergence. Its boundary value is `Sν=½|q|²ν`.
Applying the divergence theorem to the WHOLE annulus gives
`Q_outer=Q_inner`. Va is the same field on both walls, so its outgoing
flux on each is the same `γ||FVa||²`. Subtraction of P6/P7 therefore
cancels both sides exactly. There is no strict inequality of two equal
data tensors. For a nonnested pair P7 holds on each complete original
wall with that wall's actual field; equal F again gives equal tensors.
It does not identify the fields in hidden fluid.

**Finding:** the stated tensor and constants check. The tensor rules out
some abstract traces, such as a circular trace `q=c e^{imθ}` whose left
tensor is zero, as original wall densities. It supplies no source
exclusion of all geometries. A hand-chosen q satisfying P7 is still not
an actual source.

## 3. C's two-point ansatz: literal error and unaffected obstruction

### 3.1 Scope, original units, and the literal equation

C uses dimensionless y=kOᵀx, Oe₁=d, so p=e^{iy₁}. Write these coordinates
as (x,y) in this section. This is a change of units, not a new k or d.
Let H=H₀^(1), `r±=√(x²+(y∓a)²)` and

    Va(x,y)=e^{ix}−[H(r+)+H(r−)]/[2H(a)].             (C1)

Each singularity has coefficient `2i/H(a)` multiplying `(i/4)H`,
and the complete normalized far field is

    F(θ)=4i cos(a θ₂)/H(a).                           (C2)

In original units the points are `±(a/k)Jd`; the physical field has
exactly the same unit p and `Fphysical(θ)=Fnormalized(Oᵀθ)` with the
stated `c_k/√r` normalization. No whole original zero wall has been
constructed. Singular points must ultimately be strictly inside BOTH
materials, if such an endpoint is ever obtained.

Frozen C (6.12) literally has adjacent factors

    H'(r+)(a−y)/r+    H'(r−)(a+y)/r−

in a single numerator, with no plus between them. Read as multiplication,
it is false; read as an incomplete display, it is incomplete. After the
FIRST_REPORT freeze, the corrected equation is

    ∂aVa =
      −[H'(r+)(a−y)/r+ + H'(r−)(a+y)/r−]/[2H(a)]
      +[H(r+)+H(r−)]H'(a)/[2H(a)²].                  (C3)

No input bytes were edited. The two addends are the two real source
motions; the last term differentiates their prescribed strength.
At (0,0), C1 is zero for every a. C3 gives exactly zero. The product
reading instead gives
`−H'(a)²/[2H(a)]+H'(a)/H(a)`, which is not identically zero
(its large-a behavior already disproves that identity). This directly
detects the literal error using the same actual ansatz.

C's midpoint obstruction below uses derivatives of C1, the Bessel ODE,
and its modulus lemma; none depends on (6.12). Thus this is a localized
display/derivative error, not a failure of that obstruction. C3 remains a
source-representation derivative, not a physical material shape response
before a whole zero wall is obtained.

### 3.2 Complete local phase calculation

Put `z=H'(a)/H(a)=u+iv` and `A=1+z/a`. The Wronskian gives

    v=2/[πa|H(a)|²]>0.

At the midpoint,

    V=0, Vx=i, Vy=0, Vyy=A, Vxx=−A,
    Vxyy=0, Vyyyy=−H''''(a)/H(a).                    (C4)

For example `Vyy=−H''/H=1+H'/(aH)` and
`Vxx=−1−H'/(aH)`; the first source x derivatives vanish there.
The imaginary equation has a unique real analytic graph x=f(y) near
zero, because `∂x Im V=1`. Reflection y↦−y makes f even. Any C⁴
complex-zero arc through the midpoint must be this graph: its tangent
is vertical and its imaginary equation uniquely determines it.

Write `f(y)=αy²+βy⁴+O(y⁶)`. The full complex trace is

    (iα+A/2)y²
     +[iβ−Aα²/2−H''''/(24H)]y⁴+O(y⁶).              (C5)

This includes the x² term; the x y² term vanishes by C4. Quadratic
vanishing requires

    u=−a,       α=−v/(2a).                           (C6)

Differentiating `H''+H'/a+H=0` twice gives, without truncation,

    H''''/H = 1−3/a²+(2/a−6/a³)z.                    (C7)

Under C6 its real part is `−1+3/a²`, while A is purely imaginary.
The real quartic coefficient in C5 is therefore

    (1−3/a²)/24.                                    (C8)

The exact modulus bound proved next implies C6 only when `a²<1/2`.
Then C8 is strictly less than `−5/24`. It cannot vanish. If C6 fails,
the quadratic coefficient already prevents a zero arc.

Thus for every a>0 this particular symmetric two-point field has no C⁴
complex-zero arc THROUGH ITS MIDPOINT. In particular it has no whole
wall passing through that point. The proof does not exclude walls
elsewhere, arbitrary source weights/positions, or general original
materials. The controlled analytic O(y⁶) remainder cannot cancel a
nonzero exact lower Taylor coefficient. This is not finite modal matching.

### 3.3 Self-contained check of C's Hankel modulus argument

Define

    K(t)=∫₀∞ exp(−2t cosh s) ds,
    M(a)=(8/π²)∫₀∞ K(t)/√(a²+t²) dt.                (C9)

Both integrands are positive. Differentiating under the integral and
integrating `∂s(sinh s exp(−2t cosh s))` gives
`K''+K'/t−4K=0`. To check the endpoint estimates, use
`u=cosh s`: `K(t)=∫₁∞ e^{-2tu}/√(u²−1) du`.
The interval [1,2] is integrable, and for u≥2 the denominator is
comparable to u. Splitting at u=1/t gives
`K=O(1+|log t|)` near zero. Its differentiated integral similarly gives
`K'=O(1/t)`. At infinity both decay exponentially, with harmless
polynomial factors. Positive Fubini gives
`∫₀∞K dt=½∫₀∞sech s ds=π/4`.

Let `L=∂a³+3a⁻¹∂a²+(4+a⁻²)∂a+4a⁻¹`,
`R=a²+t²`, and `g=R^{-1/2}`. Direct differentiation gives

    Lg=18a R^{-5/2}−15a³ R^{-7/2}
            −4a⁻¹R^{-3/2}+4t²a⁻¹R^{-3/2}.          (C10)

For `v=t²/(aR^{3/2})`, the last integral is
`∫v(K''+K'/t)`. Twice integrating by parts gives
`∫K[v''−(v/t)']` with

    v''−(v/t)' =
      a⁻¹R^{-3/2}−12t²a⁻¹R^{-5/2}
                         +15t⁴a⁻¹R^{-7/2}.          (C11)

The omitted boundary term is exactly
`[vK'−v'K+(v/t)K]₀∞`; the preceding endpoint bounds make all three
terms vanish. After multiplying the sum of the first three terms in
C10 and C11 by `aR^{7/2}`, its numerator is

    18a²R−15a⁴−3R²−12t²R+15t⁴=0.                  (C12)

This verifies the cancellation including its signs. Hence LM=0.
Products of two solutions of `w''+w'/a+w=0` satisfy Lwproduct=0,
as follows by three differentiations. `J₀²,J₀Y₀,Y₀²` are independent:
on a Y₀-nonzero interval, a relation would give a quadratic polynomial
in J₀/Y₀; the ratio has nonzero derivative by the Wronskian. They span
the third-order solution space on a>0.

Dominated convergence gives `aM(a)→2/π`. With
`χ=a−π/4`, the real-axis Hankel normalization gives
`J₀=√(2/πa)(cosχ+O(1/a))` and
`Y₀=√(2/πa)(sinχ+O(1/a))`.
Any real linear combination of the three products which is o(1/a)
has zero coefficients, by taking χ modulo π to 0, π/2 and π/4.
Therefore `M=J₀²+Y₀²=|H₀^(1)|²`.

Finally,

    M'<0,
    (aM)'=(8/π²)∫₀∞ t²K(t)/(a²+t²)^{3/2} dt>0.

Since `u=M'/(2M)`, these imply exactly

    −1/(2a)<Re[H'(a)/H(a)]<0.                       (C13)

This proof has no fitted constants or numerical approximation.
The only Hankel inputs beyond its ODE are its original Wronskian and
real-axis normalization; the same inputs fix the physical radiation
constants. C's supplied proof checks. The detailed endpoint estimates
and explicit numerator C12 here are participating verification, not a
separate external acceptance.

For completeness, the actual quadratic control coefficient
`C₂(a)=1+u/a` has
`C₂'=(v²+1−a²)/a>0` at any zero. Indeed Riccati gives
`u'=−1−u/a−u²+v²`, and C6/C13 give a²<1/2.
Thus the real distance control really changes the quadratic phase;
it still cannot remove C8. Nothing here produces even a first entire
physical wall.

## 4. The SAME actual off-root system: MAIN, R and coordinator

### 4.1 Objects and the automatic identities

Let Γ=∂D₋ lie strictly inside Σ=∂D₊. Both are complete smooth Jordan
walls. U₋ and U₊ are their actual fields for the same original p.
On Σ use

    T=U₋, b=∂νU₋, q₊=∂νU₊,
    r=F₋−F₊, Λ=outgoing exterior DtN, B=full far-field map.

All normals point from their material into its exterior. The annulus
normal is −ν₋ on Γ and +ν on Σ. Inner products are linear first slot.
The outgoing difference w=U₋−U₊ on the complete exterior of Σ gives

    w=EΣT,       r=BT,       b−q₊=ΛT,
    q₊=(∂ν−Λ)p.                                      (J1)

No continuation of U₊ into the annulus is asserted. Λ is an exterior
operator, so an annular Dirichlet resonance does not invalidate J1.
`Λ*=Λ⁻`, the incoming DtN, follows by the exterior Green identity
with outgoing and incoming solutions; it is a mathematical adjoint,
not a changed physical illumination.

Let A h=W_h|Σ, where W_h is the actual outgoing response with
`W_h|Γ=−h q₋`, h real. For real normal speed g on Σ,

    DT[h,g]=A h+g b.                                  (J2)

The current of U₋ and Green's identity with W_h give, respectively,

    Im∫Σ bar T b=0,
    ∫Σ (W_h bar b−bar T ∂νW_h)=−∫Γ h|q₋|²,
    Im(Ah,b)=Im(ΛAh,T).                               (J3)

These are exactly MAIN (3.1)–(3.3) and R001 (6.10), with no assumption
T=0. At a root the last right side vanishes; away from a root it need not.
The actual target `−Im(T bar b)` has zero mean by the first identity,
but that does not characterize the full real range.

For every `ψ∈ker((Δ+k²),H¹₀(A))`, put
`αψ=∂ν₋ψ|Γ`, `βψ=∂νψ|Σ`. Complete annular Green gives

    (T,βψ)=0.                                        (J4)

If the Newton equation `Ah+gb=−T` is solved, a second Green identity gives

    ∫Γ hq₋ bar αψ−∫Σ gb bar βψ=0, for EVERY ψ.         (J5)

J4 is forced by the existing actual PDE and zero inner wall. J5 is a
condition on the proposed controls. Neither is a deletion of a kernel.
For MAIN's special real annihilators `βψ=λb`,
`Im(q₋ bar αψ)=0`, λ real, J4 and Green with W_h show that BOTH
the projected response and its actual rhs pair to zero with λ. That
particular compatibility is automatic, not a construction obstruction.

### 4.2 Full adjoint and the scalar condition are the same calculation

Let E map arbitrary complex inner Dirichlet data f to its outgoing
trace on Σ. Green gives

    (Ef,b)−(ΛEf,T)=(f,q₋),
    E*(b−Λ⁻T)=q₋.                                    (J6)

For `φ₀=i(b−Λ⁻T)`, `Re(Ah,φ₀)=0` for every real h.
The actual residual pairing is

    Re(T,φ₀)=Im(T,b−Λ⁻T)=−Q(T),
    Q(T):=Im(ΛT,T)=||BT||²/(8π).                     (J7)

The first flux in J3 is zero; the remaining equality uses
`(T,Λ⁻T)=(ΛT,T)`. Q is strictly positive if T≠0:
zero far field would make the outgoing exterior solution EΣT zero,
so its complete trace would be zero. Thus the exact fixed-outer
linear equation `Ah=−T` is impossible at every nonzero residual.
This is a statement about that Euler correction, not about nonlinear
motion or the existence of a distinct same-data pair.

With g allowed, pairing the full equation with φ₀ gives

    ℓ(g):=∫Σ g Im[b overline(Λ⁻T)] ds=−Q(T).           (J8)

Alternatively substitute `Ah=−T−gb` in J3. Its left side is zero,
and its right side is `−Q(T)−Im(Λ(gb),T)`. Since
`(Λ(gb),T)=(gb,Λ* T)`, this is exactly J8.
Therefore coordinator 004 (6) and R001 (6.7) are IDENTICAL, not two
independent obstructions. MAIN supplies the same Green identity and
the correct b versus q₊ identification.

If the smooth real coefficient `ℓ₀=Im[b overline(Λ⁻T)]` is nonzero,
the scalar alone is solved, for example, by
`g=−Q(T)ℓ₀/∫Σℓ₀²`. This does not solve J2, the phase equation,
the zero-normal divisibility, or the full outgoing response condition.
If ℓ₀=0 and T≠0, this exact Newton equation is inconsistent.
Neither case excludes a different nonlinear continuation scheme.
For a specified real norm X, J8 only implies
`||g||X≥Q(T)/||ℓ||X*` when the dual norm exists and is nonzero.

### 4.3 MAIN's complete-source equation and all second-order kernels

An annular solution v with traces `−hq₋` on Γ and `−T−gb` on Σ
exists precisely under J4–J5. All such solutions differ by the complete
Dirichlet kernel. Gluing one of them to the exterior outgoing solution
leaves the distributional interface source

    J_interface=Λ(−T−gb)−∂νv.                         (J9)

The interface lies in the original fluid and cannot hold a hidden
mathematical source. Write v=−U₋+V. Then

    LV=0, V|Γ=−hq₋, V|Σ=−gb,
    J_interface=q₊−∂νV−Λ(gb).                        (J10)

Consequently the actual correction requires
`∂νV+Λ(gb)=q₊` as a complete normal-trace equation, not merely its
finite resonant moments. These are MAIN (5.4)–(5.7) with the same
actual q₊ in J1. Taking v=−U₋ does cancel T but leaves exactly q₊
as the fluid source. Conversely J9=0 gives a source-free outgoing
field with inner trace −hq₋, and exterior uniqueness identifies W_h.

At a hypothetical root T=0, for real first velocities h,g with
`W|Γ=−hq₋`, `W|Σ=−gb`, introduce real normal accelerations a,c.
Twice differentiating the full wall traces in fixed normal charts gives

    Z|Γ=−a q₋−2h∂ν₋W+κ₋h²q₋,
    Z|Σ=−c b−2g∂νW+κ₊g²b.                           (J11)

The curvature term uses `Uνν=−κq` on a zero wall; it has the displayed
positive sign after solving for Z. Testing EVERY annular kernel gives

    Bψ(a,c)
     =∫Γ κ₋h²q₋ bar αψ−∫Σ κ₊g²b bar βψ
       −2[∫Γ h∂ν₋W bar αψ−∫Σ g∂νW bar βψ].          (J12)

For ψ=U₋|A the bracket is
`∫∂A bar W ∂nW=∫A(|∇W|²−k²|W|²)`, real but indefinite.
Hence its imaginary part supplies no positive obstruction.
On each complete wall separately,

    Im∫Γ bar W∂ν₋W=Im∫Σ bar W∂νW=||FW||²/(8π).

Both corresponding h/g terms in the bracket are the negative of that
same number, so they cancel in its difference. For ψ=bar U the
bracket instead equals `∫A(∇W·∇W−k²W²)`, generally complex.
The other kernel constraints and full exterior matching remain.
MAIN's complete-source and second-order formulas pass these checks;
no second-order existence statement follows.

### 4.4 Trace Newton versus far-field Newton, including the correction term

The actual outer material derivative W₊ has trace `−gq₊`, so
`a₊:=FW₊=−B(gq₊)`. The actual inner derivative has `a₋=B(Ah)`.
If J2 is set equal to −T, then

    a₋−a₊ = −r−B[g(b−q₊)]
           = −r−B(gΛT).                              (J13)

The last term is mandatory off a root. It is only quadratically small
after an actual bound on g in spaces controlling the product and Λ.

For comparison, write
`G(f)=Im f(d)−γ||f||²` and
`L_f(a)=Im a(d)−2γ Re(a,f)`. Actual real shape derivatives satisfy
`L_f(a)=0`. Because G(f₋)=G(f₊)=0,
`L_f₋(r)=−γ||r||²`.
The *different* far-field Newton equation
`a₋−a₊=−r` implies

    Re(a₊,r)=||r||²/2, Re(a₋,r)=−||r||²/2.          (J14)

For the trace Newton equation J13, put `z=B(gΛT)`. Direct substitution
into these same optical identities instead gives

    Re(a₊,r)=||r||²/2−4π L_f₋(z).                    (J15)

Thus imposing J14 on a trace correction silently imposes the extra
condition `L_f₋(B(gΛT))=0`. It is not in the original Newton equation.
Forward evaluation in L_f is meaningful on these actual smooth far
fields; no continuous point evaluation on arbitrary L² is presumed.

Joint motion has an exact physical calibration: conditional on any
root, simultaneous translation by tv with field
`U_t(x)=e^{ikt d·v}U(x−tv)` preserves the same p and both walls.
Its common far field is `e^{ikt(d−θ)·v}F(θ)`; it need not stay fixed.
This agrees with MAIN §7. It supplies no seed, but disproves the
inference that fixed-fiber finiteness or inner-derivative injectivity
would eliminate all joint tangent directions.

## 5. A corrected input for the full NONCONSTANT real-graph attack

These equations are subsequent R AUTHOR/PARTICIPATING work. They correct
possible transfers of a circular-base derivative to a current nonconstant
graph; they do not claim the frozen drafts made that transfer.

### 5.1 Radial coordinates carry a tangential term off a root

For a current radial graph `x(θ)=r(θ)e_r`, define

    Lr=√(r²+r'²), ν=(r e_r−r'e_θ)/Lr,
    τ=(r'e_r+r e_θ)/Lr,
    c_r=r/Lr, t_r=r'/Lr.

Then `e_r=c_rν+t_rτ`. A change δr at fixed θ has real normal
speed `g=c_rδr` and tangential speed `t=t_rδr`.
On the actual inner zero wall its tangential contribution vanishes,
so the outgoing response still has trace `−h q₋`, with
`h=c_inner δr_inner`. On the trial outer wall, however,

    ∂rU₋=c_outer b+t_outer T_s,
    D_radial T=A h+g b+t T_s.                         (G1)

This is an exact chain rule at the CURRENT graph, involving all modes.
Only at a circular base, or at T=0, does the extra term vanish
automatically. Normal-chart pullback removes tangential transport;
fixed-angle radial pullback does not. Switching conventions mid-iteration
without this term changes the actual rhs.

The physical far-field derivative has no tangential reparametrization
term. Thus for radial trace Newton,

    a₋−a₊=−r−B(gΛT+t T_s).                           (G2)

Equation J15 remains valid with `z=B(gΛT+tT_s)`.
This is the full nonconstant-graph version of coordinator 004.
No claim that either omitted term is higher order is valid until
the controls and the differentiated trace have the requisite estimates.

Equivalently, in C's complete outgoing coefficient representation,

    U=p+Σn c_n H_n(kr)/H_n(ka) e^{inθ},

the TWO current graph equations have differential

    δR_j=Σn δc_n H_n(kr_j)/H_n(ka)e^{inθ}
                        +δr_j ∂rU(r_j,θ).            (G3)

All integers n are retained. If the whole first-wall equation is already
zero and c is its actual outgoing solution, G3's first equation recovers
the physical response in G1. If the first wall is not yet zero, c is a
mathematical source variable; it cannot yet be labelled an actual q.
This distinction does not prohibit the full source construction, whose
endpoint would recover the original physical solutions.

### 5.2 Phase-graph reduction, overlapping phases, and a legitimate repair

Suppose a whole trial curve already solves
`Re(e^{-iα}T)=0` for one fixed α, with
`a=Re(e^{-iα}b)` bounded away from zero. Write
`Bphase=Im(e^{-iα}T)`. Along its implicit normal graph the real
equation determines
`g=−Re(e^{-iα}Ah)/a`. The exact derivative of the remaining phase is

    D Bphase[h]
      =Im(e^{-iα}Ah)
          −Im(e^{-iα}b) Re(e^{-iα}Ah)/a
      =Im[(Ah)bar b]/a.                              (G4)

Since `Im(T bar b)=Bphase·a`, its actual Newton rhs is precisely the
same phase equation as J2. The division requires a nonzero uniform a
on the FULL curve. A local IFT at one point supplies no full closed graph.

Two local phase choices cannot be patched for free off a complex root.
At the same current point the real corrections for phases α,β are

    gα=−Re(e^{-iα}T)/Re(e^{-iα}b),
    gβ=−Re(e^{-iβ}T)/Re(e^{-iβ}b).

When the two denominators are nonzero, subtraction gives exactly

    gα−gβ =
      sin(β−α) Im(T bar b) /
      [Re(e^{-iα}b)Re(e^{-iβ}b)].                     (G5)

Thus different partial-phase graphs already disagree to first order by
the remaining actual phase residual. On an overlap, coincident exact
graphs for two nonparallel phases would already have U=0 there.
Agreement cannot be obtained merely by asserting both local IFTs.
G5 applies to the actual T,b. R001's disk calculation has nonzero
`Im(T bar b)` on some arcs of sufficiently small separated circular
trials, so this is not only a freely chosen complex-data example.

A legitimate way to avoid a phase-lift/overlap issue, WHEN b is nowhere
zero, is to fix the smooth S¹-valued weight

    m(θ)=bar b(θ)/|b(θ)|.

It needs no globally single-valued real arg b. Keep m fixed while
applying the implicit theorem to `Re[m(θ)U_D(x(θ))]`; its normal
derivative at the base is |b|>0. The other scalar residual is
`Im[m(θ)U_D(x(θ))]`. Vanishing of both is exactly U=0.
This is a coordinate/test multiplier, NOT a new Helmholtz field or
physical illumination. A sufficiently small residual, collar control
and the uniform lower bound are still required to obtain a global
nearby real graph. If m is updated during differentiation, retain
the term `(Dm)T`; it is absent only for a frozen weight or at a root.
At a new point use the derivative of that same fixed-weight equation,
not an unannounced reset of the coordinate chart.

P's checked lemma adds a precise restriction here. At a zero-free
nested exact root, if q₊ is nowhere zero, the phase degree of q₊
equals the nonzero annular degree m (use `U=−t q₊+O(t²)` in the
inner collar of Σ). Therefore no FIXED α can have
`Re(e^{-iα}q₊)` nonzero everywhere: such a loop would lie in one
open half-plane and have degree zero. This rules out that particular
global fixed-phase parametrization of this branch. The variable weight
above is not ruled out, and annuli with interior zeros remain allowed.
No assertion is made that every hypothetical pair lies in this branch.

### 5.3 Zero normals and smooth real divisibility

At b=0 the complete normal-chart equation remains `T+Ah=0`.
On b≠0 it gives

    Im[(T+Ah)bar b]=0,
    g=−Re[(T+Ah)bar b]/|b|².

The quotient must extend as ONE real function in the claimed smooth or
analytic control space. Pointwise zero compatibility alone is insufficient:
locally b=s², V=s has real phase and V(0)=0, but V/b=1/s.
This is an algebraic test of the proposed implication, not an asserted
physical trace. More precisely, if an actual b has a finite-order form
`b=s^m β(s)`, β(0)≠0, smooth divisibility requires V vanish through
order m−1; Hadamard division then gives a smooth quotient, and its
reality follows from the phase equation off the zero. In a general
C∞ trial chart no finite-order assertion is silently imposed.

For a radial chart use the coefficient
`∂rU=c b+t_r T_s` in the analogous division. At a root it is c b;
off a root b=0 alone does not characterize failure of radial division.
Changing chart may change which coefficient vanishes but cannot
delete either real component of the original zero equation.

## 6. Full tails, the actual rhs, nonlinear cost, and separation

### 6.1 What the circular full system really says

Restore arbitrary fixed k. For the original disk of radius a, rotated so
the angular origin is d,

    (q_a)n=−2i i^n/[πa H_n(ka)],
    Tn=i^n[J_n(kb)−J_n(ka)H_n(kb)/H_n(ka)],
    ρn=H_n(kb)/H_n(ka),     b>a.                      (T1)

Here the symbol b in radial arguments is the outer radius; write
`bfield=∂rU_a(b,θ)` in the next equation to avoid confusing it with
that radius. The exact coupled real-control equations at these circles
are, for EVERY integer n,

    −ρn Σj h_j(q_a)_{n−j}
          +Σj g_j(bfield)_{n−j}=−Tn,
    h_{−j}=bar h_j,       g_{−j}=bar g_j.             (T2)

Both convolutions matter. A complex coefficient inverse followed by
discarding its imaginary part is not a solution of T2. C's and R's
constant-radius exclusions do not solve or reject T2 for arbitrary
real h,g. All angular channels of the original p are present in T1.

The Wronskian `J_nH_n'−J_n'H_n=2i/(πz)` proves the q formula and
nonvanishing of H_n on positive real arguments. For n→+∞, the complete
convergent integer Bessel series give

    J_n(z)=(z/2)^n/n! [1+O(1/n)],
    H_n(z)=−i(n−1)!(2/z)^n/π [1+O(1/n)]

on a fixed positive compact z-interval. The first estimate follows by
bounding the remaining J series by
`exp(z²/[4(n+1)])−1`. In Y_n the leading finite singular sum has
relative next term O(1/n); its regular/logarithmic series divided by
that leading term tends to zero faster than every power. Negative
orders follow from `H_{−n}=(-1)^nH_n`, `J_{−n}=(-1)^nJ_n`.
Consequently `ρn=(a/b)^|n|[1+O(1/|n|)]`.

These estimates justify C's smoothing statement but not an impossibility
of correcting the actual rhs. They also yield a particularly direct
actual-rhs test. Define inverse radial continuation P by multiplier
`ρn^{-1}` on its domain. Then

    (PT)n=i^n[J_n(kb)H_n(ka)/H_n(kb)−J_n(ka)].        (T3)

For some fixed constants C,L₀ depending on a,b,k,
`|(PT)n|≤C L₀^|n|/(|n|−1)!` for all nonzero n (enlarging C for
the finite small orders). Thus PT is in EVERY finite analytic strip
space. The actual disk residual has a perfectly smooth complex outgoing
Dirichlet preimage despite the smoothing of E. No generic smooth
out-of-range example can be substituted for this actual rhs.
T3 is a mathematical outgoing continuation; it is not an identification
of an outer material's physical field inside its solid.

The full real condition can equivalently be written, WHEN P(g bfield)
is defined in the requisite space,

    h q_a = P(T+g bfield).                            (T4)

It therefore requires phase alignment with q_a and real smooth division
through every zero of q_a, as well as continuation of the whole product.
T4 is a concrete alternative form of the same all-mode equation, not
an inverse solving it. In the fixed-outer case g=0, J7 already excludes
a real solution at T≠0 even though T3 exists. For general real g neither
compactness nor that fixed-outer obstruction decides T4.

### 6.2 Analytic-width costs are visible, not automatically fatal

Use C's norm
`||f||Aσ^m=Σ(1+|n|)^m e^{σ|n|}|f_n|`.
Let `L=log(b/a)>0`. The exact multipliers above imply

    ||P f||A_{σ−L}^m ≤ C ||f||Aσ^m,   σ>L.           (T5)

No smaller uniform exponential loss can hold on the entire input space:
apply the proposed bound to one mode and use `|ρn|^{-1}~e^{L|n|}`.
This is an exact all-mode cost. It is not a claim that T or a selected
nonlinear residual lacks the extra regularity; T3 shows the opposite
for the disk rhs.

Evaluation at an inward constant graph `r=a−η` similarly multiplies
large outgoing orders by `(a/(a−η))^|n|`. It loses
`log[a/(a−η)]` of strip width on arbitrary coefficient sequences.
For a nonconstant analytic radial graph and a smaller strip σ′, put
`rmin=inf_{|Imθ|≤σ′}|r(θ)|`. Provided the complex graph stays in a
fixed compact sector away from zero and the Hankel branch cut,
the same large-order series bound the evaluated modes by
`C(a/rmin)^|n| e^{σ′|n|}`. A sufficient margin is

    σ′ + max(0,log(a/rmin)) < σ.                      (T6)

This makes explicit the margin in C §2.1 rather than replacing its
smaller-strip statement with a false same-strip bound. Radial or angular
derivatives consume polynomial weights or further width. For example,

    ||∂θ f||Aσ′^m
       ≤ [e(σ−σ′)]^{-1} ||f||Aσ^m,  σ′<σ,

by the maximum of `n exp(−(σ−σ′)n)`. Λ similarly has order one;
on a circle `kH_n'(kb)/H_n(kb)=−|n|/b+O(1/|n|)`.
Thus the product in J13, and the additional differentiated-trace term
in G2, require actual derivative/width bounds. Division by q or b
requires both real divisibility and, for analytic inverse bounds,
control of their complex-strip zeros.

A naive iteration that simply subtracts the SAME positive L from a
finite initial strip at every inverse step has no proved positive strip
left after infinitely many steps. This identifies a missing estimate
in that particular argument. It is not a blanket impossibility:
a common-core coefficient formulation, better residual regularity,
different scales, or another existence method could pay the cost.
None of the frozen drafts has yet done so for an actual nonconstant
joint near root. Finite modal inversion leaves T2/T4's tail and real
conditions unpaid.

### 6.3 C's physical differentiability and local quadratic remainder

C §9 fixes an outer circle R and uses the EXACT outgoing DtN, not an
absorbing approximation. In normalized k=1 units,

    λn=H_n'(R)/H_n(R),
    Im λn=2/[πR|H_n(R)|²]>0, for every n.

On `H={v∈H¹(a<r<R):v|r=a=0}` its form is
`∫(∇v·∇bar w−v bar w)−〈Λ_Rv,w〉`.
The large-order real part and the trace inequality give a coercive
form after a sufficiently large L² mass shift. Compact H¹→L² then
gives a Fredholm operator of index zero. For a homogeneous solution
the imaginary part makes every outer Fourier trace zero, because
every Im λn is positive. The boundary condition gives the normal
trace zero too, and the radial ODE makes every coefficient zero.
This checks invertibility without selecting a nonresonant annulus.

For small real h use C's map
`Ψ_h(r,θ)=(r+χ(r)h(θ))e_r`, equal to the identity near the trial
outer curve and R. Its transformed coefficients are
`|det DΨ|DΨ^{-1}DΨ^{-T}` and `|det DΨ|`, twice differentiable in
the relevant operator norm. If M is the fixed inverse norm and
`||A_h−A_0||≤Cpull||h||C¹`, choosing
`M Cpull||h||C¹<1/2` gives inverse norm at most 2M by Neumann
series. The forcing remains `(∂r−Λ_R)p`, with the SAME unit plane.
Differentiation yields the actual Euler boundary response −hq_a.

On a fixed collar of the second circle, constant-coefficient interior
estimates for the field and its first two parameter derivatives,
followed by moving evaluation, give C's local bound

    ||T(h,g)−T(0,0)−Ah−g bfield||H^m
       ≤C_{a,b,R,m}(||h||C^{m+2}+||g||C^{m+2})².      (T7)

Here h,g are radial changes from the circular base, so G1 has no
base tangential term. At a nonconstant current graph the derivative
must instead be its current G1 or a consistently chosen normal chart.
The fixed collar and graph neighborhood must be respected. C's argument
proves a finite LOCAL constant; it neither computes a contraction
radius nor controls a sequence of inverses or analytic-width losses.
No error was found in the claimed scope of this local remainder.

For a proposed actual correction of size η in its source norm and
linear error e in the target norm, T7 only gives
`||Tnew||≤||e||+Cη²`. To infer convergence one still needs a bound on
η for the actual rhs, repeated in compatible spaces with uniform
geometry and analytic margins. An injective smoothing derivative,
a local second derivative, and zero compatibility moments do not
supply that bound.

### 6.4 Positive geometry and endpoint regularity

For the radial-family calibration let Δ=b−a>0. If along the WHOLE
construction

    ||h||∞,||g||∞≤ε<min(a/2,Δ/4),

then the inner wall lies inside radius a+ε, the outer wall outside
radius b−ε. Their Euclidean separation is at least
`Δ−2ε>Δ/2`, not merely a difference of parameters. Each positive
smooth radial graph is an embedded smooth Jordan curve, since its
derivative has length at least its positive radius. A common core
of radius ρ<a−ε has source distance at least a−ε−ρ from either
wall. These are concrete sufficient endpoint safety margins in this
family; no constructed solution is claimed to satisfy them.

For an infinite iteration one must preserve such margins and prove a
smooth endpoint: finite H^m or finite C^m convergence alone is not C∞.
Convergence with a uniform positive analytic strip and sufficient
coefficient control would supply all fixed derivative orders. For
general normal charts, reach and separation bounds must replace
these circle-based inequalities. A radius gap tending to zero cannot
be relabelled a non-diagonal counterpair. None of this restricts the
original problem to radial or analytic materials; it only audits this
particular construction representation.

## 7. Precise disposition, keep/drop tests, and reproducibility

| Proposed step | Actual check | Disposition |
|---|---|---|
| P's cutoff on an arbitrary component | Kε is compact in that component; P1–P2 converge | Keep the stated lemma |
| Call all of the phase result new | R006 already had strict energy and qualified annular exclusion | Drop global novelty/coverage claim; retain the exact extension |
| P applied to every nonnested cell | Geometry/active-cell dependencies absent from R packet | Conditional here; no independent full-chain acceptance |
| Strict boundary tensor excludes a same-data pair | P4–P7 have correct constants; both walls compensate | Keep tensor, drop that unsupported inference |
| C frozen (6.12) as written | Midpoint derivative of an identically zero value fails under product reading | Literal error; use separately recorded C3 |
| C midpoint obstruction | C4–C13 reconstruct including full analytic remainder | Keep only that symmetric midpoint-arc exclusion |
| Two-point ansatz supplies a physical first wall | No whole wall was obtained | Drop this endpoint claim |
| Coordinator 004 adds an independent scalar obstacle | J8 equals R001 (6.7) by the actual adjoint | Deduplicate |
| Trace Newton equals far-field Newton off-root | J13/J15 retain B(gΛT) | Drop the equivalence without its conversion term |
| Use a circular derivative at a nonconstant radial graph | G1–G3 contain tangential trace transport | Use the current graph derivative |
| Patch different phase graphs automatically | G5 measures their mismatch by the actual residual | Drop automatic patching; fixed variable weight is a conditional repair |
| Global fixed phase covers a zero-free circulating annulus | Nonzero boundary degree forbids one fixed half-plane | Use a different coordinate, not a branch-wide impossibility |
| Divide through normal zeros after a pointwise check | G §5.3 requires real smooth divisibility | Keep complete equations and the divisor conditions |
| Compactness excludes the particular actual rhs | T3 has an all-strip complex preimage | Drop that inference |
| Full real equation is solved by complex modal inversion | T2/T4 retain conjugate-symmetry and phase/divisibility | Unpaid |
| A local quadratic bound certifies a near root | T5–T7 and positive geometry still need a real correction bound | Unpaid |

The exact global status is U unproved; B not constructed; N not established.
P's phase-period restriction is a checked scoped mathematical lemma in this
participating report, with the cell-dependency boundary stated above. It
is not independently promoted to an accepted project P or a complete
general branch. D consists of these calculations, the literal correction,
and the usable current-graph interface. N2, X2, X0 and M remain unproved.
R013 finite-fiber scope is unchanged and was not re-proved. Old accepted
limited branches and old failed compensation routes are not reopened or
promoted. No 3D C093/C095 inverse, topology or favorable review is imported
as planar acceptance; their absent full inverse is not carrying here.

**Exactly one first open arrow:** the same original full source and actual
residual must yield either a general source exclusion of the surviving
second-member mechanisms, or a real full-function joint correction/existence
argument with all tails, nonlinear bounds and a positive distinct smooth
endpoint. Neither is supplied by the checked compatibility identities.

The concrete next input to the current full joint attack is G1–G4 together
with J8–J13 and T2/T4, evaluated on its SAME current T,b,q₊. This is an
interface contribution, not a substitute main, a new terminal review, or
an instruction to return to radius matching. No token alternative N2/X2
route is declared.

Reproduction is algebraic: repeat the compact-support argument and P1–P2;
substitute the original source identity into P6; differentiate C1 and the
Bessel ODE; check the zero polynomial C12 and its endpoint terms; apply
annular Green with both normal signs in J3–J12; differentiate the actual
radial parametrization in G1; subtract the two real phase equations in
G5; and inspect every integer multiplier in T1–T5. No numerical solver,
finite-sampling certificate, opaque CAS identity, or mathematical executable
claim is used. The local Python/SymPy availability probe returned exit 1
with no Python output; it supplied no mathematical evidence.

All new mathematics here is AUTHOR/PARTICIPATING evidence. Whole-problem
verification was not submitted because there is no complete exact U/B
blueprint. No nested model, Git, Goal, service, config, permissions,
memory/search retry, or shared-store write was made. This finite delivery
does not end R014 and does not authorize R015.
