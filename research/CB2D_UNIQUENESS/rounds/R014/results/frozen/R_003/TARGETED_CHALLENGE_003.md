# R014 R — transverse two-monopole challenge and optical-row cross-check

Verdict: CHECKPOINT. Participating nonleading work in the SAME R context,
not two-fresh or terminal acceptance. RH_MODE=RETHLAS_ONLY;
TERMINAL_DUAL_TRACK. Original problem/main/Goal unchanged. Activation
`CB2D-R014-20261020T150352Z-e3558c10`; hard end
2026-10-20T21:03:52Z. Requested Astra/ultra; backend weights UNKNOWN.

FIRST_REPORT_003 was saved before this reconstruction or any repair,
receipted at 2026-10-20T16:17:53.0081216Z, SHA256
`3cbf5f1e5908a57df53a44552f3fc4d5a4d8e1483521f6c3440408ea38e23f69`.
The three complete new mathematical inputs are bound in the read ledger:
coordinator 007 `39a89f96231817027e6625d200d40aad9b145fcf9bb68bb75e35877ff6520ce7`;
coordinator 008 `699c36a3932cb8adfc53dd9bdc978ae52c8b4300bf6cc2a24bc4beca5320641a`;
MAIN002 `4e2857f19f3b05409f20d2d48731669541d1d49d526fc471151d0bb1fd30ebdb`.
No original 001/002 bytes are changed.

## 1. Exact family theorem under challenge

Let a>0 and c₊,c₋ be arbitrary nonzero complex numbers. In coordinates
obtained from the ORIGINAL fixed plane by physical rotation and scaling,
write H=H₀^(1) and

    U(x,y)=e^{ix}
       +c₊H(√(x²+(y−a)²))
       +c₋H(√(x²+(y+a)²)).                            (1)

There is no bounded connected open set Ω containing BOTH (0,a) and
(0,−a) strictly, with regular C² boundary and U=0 on its complete
boundary. In particular no original smooth Jordan material enclosing
both sources realizes this field.

The required regular C² boundary means locally embedded C² arcs with
nonzero tangent, as in the usual definition of a C² domain. Convexity,
symmetry, simple connectedness, a midpoint-zero normalization, equal
strengths, nonzero wall normal derivative everywhere, and any special
spectral hypothesis are NOT imposed. The proof below actually works
without prescribing the number of boundary components. This strengthens
the class of domains excluded, not the source representation or incidence
scope.

The source segment is **perpendicular** to the incident direction. That
is the precise configuration called “transverse” in coordinator 008;
it does not mean every nonparallel orientation.

### Physical interpretation and constants

The fundamental solution is `Φk=(i/4)H₀^(1)(k|x−z|)`. A raw term
`cH₀^(1)(k|x−z|)` has fundamental-solution coefficient `−4ic` and
full far field `−4ic e^{-ik θ·z}`, in the original normalization

    s(rθ)=e^{iπ/4}e^{ikr}F(θ)/√(8πkr)+O(r^{-3/2}).

Thus (1) is an exact finite sum of COMPLETE outgoing Hankel functions,
with full far field
`F(θ)=−4i[c₊e^{-iaθ₂}+c₋e^{iaθ₂}]`. It is not a finite modal
matching approximation. The c's are representation coefficients, not
freely imposed physical boundary densities.

Each nonzero coefficient produces a nonremovable logarithmic singularity
at its own distinct source point; the other source and plane are smooth
there. A point left in the material's fluid would therefore violate the
original source-free Helmholtz problem. Strict enclosure of both points
is the physical endpoint requirement, not an optional discovery device.
If an ORIGINAL admissible Jordan material did exist, uniqueness in its
own connected exterior would identify this field with its actual
original-p solution. No uniqueness in a hidden bounded fluid component
of a more general domain is invoked. The theorem
rules out that endpoint before any second material is sought.

To restore arbitrary original k,d and midpoint z₀, choose orthogonal O
with Oe₁=d and Oe₂ perpendicular to d, put
`ξ=kOᵀ(x−z₀)`, and let `a=k a_physical`.
For physical source coefficients C₊,C₋, the normalized coefficients are
`c±=e^{-ikd·z₀}C±`. Then

    Uphysical(x)=e^{ikd·z₀} U(ξ).

Its incident term is exactly `e^{ikd·x}` with coefficient one.
Nonzero coefficients, strict source inclusion, bounded connectedness and
regular C² boundary are preserved. The complete physical far field is
`e^{ik(d−θ)·z₀}F(Oᵀθ)`. This is not a new physical illumination,
frequency, or freely selected incidence.

