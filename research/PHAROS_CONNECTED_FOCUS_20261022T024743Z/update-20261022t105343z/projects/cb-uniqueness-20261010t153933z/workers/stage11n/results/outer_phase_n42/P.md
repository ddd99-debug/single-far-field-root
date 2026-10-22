# Actual-source calculations and the failed decision step

execution_backend: PHAROS. stage11n42. **AUTHOR_UNVERIFIED.**
This is a bounded failed proof attempt, not a positive obstruction theorem.
Definitions and the exact conditional N41 response interface are in S.md.
All new calculations remain internal to this one author object. The
assigned question is left unresolved at the explicit step in §7.

## 1. Which inputs are accepted, reconstructed, and conditional

Accepted fact 3079f11ab880c409 supplies the exact A36 scalar identities
at their stated scope. The fixed exterior Green, radiation and source
conventions are those of accepted edce6d1507222d53, part 1, and the
fixed outgoing inverse of 710f3a7e2925744b. None supplies a lower bound
for the phase matrix studied here.

The r2b32 toroidal source is a57548fcb044f7fd, not a native predecessor
in this report. Its fixed Poisson construction is explicitly described
in §3 below. Its new same-root transfer limits are conditional inputs.
Likewise the complete N41 annular decomposition and estimate (1) in S
remain conditional on that author proof. This task authorizes no gate;
we do not cite an author object as accepted truth.

The whole N41 five-file packet and its full round report were read.
Its proof derives the cap estimate for every supported datum, not just
four witness profiles: the closed-cavity complementary comparison
controls the inlet by the full H^(1/2) norm, one conjugated receiver
energy passes every channel mode, and the cap datum contributes its
second t_h through 1/conj(q_h). We retain that exact full estimate.
We do not improve it, replace it by a finite-mode calculation, or
divide an absolute error by t_h.

The limiting normal derivative Q_m is derived from U_m=V+H_m c_m;
it is not replaced by the normal derivative of W or of V. The original
load is retained through b_m=4πF_m(-d) and the specified ρ_m. This
distinction is essential for every formula that follows.

## 2. Real outer motion and the correct residual norm

For a real σ,

 Im((Q_h σ)conj(Q_h))=Im(|Q_h|²σ)=0

pointwise, also when Q_h=0. Thus A_(Q_h) in S is defined on the
entire wall; no inverse of Q_h occurs. Its operator norm from complex
L², viewed as a real space, to real L² is at most ||Q_h||∞.

Let ζ_h=(i/4)M_h^-1 L_h r in C³ and let x_h in R⁶ contain its
real and imaginary parts. Taking the boundary trace in the full
response (1) gives Tr V_h[r]=Φ_h ζ_h+Tr R_h[r]. Put

 e_h=T_h+Tr V_h[r]+Q_h σ.

The signs are then

 a_h-Ψ_h x_h=A_(Q_h)(Tr R_h[r])-A_(Q_h)e_h.        (2.1)

Taking L² norms and then the distance to ran Ψ_h proves

 Δ_h≤||Q_h||∞||e_h||2+||Q_h||2||Tr R_h[r]||∞
     ≤||Q_h||∞||e_h||2+C_m||Q_h||2 t_h²N(r).       (2.2)

If the supplied residual is bounded in the boundary supremum norm by
ε, the right side is ||Q_h||2(ε+C_m t_h²N(r)). A full complex-collar
bound implies such a boundary supremum bound when that bound is
actually defined. Arbitrary smooth σ need not extend holomorphically;
no full-collar norm of Q_hσ is assumed merely from smoothness.

The enlargement to every ζ in C³ is conservative. The actual leading
balanced moment range at the limit is M_m^-1(c_m^perp), of complex
dimension two, and the positive-h actual moments are L_h r. All three
complex columns in (2.2) enlarge those ranges. A positive lower bound
for Δ_h would therefore obstruct the physical controls, but Δ_h=0
would not realize the actual moment vector or its full complement.

