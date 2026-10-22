# Atomic exposed-source margins in a positive periodic quadrature family

execution_backend: PHAROS. Worker stage11r2a, continuation round19.
Status: AUTHOR_UNVERIFIED. One complete candidate proposition, not a fact.
TASK forbids fact_submit this round. The accepted inputs are
be009316fe50f7a8 and 0344a2af43a272ae.

## Fixed actual data

Fix k>0 and d in S² before geometry, and retain the sole coefficient-one
incident plane p(x)=exp(ik d·x). In an orthonormal frame with e3=d put
R0=32/k, a=8/k, x0=R0 e1, and
B={x:(sqrt(x1²+x2²)-R0)²+x3²<a²}.
As in accepted be009, let ε_B be a positive complete inward analytic
continuation width for the actual sound-soft field U_B; fix
δ=min(ε_B/4,1/(2k)), b=a-δ, and
C={x:(sqrt(x1²+x2²)-R0)²+x3²<b²}.
Write Γ=∂C, V=U_C, W for the actual continuation of U_B to all G_C,
g=W|Γ, q_C=∂ν_C V, and P for the complete outgoing exterior Poisson
operator with physical-area kernel P_y. Thus W=V+Pg. The normal ν_C
points from material into fluid. Put K_y(x)=∂ν_C,x P_y(x), x≠y.

Use the fixed complete collar K={dist(x,∂B)≤δ/4}, the positive complex
width η of be009, X=H∞({z in C³:dist(z,K)<η}), and
||v||_Y=max(||v||_X,4π||v^∞||_C0(S²)). Here v^∞ is the ordinary far
field, and the full complex FF4 coefficient is 4πv^∞. No observer or
radiation direction is removed.

Parameterize Γ by
Y(θ,φ)=((R0+b cosθ)cosφ,(R0+b cosθ)sinφ,b sinθ),
J(θ)=b(R0+b cosθ).
The actual analytic g depends only on θ. Set
f=(Re g,Im g,cosφ), H^0=(Pf1,Pf2,Pf3), and c0=(1,i,0)^T.
For any real finite rows r_p at endpoints y_p let
H_j=Σ_p r_pj P_y_p, F=H^∞, G=F*F, b_load,j=4πH_j^∞(-d), and
ρ(H)=-Im(c0* b_load)/(k c0*G c0).
The Gram uses all three columns and all of L²(S²) with ordinary area.

All constants below can depend on these fixed actual data and the
fixed point selected next, but not on n or on the physical aperture h.
Comparisons c s^α≤quantity≤C s^α use positive constants with that scope;
physical units are carried by those constants. All surface C^j norms
use this fixed smooth metric, or equivalent local coordinate norms.

## Candidate conclusion and exact initial family

