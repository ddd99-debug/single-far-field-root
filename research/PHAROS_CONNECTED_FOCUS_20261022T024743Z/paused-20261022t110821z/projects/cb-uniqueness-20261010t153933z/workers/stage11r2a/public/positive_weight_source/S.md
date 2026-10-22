# Statement of the bounded author proposition

Fix k>0 and d in S² before geometry and keep p(x)=exp(ik d·x), with
coefficient one. A legal CB material is a nonempty bounded path-connected
open subset of R³ with connected compact embedded one-sided C∞ complete
boundary and connected own exterior. Its actual sound-soft total field
is U_D=p+s_D. The normal points from material into fluid, and FF4 means
s_D(rω)=exp(ikr)F_D(ω)/(4πr)+O(r^-2).

Use the following fixed actual objects of accepted be009316fe50f7a8.
In a frame with e3=d, put R0=32/k, a=8/k, x0=R0 e1, and
B={(sqrt(x1²+x2²)-R0)²+x3²<a²}. Choose its accepted complete inward
continuation width ε_B>0, set δ=min(ε_B/4,1/(2k)), b=a-δ, and
C={(sqrt(x1²+x2²)-R0)²+x3²<b²}, Γ=∂C. Let V=U_C, W be the actual
continuation of U_B to all G_C, g=W|Γ, q_C=∂ν_C V, and P the complete
outgoing exterior Dirichlet Poisson operator for physical area. Its
kernel P_y has distributional trace δ_y; set K_y(x)=∂ν_C,x P_y(x), x≠y.
Then W=V+Pg. The fixed observation norm is

    K={dist(x,∂B)≤δ/4}, O_η={z∈C³:dist(z,K)<η},
    ||v||_Y=max(||v||_H∞(Oη),4π||v^∞||_C0(S²)),

with the same positive η as be009, fixed before any grid or aperture.
Here v^∞ is the ordinary far field. Y includes the entire complex
collar and the complete complex FF4, with no angular truncation.

Write
Y(θ,φ)=((R0+b cosθ)cosφ,(R0+b cosθ)sinφ,b sinθ),
J(θ)=b(R0+b cosθ), f=(Re g,Im g,cosφ), H^0=(Pf1,Pf2,Pf3),
c0=(1,i,0)^T. The actual g depends only on θ. For every real row list
define H_j=Σ_p r_pj P_y_p, F=H^∞, G=F*F, b_load,j=4πF_j(-d), and
ρ(H)=-Im(c0* b_load)/(k c0*G c0). The Gram uses ordinary area on all
S². Column norms are C³→Y operator norms; finite vector norms are
Euclidean. Surface derivative norms use the fixed metric; chart C¹
norms are the maximum of value and real derivative operator norms.