Here is the precise weighted-space issue. For any fixed smooth f,Q
on Σ, the best L² error attainable by real smooth σ has squared
infimum

 inf_σ ||f-Qσ||2²
 =∫_(Q≠0) |Im(f conj(Q))|²/|Q|² dS
                          +∫_(Q=0)|f|² dS.           (2.3)

For the lower bound, at a point with Q≠0 decompose f into its real
orthogonal components parallel to Q and iQ. Only the parallel
component can be changed by Qσ. At Q=0 the entire f remains.
For the reverse inequality take the actual smooth real functions

 σ_ε=Re(f conj(Q))/(|Q|²+ε),  ε>0.

At Q≠0 their error has its unchanged perpendicular component plus
ε/(|Q|²+ε) times the parallel component. The squared error is bounded
by |f|² and converges to the displayed integrand. At Q=0 it equals
|f|². Dominated convergence proves (2.3) with physical area measure.
It proves an infimum, not a smooth minimizer with bounded norms.

Applied to f=-T_h-Φ_hζ, (2.3) is the exact quotient after all real
outer speeds, for fixed finite ζ. The unnormalized diagnostic Δ_h
does not divide by Q_h and is a safe necessary lower test. It is not
the unweighted L² distance to the smooth outer-motion range. In
particular it can miss a target value at a Q zero and gives no
control of division near that zero.

For an exact smooth solution with a prescribed full response v, put
f=-T_h-Tr v. On {Q_h≠0} the only possible real speed is

 σ=Re(f conj(Q_h))/|Q_h|²,                              (2.4)

provided A_(Q_h)f=0. At every zero of Q_h, f must vanish; in addition
the quotient (2.4) must extend to a real smooth function with the
required norm. These conditions together are exactly f in
Q_h C∞(Σ;R). Vanishing at the zero alone is insufficient. For the
elementary local analytic test Q(x,y)=x²+y², f(x,y)=x, both the phase
test and f(0,0)=0 hold, but f/Q along y=0 is 1/x, so no continuous
speed exists. This is solely a countertest of an invalid division
argument, not a proposed physical toroidal field.

## 3. Reconstruct the actual limiting target, with its original load

Let τ=V|Σ, q_C=∂_N V|Σ, and for every fixed actual outer source point
write

 K_p=P_(y_p)|Σ,  J_p=∂_N P_(y_p)|Σ.

These are complete physical Poisson traces. The normal N is that
of Σ, and the source normal defining P is the material-to-fluid
normal of C. Real rows R_p are those of the frozen finite design.
Consequently

 Φ_(j,m)=Σ_p R_(p,j)K_p,
 Q_m=q_C+Σ_p (R_p·c_m)J_p,
 T_m=τ+Σ_p (R_p·c_m)K_p.                              (3.1)

No unspecified analytic target or independent radiation/illumination
matrix is substituted. The complete ordinary far fields determine
G_m=F_m*F_m and b_(j,m)=4πF_(j,m)(-d). The seed selects

 ρ_m=-Im(c0*b_m)/(k c0*G_m c0), c0=(1,i,0)^t,
 c_m=ρ_m c0,

and then a real symmetric A_m with
(A_m-ikG_m)c_m=b_m. The ρ_m value is not an additional free phase
control. A different real symmetric interpolation A_m that keeps
these same H_m,b_m,G_m,c_m would leave (3.1) and Δ_m unchanged.
This is only a statement about the limit, not about its positive-h
errors or a new tuning scheme.

For each h, A_(Q_h)(Φ_h c_h) belongs to ran Ψ_h exactly. Therefore

 a_h=-A_(Q_h)((V+B_h)|Σ)-A_(Q_h)(Φ_h c_h)

gives (6) in S. At the limit the exact seven real functions whose
linear dependence decides the question are the six components of

 Im((Σ_p R_(p,j)K_p)
             (conj(q_C)+Σ_s conj(R_s·c_m)conj(J_s))),
 Re((Σ_p R_(p,j)K_p)
             (conj(q_C)+Σ_s conj(R_s·c_m)conj(J_s))),   (3.2)

for j=1,2,3, and

 v_m=-Im(τ(conj(q_C)+Σ_s conj(R_s·c_m)conj(J_s))).      (3.3)