## 2. Full special-function dependency

The proof needs only the exact real-axis signs

    u(r):=Re[H'(r)/H(r)]<0,
    v(r):=Im[H'(r)/H(r)]
          =2/[πr|H(r)|²]>0,                          (2)

and `H''+H'/r+H=0`. In particular H and H' are nonzero for r>0.

C001 §7 supplied the full positive-integral proof, which R completely
read and reconstructed in CROSS_CHALLENGE_002 §3.3. To make the carrying
boundary explicit, the argument is as follows. Set

    K(t)=∫₀∞e^{-2t cosh s}ds,
    M(r)=(8/π²)∫₀∞K(t)(r²+t²)^{-1/2}dt.             (3)

The positive integral has `∫K=π/4`, and
`K''+K'/t−4K=0`, by positive Fubini and integration of
`∂s(sinh s e^{-2t cosh s})`. Writing
`K(t)=∫₁∞ e^{-2tu}/√(u²−1)du` gives logarithmic growth at zero,
`K'=O(1/t)`, and exponential decay at infinity.

For `L=∂r³+3r⁻¹∂r²+(4+r⁻²)∂r+4r⁻¹`, differentiating the kernel
and integrating the t-equation twice makes LM=0. With R=r²+t²,
the exact cancelling numerator is

    18r²R−15r⁴−3R²−12t²R+15t⁴=0.

The boundary terms are
`[wK'−w'K+(w/t)K]₀∞`, `w=t²/[r(r²+t²)^{3/2}]`;
the stated endpoint bounds make each vanish. The three independent
products `J₀²,J₀Y₀,Y₀²` span the same third-order equation. Their
independence follows from the nonzero Wronskian derivative of J₀/Y₀
on any Y₀-nonzero interval. The integral gives `rM(r)→2/π`.
The original real-axis Hankel normalization, evaluated at the three
phases 0,π/2,π/4 of r−π/4, identifies the coefficients uniquely:

    M(r)=J₀(r)²+Y₀(r)²=|H(r)|².

Differentiation under the integrable positive kernel gives

    M'(r)=−(8r/π²)∫₀∞K(t)(r²+t²)^{-3/2}dt<0.

Thus u=M'/(2M)<0 and |H| is strictly decreasing. The real Wronskian
`J₀Y₀'−J₀'Y₀=2/(πr)` gives v in (2). H cannot vanish since J₀,Y₀
cannot both vanish. Since v>0, H' cannot vanish either.
No asymptotic truncation or numerical sign estimate is used in (2).

The prior R reconstruction is participating evidence, not an inherited
external acceptance. No new service or literature request is needed to
recompute this supplied self-contained dependency.

## 3. Connected-open topology forces the two different crossings

Let `S=c₊+c₋`. On the perpendicular bisector y=0,

    U(x,0)=e^{ix}+S H(√(x²+a²)).                     (4)

If S=0 there is no zero anywhere on this line. Otherwise a zero requires

    |S| |H(√(x²+a²))|=1.                            (5)

By strict decrease, (5) has at most one allowed radius r≥a. The possible
locations are therefore none, the single x=0, or a pair of candidates
±t with t>0. The complex phase may eliminate one or both candidates.
We do NOT infer two actual zeros from the modulus equation alone.

Because Ω is open and connected, it is path connected. For clarity,
points reachable from a fixed point by polygonal paths in Ω form a
nonempty relatively open and relatively closed subset of Ω: a small
ball contained in Ω extends such a path, and any such ball meeting the
reachable set is contained in it. Connectedness makes this set Ω.
There is therefore a path in Ω from (0,a) to (0,−a). Its y-coordinate
crosses zero, at a point still inside Ω.

Consequently `I={x:(x,0)∈Ω}` is a nonempty bounded open subset of R.
Take an interval component (l,r_line). Its endpoints are finite and
distinct. They are limits of Ω points. If an endpoint were in Ω, a
small ball in Ω would extend the interval across that endpoint.
Thus both endpoints lie on ∂Ω.

The COMPLETE zero boundary requires U(l,0)=U(r_line,0)=0. The empty
and one-candidate cases of (5) are impossible. We must have

    l=−t, r_line=t, t>0,
    U(t,0)=U(−t,0)=0.                                (6)

This step uses no convexity, reflection symmetry, or assumed inclusion
of the midpoint. In fact inclusion of the line interval (−t,t) follows
after the argument; it was not a premise.

Put `r=√(a²+t²)`, `χ=t/r>0`. Equation (4) at the two actual crossings
gives the SAME scattered term and therefore the SAME plane phase:

    S H(r)=−e^{it}=−e^{-it}=−p_*,
    p_*=e^{it}=e^{-it}, |p_*|=1.                     (7)

In particular t is a positive integer multiple of π. The contradiction
below does not need that extra discrete restriction. The shared phase,
however, is essential in normalizing both derivative tests consistently.

## 4. First tangent determinants force equal strengths

Write `z=H'(r)/H(r)=u+iv` at the fixed positive radius r. Direct
differentiation of (1) and use of (7) give

    U_x(t,0)/p_*=i−χz,
    U_x(−t,0)/p_*=i+χz,
    A:=U_y(±t,0)/p_*
      =−(a/r)(c₊−c₋)H'(r)/p_*.                      (8)

The last number is the SAME at both crossings: the plane has no
y-derivative, and the two source y-derivatives are −aH'/r and +aH'/r.
This uses the perpendicular orientation exactly where it matters.

On a regular real zero-boundary arc, its nonzero real tangent (X,Y)
satisfies `U_x X+U_y Y=0`. Regard this as two real equations.
Its real 2-by-2 coefficient matrix must be singular, equivalently

    Im[(i−χz)bar A]=0,
    Im[(i+χz)bar A]=0.                               (9)

Either sign convention for the real determinant yields the same zero
condition; here `Im(U_x bar U_y)` is the negative of the usual
column determinant.

Adding (9) gives `2Re A=0`. Set A=iβ, β real. Subtracting gives
`Im(z bar A)=0`. But

    z bar A=(u+iv)(−iβ)=βv−iβu,
    Im(z bar A)=−βu.

Since u<0, β=0 and A=0. Since a>0 and H'(r)≠0, (8) implies

    c₊=c₋.                                          (10)

Thus equal strengths are a forced necessary consequence of both whole-wall
crossings. No material symmetry was imposed. No division by an unknown
global wall normal derivative occurred.

## 5. Second tangent conditions are incompatible

Under (10), U_y=0 at both crossings. Moreover

    Re[U_x(t,0)/p_*]=−χu≠0,
    Re[U_x(−t,0)/p_*]=+χu≠0.                         (11)

The real function `Re(U/p_*)` therefore has nonzero x-derivative
at each crossing. The real implicit function theorem gives a unique
smooth local graph x=f±(y) through that point for this real level set.
The actual C² boundary arc is contained in it. Its nonzero tangent
has vertical direction, by U_y=0 and U_x≠0, so y is a valid local
parameter and the graph covers a y-interval. Thus on this interval
the FULL complex identity holds:

    U(f±(y),y)=0, f±(0)=±t, f±'(0)=0.                (12)

This supplies the graph justification rather than guessing a symmetric
or convex zero curve. Only C² differentiability is needed for the next
calculation.

Twice differentiating (12) at zero gives

    U_x(±t,0) f±''(0)+U_yy(±t,0)=0.

As f±''(0) is real, a necessary condition at EACH point is

    Im[U_yy(±t,0) overline(U_x(±t,0))]=0.             (13)

For either source at y=0,

    (∂y r±)²=a²/r²,   ∂yy r±=t²/r³.

The plane has zero yy derivative. Consequently the two source
contributions have the same second derivative even before (10), and

    U_yy=S[(a²/r²)H''(r)+(t²/r³)H'(r)].

Use the FULL ODE `H''=−H−H'/r`, and then (7):

    U_yy/p_*=A₀+B₀z,
    A₀=a²/r²>0,       B₀=(a²−t²)/r³.                (14)

At +t, the product in (13), after division by |p_*|²=1, has imaginary part

    Im[(A₀+B₀u+iB₀v)(−χu−i(1−χv))]
      =−A₀−B₀u+A₀χv.

The mixed `B₀uv` terms cancel. At −t it is

    Im[(A₀+B₀u+iB₀v)(χu−i(1+χv))]
      =−A₀−B₀u−A₀χv.

Thus both necessary conditions say

    −A₀−B₀u+A₀χv=0,
    −A₀−B₀u−A₀χv=0.                                (15)

Subtracting yields `2A₀χv=0`, impossible because a,t,r are positive
and v>0. This closes the family proof without any higher Taylor
coefficient or local-to-global conjecture.

**Finding:** coordinator 008 is sound under its stated perpendicular
two-monopole, strict source-enclosure and regular C²-boundary hypotheses.
No repair of its equations or proof is required. The expanded topology,
graph justification and sign calculations above are R's participating
reconstruction; they do not constitute two-fresh acceptance.

## 6. Exact exclusions, limits and relation to the existing family work

### 6.1 Coordinator 007 and the midpoint normalization

For sources `z₀±a n` with arbitrary orientation n, original
`p=e^{ikd·x}`, and midpoint condition U(z₀)=0, one has

    c₊+c₋=−p(z₀)/H₀^(1)(ka).

At `x=z₀+tJn` the scattered term has modulus
`|H₀^(1)(k√(a²+t²))|/|H₀^(1)(ka)|<1` for t≠0,
while |p|=1. At t=0 there is the prescribed zero. Thus the entire
separating line has only one zero, and the interval argument in §3
already contradicts connected enclosure of both nonzero sources.
Coordinator 007 checks in this precise scope and needs no tangent test.

The scopes are not globally interchangeable: 008 removes the midpoint
normalization for perpendicular sources, whereas 007's midpoint-normalized
extension permits arbitrary orientation. Within the original perpendicular
C001 family, 008 gives the stronger arbitrary-strength whole-wall
exclusion. It does not erase 007's different orientation coverage.

### 6.2 Why arbitrary orientation is not silently included

Use coordinates (x,y) along a general bisector and source segment.
The same original normalized plane becomes `e^{i(μx+νy)}`,
with μ²+ν²=1. At forced opposite zeros with a shared plane phase,

    U_x/p_*=iμ∓χz,
    U_y/p_*=iν−(a/r)(c₊−c₋)H'/p_*.

Thus vanishing of U_y, when forced by tangent conditions, no longer
forces equal strengths unless ν=0. Also

    U_yy/p_*=(A₀−ν²)+B₀z.

The two second-tangent imaginary parts, IF U_y=0 and the graph test
applies, have difference `2(A₀−ν²)χv`, not the necessarily positive
`2A₀χv`. If μ=0, even the sum of the first determinant equations
loses its `Re A=0` implication.

These are delimitations of the stated proof, not claims of existence
at an oblique orientation and not a new broader exclusion. No additional
Taylor coefficients or orientation theorem is pursued here.

### 6.3 Zero strengths and the old one-source test

If both coefficients vanish, |p|=1 and there is no zero boundary. If
exactly one vanishes, the surviving representation is the old one-source
case, rather than a two-source topology argument with a fictitious source.
For `p+cH₀^(1)(k|x−z|)`, c≠0, the modulus condition and strict
monotonicity put every boundary zero at one fixed radius about z.
A complete regular Jordan boundary contained in that circle must be
the circle: its local regular arcs are open in the circle and its
compact image is closed. The plane cannot be constant on an entire
positive-radius circle, so no such physical wall exists.
This is consistent with R001 §10; it is not a new general source theorem.

### 6.4 What is pruned and what is wholly open

The perpendicular two-core-monopole representation, with any nonzero
complex strengths, can be dropped as a way to obtain even a FIRST
complete original material enclosing both sources. Consequently it
cannot yield an original same-data pair with these same two enclosed
sources. The entire outgoing field, not merely a midpoint jet or
finite angular samples, is excluded in that family.

C001's local midpoint/quartic result remains a distinct valid author
calculation. P002's separately developed global argument is not
rewritten, erased or claimed as R's discovery; its public progress is
part of coordinator 007/008's provenance. P002's full new proof was
not supplied/read in this stage and supplies no hidden dependency.
No priority or independent-invention judgment is made.

Arbitrary orientations without the midpoint constraint, three or more
sources, multipoles, extended or infinite common-core representations,
general original scattering fields, and all original material pairs
remain outside this proof. A general original source density has not
been replaced by two monopoles. This is D / strictly scoped P-type
pruning, with no promotion of U, B, N, N2, X2, X0 or M.

## 7. MAIN002 optical-row reduction on the SAME actual residual

The entire PERSONAL_CONFLUENCE_002 was read. This is a separate check,
not a dependency of the two-monopole theorem.

### 7.1 Deduplication and exact quadratic constraint

Fix a complete outer material with boundary Σ. Its actual original
unit-plane density is q=q₊. For an actual inner material strictly inside
Σ, use the SAME

    T=U₋|Σ, b=∂νU₋, r=F₋−F₊,
    r=B T, b=q+ΛT, Im(T,b)=0.                        (16)

Here `(f,g)=∫Σ f bar g ds` is linear first slot and
`[f,g]=Re(f,g)`. Λ is the outgoing DtN, Λ* its incoming adjoint, and
the radiation normalization remains `γ=1/(8π)`. The outgoing difference
field gives

    G=(Λ−Λ*)/(2i),  Q(f)=(Gf,f)=γ||Bf||²,
    Ψ(T):=Im(T,q)−Q(T)=0.                            (17)

On initially smooth traces these follow directly from (16); they do not
assume a bounded L² DtN. The later quantitative argument assumes the
imaginary part G extends as a bounded self-adjoint positive operator
on the stated real Hilbert space underlying L². MAIN verifies that
assumption for its circular example.

The real gradient is

    φ_T=iq−2GT=i(b−Λ*T).                             (18)

Indeed `[e,iq]=Im(e,q)` and
`Q(T+e)=Q(T)+2[e,GT]+Q(e)`. Therefore the full finite-increment
identity is EXACT:

    Ψ(T+e)−Ψ(T)=[e,φ_T]−Q(e).                        (19)

For an actual finite inner-material change, still enclosed by the same
fixed Σ and with the same p, both Ψ values vanish. Hence
`[e,φ_T]=Q(e)`. Its Euler derivative satisfies `[Ah,φ_T]=0`.
The finite quadratic term explains why failure of exact tangent
cancellation does not prohibit nonlinear motion.

MAIN002 (3.1)–(3.10), including `B(gΛT)`, its optical functional,
the adjoint `E*(b−Λ*T)=q₋`, the scalar joint condition and full
annular/source matching, duplicate the already reconstructed equations
in R002 §4. In particular MAIN (3.4) is R002 J15 with the same
normalization, and MAIN (3.8) is R001 (6.7)/R002 J8. They are not
additional independent obstructions.

Equations (17)–(19) package that same source/flux constraint as its
finite quadratic surface. This is a useful exact nonlinear expression,
not a new physical compatibility condition. MAIN's subsequent
quantitative root and threshold estimates are additional calculations,
not merely duplicates of R002.

### 7.2 Conditional scalar restoration, with both root branches

Assume `0<||G||≤M<∞` on L², and put

    c=||q||>0, η=iq/c, t=[T,η]∈R, y=T−tη,
    [y,η]=0, ||η||=1.

The original q cannot vanish identically: otherwise the total field
would have zero complete Dirichlet and Neumann data and unique
continuation would contradict its original incident plane.
Also `α=Q(η)>0` by outgoing uniqueness, since η is a nonzero smooth
trace. This is not a uniform coercivity bound for G.

For an actual residual satisfying (17),

    ct=Q(T)≥0,
    ct≤M(||y||²+t²).                                 (20)

If `||T||≤c/(2M)`, then `0≤t≤c/(2M)` and

    ct/2≤M||y||²,
    0≤t≤(2M/c)||y||².                                (21)

Thus y=0 implies T=0 INSIDE THIS BALL. The statement has no pointwise
division by q and retains its possible zeros.

Let `β(y)=[Gy,η]`. Expanding (20)'s exact equality gives

    αt²−(c−2β)t+Q(y)=0.                              (22)

For `||y||≤c/(8M)`, the Cauchy/operator bounds yield

    |β|≤c/8, α≤M, Q(y)≤c²/(64M),
    (c−2β)²−4αQ(y)≥9c²/16−c²/16=c²/2.

The denominator is positive, and rationalizing the smaller root gives

    t_small(y)=2Q(y)/
       [c−2β+√((c−2β)²−4αQ(y))].                    (23)

At y=0 the other root is c/α. It is not a second physical solution:
it is another point of this scalar mathematical constraint surface.
It lies outside the small ball, since c/α≥c/M>c/(2M).
No global projection recovery follows by silently deleting that branch.
Equation (23) restores only one real scalar row; y=0 still comprises
the entire remaining infinite-dimensional real system.

### 7.3 Actual projected correction: the precise unpaid premise

Let P_T be real orthogonal projection onto φ_T-perpendicular. IF an
actual real inner velocity h solves

    Ah=−P_T T,                                       (24)

then, since `[T,φ_T]=Q(T)−2Q(T)=−Q(T)`,

    T+Ah=−Q(T)φ_T/||φ_T||².                          (25)

This is the sign and size in MAIN (4.8). Suppose additionally

    ||T_h−T−Ah||≤Cnl||h||X²,
    ||h||X≤K||T||,
    ||T||≤c/(4M).

Then `||φ_T||≥c−2M||T||≥c/2`, and (25) gives

    ||T_h||≤(2M/c+Cnl K²)||T||².                      (26)

MAIN's conditional estimate is correct. Its first unpaid premise is
the ACTUAL REAL full-function equation (24) with a suitable bound K,
not the scalar row (22). No closed range, real inverse, normal-zero
division, all-tail control or geometry-safe iteration is furnished
by (21)–(26). The local forward Taylor bound supplies no such inverse.

These statements fix Σ. For jointly moving walls q,G,ds also change,
and one must retain the full `B(gΛT)` conversion. In fixed-angle
nonconstant radial charts R002's additional tangential term
`DT=Ah+gb+t_tan T_s` likewise remains. MAIN's fixed-outer calculation
does not repeal that current-chart equation.

## 8. Exact a=1,b=4 threshold: complete constants and all-series bounds

Here k=1,d=e₁ in physically normalized coordinates. The outer material
is B_R, the inner test will be B_1 with R=4.

### 8.1 Full operator and source normalization

For an outgoing exterior Dirichlet trace
`f(θ)=Σ_{n∈Z}f_n e^{inθ}`, separation gives
`v=Σ f_n H_n(r)e^{inθ}/H_n(R)`. Thus

    (Λf)_n=H_n'(R)f_n/H_n(R),
    (Gf)_n=β_n f_n, β_n=2/[πR|H_n(R)|²]>0.          (27)

The Wronskian, not an asymptotic sign, gives β_n. The outgoing
large-radius coefficient relative to
`c_1=e^{iπ/4}/√(8π)` is `−4i(−i)^n`, so

    (Bf)_n=−4i(−i)^n f_n/H_n(R).                     (28)

For the ORIGINAL coefficient-one plane, its n-th incident coefficient
is i^nJ_n(R), hence

    q_n=i^n[J_n'(R)−J_n(R)H_n'(R)/H_n(R)]
       =−2i i^n/[πR H_n(R)].                        (29)

The arclength measure is ds=R dθ. Equations (27)–(29) give

    Q(f)=2πR Σ_n β_n|f_n|²
        =4Σ_n |f_n|²/|H_n(R)|²
        =||Bf||²_{L²(S¹)}/(8π),                     (30)
    M_R:=Σ_n β_n ≥ ||G||,
    c_R²:=||q||²=8/(πR) Σ_n |H_n(R)|^{-2}
                  =4M_R.                           (31)

All sums are over ALL integers. The complete large-order Bessel series
give
`|H_n(R)|~(n−1)!(2/R)^n/π` for positive n, with negative-order
symmetry `H_{−n}=(-1)^n H_n`. Therefore the inverse-square sums
converge, dominated for large |n| by a constant times
`(R/2)^{2|n|}/((|n|−1)!)²`. In particular M_R is a specified finite
upper bound, not an omitted-tail approximation. No positive lower
spectral bound for G is asserted.

With this particular choice M=M_R, (21)'s sufficient radius is

    ρ_R=c_R/(2M_R)=1/√M_R.                           (32)

From (3), for every R>0,

    |H₀(R)|²=(8/π²)∫₀∞ K(t)/√(R²+t²)dt
             <(8/π²R)∫₀∞K(t)dt=2/(πR).

The inequality is strict on t>0. Thus β₀>1 and M₄>1, giving
`ρ₄<1`. A sum upper bound for the operator norm may be conservative;
the conclusion below tests this exact sufficient bound, not an optimal
possible inverse or restoration radius.

### 8.2 Exact integer-order series, including Y₄

For positive z, the complete J series gives

    J₄(z)=(z/2)^4 Σ_{j≥0} (−z²/4)^j/[j!(j+4)!].

At z=4 and z=1 successive absolute terms have ratio
`z²/[4(j+1)(j+5)]<1`. The alternating-series bounds are strict:

    J₄(4)>2/3−8/15+8/45−32/945=262/945,
    0<J₄(4)<2/3,     0<J₄(1)<1/384.                (33)

The Y₄ formula used by MAIN is

    Y₄(z)=(2/π)log(z/2)J₄(z)
       −(1/π)Σ_{j=0}^3 (3−j)!/j! (z/2)^{2j−4}
       −(z/2)^4/π Σ_{j≥0}
          (−z²/4)^j[ψ(j+1)+ψ(j+5)]/[j!(j+4)!].      (34)

Its signs can be checked directly instead of inheriting a table entry.
Set x=z/2 and use the full Frobenius series
`Jν=x^ν Σ_j(−x²)^j/[j!Γ(j+ν+1)]` in
`Yν=(cosπν Jν−J_{−ν})/sinπν`. At ν=4 apply l'Hôpital.
The numerator derivative is
`(∂νJν)|ν=4+(∂μJμ)|μ=−4`, so the order-minus-four
derivative enters with a PLUS.
The derivative of the first series supplies
`J₄ log x−x^4Σ(−x²)^jψ(j+5)/[j!(j+4)!]`.
For the order −4 series, the first four reciprocal-gamma zeros have
derivatives `(-1)^{3−j}(3−j)!`; together with `(-1)^j` these give
the NEGATIVE finite sum in (34). Reindexing the remaining terms gives
the other `J₄ log x` and `−ψ(j+1)` series. The denominator derivative
is π. Thus all three signs and coefficients in (34) follow.
The remaining series and their order derivatives converge locally
uniformly absolutely, since factorial denominators dominate the
polynomial/logarithmic factors; the four gamma-zero terms were already
isolated. No infinite tail is discarded.

Using `ψ(j+1)=H_j−γ_E`, with `0<γ_E<1`, gives

    |ψ(j+1)+ψ(j+5)|≤2j+6,
    (j+4)!≥24·5^j.                                  (35)

These bounds are sufficient and deliberately coarse.

### 8.3 Full Hankel bounds at 4 and 1

At z=4 the finite sum in (34) is

    3/8+1/2+1/2+2/3=49/24.

The last series in absolute value is at most

    2/(3π) Σ_{j≥0}(2j+6)(4/5)^j/j!
       =76/(15π)e^{4/5}<76/15.                      (36)

Here π>3 and e^{4/5}<3 suffice. For example e<3 follows from its
complete positive series using `n!≥2^{n−1}`, with strict inequality
for n≥3. The logarithmic term is less than 4/9 since log2<1 and
J₄(4)<2/3. The finite term is less than 49/72. Hence

    |H₄(4)|≤|J₄(4)|+|Y₄(4)|
       <2/3+4/9+49/72+76/15
       =823/120<10.                                 (37)

At z=1 the finite sum is exactly

    96+8+1/2+1/24=2509/24.

After division by π<4 it exceeds 2509/96>26.
The logarithmic term and the absolute remaining series together are
less than

    2/(3·384)
       +(6+1/10)e^{1/20}/(384·3)
       <203/11520<1,                                (38)

where again e^{1/20}<3 is sufficient. Thus

    Y₄(1)<−25,        |H₄(1)|>25.                   (39)

This reconstructs MAIN (5.6) from full convergent series with explicit
tail bounds, not a floating-point certificate or a missing external
formula check. The elementary bounds 3<π<4 and log2<1 are ample.

### 8.4 The actual residual fails this sufficient threshold

The complete ORIGINAL disk residual is

    T_n=i^n[J_n(4)−J_n(1)H_n(4)/H_n(1)].             (40)

Using only n=4 for a lower bound on the FULL norm is legitimate.
From (33), (37), (39),

    |T₄|>262/945−(1/384)(10/25)
         >262/945−1/384>1/4.                        (41)

The last difference from 1/4 is `2981/120960>0`.
Parseval with ds=4dθ now gives

    ||T||²_{L²(∂B₄)}
       =8π Σ_{n∈Z}|T_n|²
       ≥8π|T₄|²>π/2>1>ρ₄².                         (42)

All constants agree with MAIN. The other angular modes are retained
as nonnegative contributions, not set to zero.

Therefore the actual `a=1,b=4` residual lies outside MAIN's specified
sufficient restoration ball `c/(2M₄)`, and hence also outside the
smaller ball `c/(4M₄)` used in its conditional quadratic estimate.
This is failure of that DIRECT SUFFICIENT TEST. It is not failure of
every possible scalar restoration, optimal bound, real joint inverse,
or nonlinear construction. No assertion about which quadratic branch
the actual residual occupies is derived from (42) alone.

For original k,d, restore radii 1/k and 4/k. Under the physical pullback,

    Tphys=Tnorm, qphys=k qnorm, dsphys=k^{-1}dsnorm,
    Gphys=k Gnorm,
    cphys=√k cnorm, Mphys=k Mnorm.

Both the residual norm and the restoration radius multiply by k^{-1/2}.
Thus the same strict threshold mismatch holds for the original fixed
frequency and unit amplitude; no convenient frequency was selected.

## 9. MAIN's actual near-diagonal sign calibration

This is not a near-root construction with positive separation. It
checks the order and sign of the nonlinear optical row on a real
original-material path.

Fix outer R and let the actual inner radius be a=R−ε. From the complete
disk residual `T_n(a,R)=i^n[J_n(R)−J_n(a)H_n(R)/H_n(a)]`,
the Wronskian gives

    ∂aT_n=2i i^n H_n(R)/[πaH_n(a)²],
    (∂aT_n)|a=R=−q_n,
    (∂aaT_n)|a=R=(R^{-1}+2λ_n)q_n.                 (43)

The factorial tails are uniform for a in a sufficiently small positive
compact neighborhood of R, including any fixed number of parameter
or angular derivatives. Hence for every fixed Sobolev order,

    Tε=εq_R+ε²(R^{-1}q_R+2Λ_Rq_R)/2+O(ε³).          (44)

Projecting on `η=iq_R/c_R` gives zero at first order and

    [Tε,η]=ε² Q(q_R)/c_R+O(ε³),
    Q(q_R)=16/(π²R²) Σ_{n∈Z}|H_n(R)|^{-4}>0.        (45)

The constant follows by substituting (27) and (29) into Parseval.
This agrees with MAIN (5.9)–(5.10). It differs from R001/C001's cubic
`Im(T bar b)` calculation: the present normal uses the ACTUAL outer
q_R, while `b=q_R+Λ_R T`. Treating those two normals as identical
would lose the second-order term.

Equation (44) tends to the geometric diagonal ε=0, so it cannot
provide N or B. No finite-order sign check has been converted into
an infinite non-diagonal iteration.

## 10. Findings, first unsupported extensions and evidence boundary

| Claim | Reconstruction | Exact limit |
|---|---|---|
| Coordinator 007 separator argument | Checks, including arbitrary orientation WITH midpoint zero | Both nonzero sources strictly enclosed; that normalization retained |
| Coordinator 008 transverse family exclusion | Checks with no repair; equations (6)–(15) close the proof | Perpendicular two-monopole family only; complete regular C² boundary |
| Equal strengths in 008 | Forced by both tangent determinants, not imposed | Uses absence of incident y-derivative and u<0 |
| Second tangent contradiction | Exact difference 2A₀χv>0 | No higher Taylor coefficients needed |
| P002 and C001 | Preserved with their own provenance | No inherited acceptance or priority claim |
| MAIN optical/adjoint equations | Deduplicated against R001/R002 | No new independent source constraint |
| MAIN scalar normal-row restoration | Conditional Hilbert-space proof checks | Actual real projected equation and correction norm remain unpaid |
| MAIN a=1,b=4 bound | Original constants and full series check | One sufficient smallness test fails; no blanket inverse impossibility |
| MAIN near-diagonal calibration | Full coefficients give the claimed positive second-order row | Separation tends to zero; not a certified non-diagonal seed |

For the limited theorem in §1 there is no remaining unsupported step
under the stated hypotheses and supplied reconstructed Hankel dependency.
The first unsupported extension would be replacing a general original
outgoing field by this two-monopole representation, or removing the
orientation restriction without another proof.

For MAIN's correction mechanism the first unpaid input remains its
full real projected equation (24), with a bound that controls the
particular actual rhs, all tails, nonlinear remainder and geometry.
Nothing in the scalar restoration supplies it.

**One global first open arrow:** the complete original source/residual
must yield either exclusion of every allowed second-member mechanism
or a complete real joint existence argument with all tails and a
positive distinct smooth endpoint.

U/B/N remain absent. The family exclusion is a mathematically closed,
strictly scoped pruning result checked by R as a participant; project
P status and independent acceptance are not assigned here. D includes
the reconstruction, exact scope delimitation, deduplication and threshold
check. General N2, X2, X0 and M remain unproved. R013 finite fibers,
the old limited accepted branches, and old failed compensated routes
retain their precise previous status. No hidden common-fluid fields
were identified and no resonance was deleted.

Reproduction: check the full positive integral and Wronskian in §2;
construct the line interval in §3; differentiate the exact field to
(8) and (14); expand the two products in (15); expand the quadratic
constraint to (19)–(26); then use the complete series (33)–(39) and
Parseval (42). These are displayed analytic calculations, with no
mathematical numerical executable or floating-point certificate.

No repair was necessary to coordinator 008 or MAIN002's stated
conditional assertions. The fuller derivations here are nevertheless
AUTHOR/PARTICIPATING evidence, not independently reviewed new mathematics.
No whole-problem verifier was called because no complete original U/B
blueprint exists. No nested model, Git, Goal, configuration, service,
memory/search retry or shared-store change occurred. Finishing this
stage does not close R014.