Let θ_* be the least representative in [0,2π] maximizing
|Im(conjugate(g(θ))g'(θ))|. The proof shows its maximum is positive.
Set y_*=Y(θ_*,0), g_*=g(θ_*), ω_*=Im(g'(θ_*)/g_*), A_*=R0+b cosθ_*.
All constants below depend only on these fixed actual objects and fixed
finite derivative orders, not on n or h. No uniformity in k is asserted.

## Initial arithmetic, weights and legal rows

For every sufficiently large integer l, choose initially

    n=4l+1, N=2l, s=2π/n, m=n²,
    u_i=(i+1/2)s, v_j=(j+1/2)s, -2l≤i,j≤2l,
    y_ij=Y(θ_*+u_i,v_j), p0=(2l,2l).

These are the usual shifted periodic n×n nodes; p0 is exactly the far
node Y(θ_*+π,π). This odd subsequence is an initial arithmetic choice,
not a claim for R19's even subsequence or a change of a frozen grid.
Define the auxiliary zero multiplier and its positive regularization

    w0_n(u,v)=1-[cos(Nu)+cos(Nv)]/2,
    d_n=s^12, w_n=(w0_n+d_n)/(1+d_n),
    a_ij=s²J(θ_*+u_i)w_n(u_i,v_j), v_ij=a_ij f(θ_*+u_i,v_j).

On this grid w0_n vanishes at p0 only; every other weight is positive.
The regularized weights a_ij are strictly positive everywhere, bounded
above by C s², and a_p0 is comparable to s^14. The unregularized zero
is only coefficient data. Neither it nor a zero channel is a body.

The proof gives an explicit real perturbation to r_p^old with
Σ_p|r_p^old-v_p|≤s^12, each individual change ≤s^12/m, first and third
coordinates nonzero, and pairwise nonparallel directions. Its designated
row satisfies |r_p0^old|≤C s^14. Define H^- by omitting only p0 as
reference data; write ρ0,n=ρ(H^-) and

    S_n(x)=Σ_(p≠p0)(r_p1^old+i r_p2^old)K_y_p(x),
    β_n=q_C+ρ0,n S_n.

For all sufficiently large n in this subsequence the following hold.

1. **Full pre-feedback accuracy.** All three raw, old and reference
columns satisfy ||H-H^0||≤C s^12. For old and reference data also
||ρ(H)Hc0-Pg||_Y≤C s^12=o(s^8). The constants use a proved finite
C^12 source bound and exact Fourier aliasing, with no analytic-strip
or exponential claim. The deletion costs C s^14 in Y and in every
fixed local derivative near y_*. Throughout a fixed column neighborhood,
G≥λ0 I/2, 3/4<ρ<5/4, where λ0=λ_min((H^0)^∞*(H^0)^∞)>0.
Before feedback |ρ-1|≤C s^12; the complete load and Gram errors have
the same order. The neighborhood and its Lipschitz constants are fixed.

2. **Unchanged leading source and phase.** On a disk D_n centered at
y_* of physical radius c s/k, every remaining source has clearance
at least c s/k and, for 0≤j≤3,

    ||S_n||_Cj(Dn)+||β_n||_Cj(Dn)≤C_j s^(-1-j).

At its center |β_n| is comparable to s^-1, |dβ_n|≤C/s, and

    sβ_n(y_*)=a_lat g_*+O(s log(2/s)),
    Im(dβ_n/β_n)(y_*)=χ_lat ω_* dθ+O(s log(2/s)).       (S1)

Here L=(Z+1/2)², R(t)=sqrt(b²t1²+A_*²t2²),
a_lat=J(θ_*)/(2π) Σ_(t∈L)R(t)^-3,
b_lat=3J(θ_*)b²/(2π) Σ_(t∈L)t1²R(t)^-5,
χ_lat=b_lat/a_lat∈(0,3). Both sums converge and are positive.
The physical phase-gradient norm tends to χ_lat|ω_*|/b>0.
All derivatives hold the entire grid and all weights fixed.
The legal perturbations cost C_j s^(9-j) locally, j≤3.

3. **One existing row, full feedback and sharp final bias.** Move only
p0's outer endpoint to y_* and replace it by (Re ζ_n,Im ζ_n,0). Put
e=s³/k, H_n(ζ)=H^-+P_y_*(Re ζ,Im ζ,0) and recompute the complete
b_load(ζ), G(ζ), ρ(ζ). The exact two-real feedback has a nonzero root

    ρ(ζ_n)ζ_n=-2πe³ B_n,
    β_n^e=q_C+ρ(ζ_n)S_n, B_n=β_n^e(y_*).               (S2)

It obeys |ζ_n| comparable to s^8, |ρ(ζ_n)-ρ0,n|≤C s^8,
||β_n^e-β_n||_Cj(Dn)≤C_j s^(7-j), j≤3, and retains the source-phase
reserve. The new horizontal direction differs from every other row.
There are still exactly m nonzero rows and only the original three
columns. Rebuilding the full real symmetric A_n gives
(A_n-ikG_n)ρ_n c0=b_load,n, ||A_n||≤C and
||(A_n-ikG_n)^-1||≤2/(kλ0), where ρ_n=ρ(ζ_n).

More precisely, with the far-field inner product conjugate-linear in
its first argument, put

    Z_*=-2π a_lat g_*/k³, E0=||(Pg)^∞||_L2²,
    r_*=[-Im(q_C(y_*) conjugate(Z_*))
          -2k Re(Z_* <(Pg)^∞,P_y_*^∞>)]/(kE0),
    V_*=Z_*P_y_*+r_* Pg.

Then ζ_n/s^8→Z_*, (ρ_n-1)/s^8→r_* and

    (ρ_n H_n c0-Pg)/s^8→V_* in Y, ||V_*||_Y>0.        (S3)

Consequently Q_new,n=||ρ_n H_n c0-Pg||_Y is comparable to s^8,
and Q_new,n/s^8→||V_*||_Y. This is a finite-design bias statement,
not an unconditional lower bound for a positive-h physical residual.

4. **Quantitative zeros and annulus.** Set
q_ext,n=β_n^e-2πe³B_n K_y_* and X_e(z)=exp_y_*(ez), in an outward-
oriented orthonormal frame whose first direction is the phase covector
of β_n. On fixed disks about z_±=(0,±1), the complete map
(Re(q_ext,n/B_n),e^-1 Im(q_ext,n/B_n))∘X_e differs in C¹ by at most
C s from (1-|z|^-3,a_n z1), where a_n=|Im(dβ_n/β_n)(y_*)|≥c>0.
It has two transverse zeros of opposite index. At its positive-index
zero z_n,- put L_n=D_z(q_ext,n∘X_e)(z_n,-), λ_n=σ_min(L_n), and
Ψ_n(t)=X_e(z_n,-+λ_n L_n^-1 t). For a fixed κ>0 and r_n=κs³,

    λ_n comparable to s²,
    sup_(|t|≤2r_n)||D_t(q_ext,n∘Ψ_n)-λ_n I||≤λ_n/32.

The annulus reserve λ_n r_n is comparable to s^5. The chart has
physical diameter ≤C s^6/k and contains a geodesic disk of radius
c s^9/k; its derivative singular values are comparable to s³/k
and s^6/k. It stays a distance comparable to e from the new endpoint
and at least c s/k from all others. In particular
Q_new,n/(λ_n r_n)≤C s³→0.

5. **Same-body physical consumer and its explicit unpaid conditions.**
For each final frozen n use the same degree-one ball cavity, complete
three-dimensional resonant space, six real controls and m positive
channels of accepted be009/0344. Choose finite disjoint routes and
transmission parameters after the list edit, then keep them fixed.
Their same actual outgoing root supplies a legal CB body D_n,h,
with gap from ∂B at least δ and complete reach at least c_n h²/k.
On its unchanged exposed patch write q_n,h=∂ν_Dn,h U_Dn,h.

Let e_ν,n(h) be the complete aperture mass error, d_ap,n(h) the maximal
aperture displacement and M_ν,n(h) the actual full trace-TV bound,
defined from all three actual coefficients and the background in P§8.
Then on the zero neighborhoods

    ||q_n,h-q_ext,n||_C1≤R_q,n(h),
    R_q,n(h)≤C[e^-4 e_ν,n(h)+e^-5 d_ap,n(h)M_ν,n(h)],
    ||U_Dn,h-W||_Y≤Q_new,n+E_new,n(h).                  (S4)

The unchanged finite-design geometry/root/mouth thresholds, together
with the explicit requirements

    e_ν,n(h)≤c s^17,
    d_ap,n(h)M_ν,n(h)≤c s^20,
    E_new,n(h)≤s^8,                                    (S5)

suffice for an actual unique transverse q zero in Ψ_n(|t|≤r_n),
located in |t|<r_n/4, derivative least singular value ≥λ_n/2,
|q_n,h∘Ψ_n|≥λ_n r_n/4 and angular phase derivative ≥1/2 on
r_n/2≤|t|≤r_n. A second opposite-index zero also persists. The
actual whole-Y error is then ≤C s^8. For each frozen n these are
eventual conditions as h→0; no quantitative h(n) or joint cost is given.

For a requested small ε choose the initial n≡1 mod 4 with s comparable
to ε^(1/8) and C s^8<ε, then meet the displayed physical conditions.
The annulus reserve is comparable to ε^(5/8), physical diameter at
most C ε^(3/4)/k, and inscribed radius at least c ε^(9/8)/k.
These are source/seed comparisons only. Inner-direction separation,
routes, tube logarithms, six-control inverse/allowance, receiver/cell
moduli, actual target price, all-order neighborhoods, second complete
zero wall and an original equal-FF4 pair are not supplied.