These formulas include every cross term, the original U_C, all
three columns, and the actual optical rescaling. The question is
whether (3.3) lies in the real span of (3.2) on the entire Σ.
Neither the reality of R_p nor the linked source sets any of those
pointwise functions to zero.

For comparison with N41, put E_m=P_Cg-H_m c_m. Since W|Σ=0,

 T_m=-E_m|Σ,  Q_m=q_B-∂_N E_m|Σ,
 q_B=∂_N W|Σ=∂_N U_B|Σ.

This proves exactly

 a_m=Im(E_m|Σ conj(q_B))
                     -Im(E_m|Σ conj(∂_N E_m|Σ)).     (3.4)

Replacing Q_m by q_B deletes the second term and changes the
assigned diagnostic. It is not legitimate just because E_m is small.

The finite-source trace argument in N41 establishes E_m≠0 under its
explicit fixed Poisson setup: if P_Cg equalled a finite sum of the
P_(y_p), its boundary limit on ∂C away from the finitely many source
points would give g=0. The complete thin layer and original plane
exclude g=0. This does NOT prove a_m is nonzero, let alone that
a_m is outside the six-function span (3.2).

## 4. The cancellation actually imposed by passivity

For the actual U_h, Green's identity on the full connected shell
B\closure(D_h) reads

 ∫_(shell)(|∇U_h|²-k²|U_h|²)
                  =∫_Σ conj(T_h)Q_h.

The inner boundary term is zero because U_h vanishes on all ∂D_h.
The left side is real. Since
Im(-T_h conj(Q_h))=Im(conj(T_h)Q_h), this proves

                    ∫_Σ a_h=0.                       (4.1)

The same result at the finite point-Poisson limit can be proved
without assigning a boundary energy to point delta traces. First
take three smooth real profiles f_j on ∂C and H_j=P_C f_j. For
U_z=V+H z, Green's identity in B\closure(C), the linked load
b_j=∫_(∂C) f_j ∂_(ν_C)V=4πH_j∞(-d), and full outgoing radiation
give

 Im ∫_Σ conj(U_z)∂_N U_z
                    =Im(z*b)+k z*G z.                 (4.2)

Here G=(H∞)*(H∞); the complete outgoing flux is k times the
ordinary-far-field L² norm squared. Approximate each point trace
δ_(y_p) by a real smooth bump of physical-area integral one. The
separated Poisson kernel and its fixed source derivative imply
convergence of all columns in the collar/full far-field norm. The
fixed positive collar gives convergence of their first observation
derivatives. Thus both sides of (4.2) pass to the finite sums (3.1).
No energy at the singular housing points is taken in this limit.

At z=c_m the same actual b_m,G_m obey

 Im(c_m*b_m)+k c_m*G_m c_m=0

by the exact formula for ρ_m. Hence ∫a_m=0. This is the real
cancellation paid by passivity. It is a single integral, not equality
of a_m to zero or to a finite linear combination on Σ.

One useful sign check comes directly from (3.4). Because E_m is
outgoing in G_B,

 Im∫_Σ conj(E_m)∂_N E_m=k||E_m∞||2².

Consequently

 ∫_Σ Im(E_m conj(q_B))=-k||E_m∞||2²,
 ∫_Σ Im(E_m conj(∂_N E_m))=-k||E_m∞||2².             (4.3)

The quadratic term exactly cancels the first integral. Both can
be nonzero even though ∫a_m=0. In particular a sign argument that
uses only the first integral would discard the term that makes the
actual source passive. This sign check is at the actual linked c_m.

The seed itself supplies an instructive limiting comparison. Let
f1=Re g, f2=Im g and f3=y1/sqrt(y1²+y2²) on ∂C. The axisymmetry
of B,C and the axial plane makes g independent of azimuth; f3 has
azimuthal modes ±1. The source proof establishes independence of
Re g and Im g by the nonresonant layer: if one rotated imaginary
part of g vanished, that part of W would vanish on both walls,
then throughout the exterior, contradicting sin(kt-χ)+O(1/t)
on the incident axis. Thus all three real profiles are independent.
Far-field uniqueness makes their complete radiation Gram positive.
Their fields H_j^0=P_Cf_j and linked original-plane load have

 U0=V+H^0(1,i,0)^t=W,  T0=0,  Q0=q_B,  Δ0=0.          (4.4)