Let θ_* be the least representative in [0,2π] maximizing
|Im(conjugate(g(θ))g'(θ))|. The proof shows that this maximum is
positive, so g_*=g(θ_*)≠0 and ω_*=Im(g'(θ_*)/g_*)≠0.
Fix it once, set y_*=Y(θ_*,0),
A_*=R0+b cosθ_*, and let n tend to infinity through even integers.
Write s=2π/n and m=n². Use precisely the positive rectangular periodic
rule with nodes
θ_i=θ_*+(i+1/2)s, φ_j=(j+1/2)s,
i,j=-n/2,...,n/2-1, interpreted modulo 2π,
weights w_ij=s²J(θ_i)>0, and raw rows v_ij=w_ij f(θ_i,φ_j).
This is a shifted instance of the existing positive periodic rules.

Perturb these REAL rows to r_p^old so that their directions are distinct,
their first and third coordinates are nonzero, and
Σ_p|r_p^old-v_p|≤s^8.
The proof gives a finite explicit selection and its source-norm costs.
Delete only the row p0=(n/2-1,n/2-1), as reference coefficient data.
Its endpoint stays a fixed positive distance from y_* as n increases.
No zero channel is asserted to be physical. Let H_n^- contain exactly
the remaining rows, set ρ_0,n=ρ(H_n^-), and define the COMPLETE field

β_n(x)=q_C(x)+ρ_0,n Σ_(p≠p0)(r_p1^old+i r_p2^old)K_y_p(x).       (S1)

For all sufficiently large even n the following hold.

1. **Source point and full derivative bounds.** The fixed point y_*
is the center of an inter-node cell; its clearance from all remaining
nodes is at least c s/k. On the disk dist_Γ(x,y_*)≤c s/k,
||β_n||_Cj+||Σ_(p≠p0)(r_p1^old+i r_p2^old)K_y_p||_Cj
 ≤C_j s^(-1-j), 0≤j≤3.                                     (S2)
At its center |β_n(y_*)| is between c/s and C/s and
|dβ_n(y_*)|≤C/s. The frozen-grid phase covector has the explicit limit

Im(dβ_n/β_n)(y_*) = χ_* ω_* dθ + O(s log(2/s)),              (S3)

where the error is a real covector in the fixed (θ,φ) coordinates,
L=(Z+1/2)², R(u)=sqrt(b²u1²+A_*²u2²),

a_*=J(θ_*)/(2π) Σ_(u∈L) R(u)^(-3),
b_*=3J(θ_*)b²/(2π) Σ_(u∈L) u1²R(u)^(-5), χ_*=b_*/a_*.

Both series converge, a_*,b_*>0 and 0<χ_*<3. In particular the
physical phase-gradient norm stays between two fixed positive
constants. Also sβ_n(y_*)=a_*g_*+O(s log(2/s)). These are statements
about the finite atomic field, not convergence to ∂ν_C W.

2. **Quantified legal perturbations and full finite-data cost.**
The initial row perturbation changes the background sum on the disk
in (S2), through derivative order j≤3, by at most C_j s^(5-j).
The single far-row deletion costs at most C s² in every such local
fixed derivative and in the full Y column norm. The positive rule
itself has a directly proved full Y error at most C s². Consequently
all initial and reference columns lie within C s² of H^0. Their full
G, b_load and ρ obey the margins in 0344, including
G≥λ_min(G^0)I/2, 3/4<ρ<5/4, and |ρ-1|≤C s².
No quantitative lower bound on all inner-direction separations or
all route clearances is claimed.

3. **One-row feedback at an explicit physical scale.** Replace the
same existing row and move only its outer endpoint to y_*. Put
e=k^(-1)s³, H_n(ζ)=H_n^-+P_y_*(Re ζ,Im ζ,0), and recompute all of
b_load(ζ), G(ζ), ρ(ζ). There is a nonzero ζ_n satisfying

ρ(ζ_n)ζ_n=-2πe³ B_n,
B_n=q_C(y_*)+ρ(ζ_n)Σ_(p≠p0)(r_p1^old+i r_p2^old)K_y_p(y_*).
                                                                    (S4)

It satisfies c s^8≤|ζ_n|≤C s^8 and |ρ(ζ_n)-ρ_0,n|≤C s^8.
The new background β_n^e=q_C+ρ(ζ_n)Σ_(p≠p0)(r_p1^old+i r_p2^old)K_y_p
has |B_n| comparable to s^-1, the same nonzero phase reserve, and
||β_n^e-β_n||_C2≤C s^5.
The final row is horizontal and nonzero; every other row has a nonzero
third coordinate, so its direction is distinct from theirs and from
the cavity poles. All m rows remain present. With the FULL updated
real interpolation matrix A_n specified in the proof,
(A_n-ikG_n)ρ_n c0=b_load,n, ||A_n||≤C,
||(A_n-ikG_n)^(-1)||≤2/(kλ_min(G^0)).
The final full bias is

Q_new,n=||ρ_n H_n c0-Pg||_Y≤C_Y s².                         (S5)

In particular no exponential accuracy is claimed after the charged
O(s²) deletion. For a requested accuracy ε, one can choose the initial
even n once, with s comparable to sqrt(ε) for small ε and C_Ys²<ε/2.
There is no subsequent increase of the frozen list.

4. **Quantified finite-limit zero chart.** Define
q_ext,n=β_n^e-2πe³B_n K_y_*.
In an oriented orthonormal frame at y_*, with first vector parallel
to Im(dβ_n/β_n), put X_e(z)=exp_y_*(ez). On fixed disks around
z_±=(0,±1), the complete scaled map
F_n(z)=(Re(q_ext,n/B_n),e^-1 Im(q_ext,n/B_n))∘X_e
has C¹ distance at most C s from
(1-|z|^-3,a_n z1), a_n=|Im(dβ_n/β_n)(y_*)|≥c>0.
It therefore has two transverse zeros, of opposite index. At the
positive-index zero z_n,- let
L_n=D_z(q_ext,n∘X_e)(z_n,-), λ_n=σ_min(L_n), and
Ψ_n(t)=X_e(z_n,-+λ_n L_n^(-1)t).
One can choose a fixed κ>0 and r_n=κ s³ such that

c s²≤λ_n≤C s²,
sup_(|t|≤2r_n)||D_t(q_ext,n∘Ψ_n)-λ_n I||≤λ_n/32.          (S6)

The chart is orientation preserving, misses every endpoint, and has
c s^6/k≤σ_min(DΨ_n)≤C s^6/k and
c s³/k≤||DΨ_n||≤C s³/k on its domain. Its disk image has diameter
at most C s^6/k and contains a geodesic disk of radius c s^9/k about
its center. Its distance from the new endpoint is comparable to
e=s³/k; its distance from all other endpoints is at least c s/k.
Thus the annulus reserve λ_n r_n is comparable to s^5. These are
conservative chart rates, not an optimization or a width-reset claim.

5. **Exact remaining same-root physical conditions.** After all
finite data and routes are frozen, the accepted construction supplies
one legal CB material D_n,h for sufficiently small positive h, with
the same three-mode cavity, six controls, connected material, full
boundary and own exterior, and unchanged unit p. Let e_ν,n(h) be the
full actual trace-mass error, d_ap,n(h) the aperture displacement, and
M_ν,n(h) its full trace total-variation bound, exactly as defined in
the proof from the actual three coefficients and background. On the
exposed zero disks the accepted conormal comparison can be bounded by

R_q,n(h)≤C[e^-4 e_ν,n(h)+e^-5 d_ap,n(h)M_ν,n(h)].             (S7)

Sufficient conditions for BOTH the scaled-zero and final annulus
inequalities of 0344 are
e_ν,n(h)≤c s^17, d_ap,n(h)M_ν,n(h)≤c s^20,                 (S8)
together with the unchanged finite-design geometry thresholds and
E_new,n(h)<ε/2. The constants c can be chosen independent of n.
For each frozen n these conditions are eventual as h→0, so the same
body has the claimed actual exposed zero and |q_n,h∘Ψ_n|≥λ_n r_n/4
on r_n/2≤|t|≤r_n, with angular phase derivative at least 1/2.

No quantitative h(n), routing, six-control inverse, receiver/cell
convergence, real target selection, all-order analytic/Gevrey norm,
residual-versus-reach, or full-wall closure estimate is asserted.
The smallness conditions (S8) display unpaid physical work; they do
not pay it. There is no second complete zero wall, original equal-
far-field pair, or change to the fixed original CB problem.