The same passivity identity follows either from (4.2) or the zero
outer trace. This is an ACTUAL continuous Poisson construction of
the same housing, target and plane, not arbitrary traces. It is
only a stress test: finite point-Poisson columns replace these
profiles in the source seed, and (4.4) is not a finite-design
cancellation or a legal pair. It demonstrates that the source and
passivity facts common to both constructions cannot, by themselves,
supply a strictly positive finite-design phase minor.

## 5. Positive-h passage and the separate rank question

Write ω_m(h)=e_H,m(h)+e_c,m(h)+h³. At fixed m, the conditional
seed interfaces and the actual decomposition give

 ||U_h-U_m||_Y≤C_m ω_m(h),
 ||H_h-H_m||_(C³→Y)≤e_H,m(h).

Cauchy's formula on the same fixed complex collar, restricted to
slightly smaller polydiscs centered on Σ, bounds first real
derivatives by C_η times the collar supremum. Thus

 ||T_h-T_m||∞+||Q_h-Q_m||∞≤C_m ω_m(h),
 ||a_h-a_m||2+||Ψ_h-Ψ_m||_(R⁶→L²)≤C_m ω_m(h).        (5.1)

All constants are fixed-m constants; no rate for the cell error is
invented. Formula (5.1) retains the change in the multiplier Q_h.

If K_m=Ψ_m*Ψ_m is positive definite, with least eigenvalue λ_m>0,
then K_h remains positive definite for small h. Expansion of
P_h=Ψ_h K_h^-1 Ψ_h* and the inverse identity imply
||P_h-P_m||≤C_(m,λ_m)ω_m(h). Therefore

                  |Δ_h-Δ_m|≤C_(m,λ_m)ω_m(h).          (5.2)

More generally constant actual rank with a lower bound on the
nonzero singular values suffices. Neither such statement has been
established for these phase columns. G_m>0 is the Hermitian Gram of
three complex FAR FIELDS. K_m is the real Gram of six functions
after multiplying boundary traces by conj(Q_m) and taking a part.
Injectivity of H_m does not prove injectivity of that real map.

Operator convergence alone provides only limsup Δ_h≤Δ_m, by using
any fixed minimizing coefficient vector for Ψ_m at nearby h. It
does not provide a positive liminf. For the purely algebraic test
Ψ_h(x1,x2)=x1 e1+h x2 e2 in R² and target e2, Ψ_h→Ψ_0 but Δ_h=0
for h>0 whereas Δ_0=1. The needed coefficient is x2=1/h. This
tests an inference about subspace convergence, not any physical
claim about the actual seed. Since the proposed diagnostic allows
unbounded arbitrary coefficients, that inference requires payment.

With a separate coefficient budget, one can instead compare before
projecting. In the actual control problem, ||M_h^-1 L_h r||≤C_mN(r)
under the N41 fixed-m interfaces. Applying (5.1) to that very vector
and using (2.1) yields the conditional estimate

 Δ_m≤C_m[||e_h||2+ω_m(h)+(t_h²+ω_m(h))N(r)].           (5.3)

This avoids a rank-continuity assumption but does not preserve the
t_h²-only remainder price and still requires the unknown Δ_m>0.
It is recorded to distinguish the coefficient-controlled problem
from the freely enlarged projection. It pays neither missing input.

## 6. Direct attempts at strict positivity, and why they stop

**Attempt A: transfer the N41 finite-source trace contradiction.**
In N41, equality of complete far fields gave equality of two outgoing
Helmholtz fields on G_C by Rellich and unique continuation. Boundary
limits on ∂C then contradicted the smooth nonzero g. Here Δ_m=0
would instead give, for one ζ in C³,

 Im((-T_m-Φ_mζ)conj(Q_m))=0 on Σ.                    (6.1)

Equation (6.1) is only one real product relation on one surface. It
is not equality of outgoing fields, not complete Cauchy data, and
not a zero Dirichlet trace for the difference of P_Cg and a finite
Poisson sum. Products of solutions do not obey the same homogeneous
equation: for Helmholtz F,G,
(Δ+2k²)(F conj(G))=2∇F·∇conj(G). The extended normal derivative
also carries derivatives of the normal field. No continuation of
(6.1) to the housing follows from the fixed Green source theorem.
This is the exact point at which the old positive-tail proof fails.

An equivalent exterior check keeps the change visible. For an actual
real σ define only in G_B

 Z_h^σ=W-U_h-E_B^+(Q_hσ).

It is the outgoing solution with boundary -T_h-Q_hσ. Its projection
outside all three complete actual far-field columns is

 (I-P_h^3)(Z_h^σ)∞
 =(I-P_h^3)[(P_Cg-B_h)∞-(E_B^+(Q_hσ))∞].             (6.2)

The new term is not known to lie in the three-column span. Thus the
old d_h>0 is not a lower bound for (6.2). No inward continuation of
E_B^+(Q_hσ) is needed or asserted here.

**Attempt B: use linked load and passivity to force the phase minor.**
Section 4 computes their actual contribution, not merely a formal
analogy: it is ∫a_m=0. This gives no pointwise sign. The real radiation
Gram and the six-column boundary phase Gram use different pairings;
the latter contains the products in (3.2), including their weights
Q_m and all cross terms. No source identity read supplies their
augmented determinant. The actual comparison (4.4) has the same
positive radiation Gram, independent phases and linked passivity
with Δ0=0. The extra finite-source nonvanishing would therefore need
new evidence beyond those common identities. No such evidence was
found in the present direct attempt or targeted retrieval.

**Attempt C: construct σ from a minimizing real part.**
For any proposed ζ the formula (2.4) only minimizes the component
parallel to Q_h. It leaves the actual function
A_(Q_h)(-T_h-Φ_hζ). No ζ solving this function equation was obtained
from (3.1), the optical rescaling or the source normalizations.
Even a zero of its six-variable least-squares value would still
require the divisibility and smooth norm checks of §2, followed
by the actual balanced moment and remainder realization. The
regularizations σ_ε are not controlled smooth corrections. The
continuous-source cancellation (4.4) cannot be substituted for
these finite columns. Nor is an observation shift later undone,
or a wall collapsed onto D_h, used as a supposed solution.

These are failures of the three arguments at specified arrows. They
do not establish that Δ_m is positive, zero, or undecidable by any
other method. No generic-trace example is used to make a claim about
its actual value.

## 7. Exact first unpaid finite input

Let ψ_i be exactly (3.2), and v_m exactly (3.3). Define

 K_ij=∫_Σ ψ_iψ_j dS,  b_i^ph=∫_Σ ψ_i v_m dS,
 γ=∫_Σ v_m² dS.

If x is in ker K then Σx_iψ_i=0 in L², so x·b^ph=0. Hence
b^ph is in ran K. Expanding
||v_m-Σx_iψ_i||²=γ-2x·b^ph+x^tKx and minimizing on the
orthogonal complement of ker K proves

               Δ_m²=γ-(b^ph)^tK†b^ph.                (7.1)

When K>0, block Gaussian elimination gives

 Δ_m²=det([[K,b^ph],[(b^ph)^t,γ]])/det K.             (7.2)

This is a fully specified matrix of the actual field functions; it
is not an assertion about its sign beyond nonnegativity. To claim
strict positivity one must show v_m outside their real span. For
example, if all six ψ_i and v_m have a nonzero seven-point evaluation
minor on Σ, the seven functions are independent; this would also
give K>0 and the required positive numerator. With smaller phase
rank, one must prove the actual rank and a separating minor for an
actual spanning subset. An unspecified generic minor does not do so.

No such minor, lower Gram eigenvalue, or zero identity has been
established for the fixed points y_p, rows R_p, housing kernel,
original V and linked c_m. Analyticity shows that a minor is analytic
as permitted parameters vary. It does not show it is not identically
zero on this particular constrained construction. The finite
source design was built for quadrature accuracy and passivity, not
with a proved phase minor. We do not change that design to assume
one, perform a parameter scan, or claim almost-everywhere success.

If K>0 and the numerator of (7.2) were independently proved positive,
(5.2) and (2.2) would recover an h^-6 exp(2μ/h) necessary profile
price at fixed m and sufficiently small relative residual. That
conditional sentence is not the assigned endpoint advance: its
new indispensable input is precisely what remains unpaid.

If (7.1)=0, a coefficient vector K†b^ph, adjusted by the explicit
c_m shift in (6) of S, solves only the enlarged phase relation.
It does not by itself give a smooth σ, its norm, an attainable
moment vector, or control of R_h. No actual zero value or actual
finite coefficient vector has been proved here.

## 8. A36 compatibility and the excluded inner-wall channel

Accepted fact 3079f11ab880c409 uses
λ_*=i(Q_h-Λ_B^-T_h), δ_*=Im(conj(Q_h)Λ_B^-T_h) and the real
functional ℓ_*(f)=Re∫ f conj(λ_*). It gives

 ℓ_*(T_h)=-P(T_h),
 ℓ_*(Tr E_Dh^+[-q_h v+i r'/conj(q_h)])=0

for complete real inner velocity v and real area-zero r'. Set v=0
and r'=r_h/4. The profile transport in S preserves its actual area
mean, so this is exactly our response V_h[r]. Also
ℓ_*(Q_hσ)=∫σδ_*. Equation (2) therefore requires

                    ∫σδ_*=P(T_h).                    (8.1)

For a nonzero residual e_h as defined in §2 the exact identity is
∫σδ_*=P(T_h)+ℓ_*(e_h). Signs and the factor 1/4 are retained.

If δ_* is not identically zero, A36's scalar choice
σ0=P(T_h)δ_*/||δ_*||2² pays (8.1). Nonetheless

 A_(Q_h)(-T_h-Q_hσ0)=A_(Q_h)(-T_h)

pointwise. The same holds for every other real speed, at every Q_h
zero as well. Thus no scalar-compatible choice can change the
phase diagnostic; it can only satisfy a separate necessary scalar
condition. The unproved joint-near-seed scalar-price task is not
used here.

Conversely the three arbitrary columns in Ψ_h need not be outputs
of A36's balanced K. A formal enlarged phase solution would not
automatically have ℓ_*(Φ_hζ)=0. Scalar compatibility and actual
coefficient realization cannot be omitted in a zero alternative.

The ordinary inner-wall channel excluded from this test would be

 v in C∞(∂D_h;R) ↦ A_(Q_h)(-Tr_Σ E_Dh^+[q_h v]).       (8.2)

In particular, v supported on an exposed housing patch of ∂D_h
away from apertures acts through the full exterior Poisson problem,
not solely through a protected cap and the three moments in (1).
The cap-only estimate (1) is not an estimate of (8.2). If a positive
phase obstruction were eventually proved for the present restricted
consumer, (8.2) would be an exact additional interface to examine.
No necessity or sufficiency of that channel is established by this
unresolved result, and no full inverse for it is launched. A36's
larger closure theorem is not contradicted.

## 9. Bounded disposition

The actual diagnostic has been reconstructed with its correct
normalization, zeros, physical area, original load and limiting
target. The only cancellation established from the physical
construction is the exact integral cancellation, not the complete
phase function. Two positivity transfers and the minimizing-speed
construction stop at the explicit gaps above. The first missing
decision is (7.1) for the actual finite design, with rank stability
or a coefficient budget for any passage to positive h.

This is a bounded failure, as authorized by TASK.md. The existence
of that gap is the result; a conditional profile inequality is not
advertised as an endpoint advance. No outer-motion lower cost,
controlled cancellation, whole zero wall, nonlinear iteration or
original CB pair has been proved. Stop without an automatic deeper
module, new physical design or additional gate.
