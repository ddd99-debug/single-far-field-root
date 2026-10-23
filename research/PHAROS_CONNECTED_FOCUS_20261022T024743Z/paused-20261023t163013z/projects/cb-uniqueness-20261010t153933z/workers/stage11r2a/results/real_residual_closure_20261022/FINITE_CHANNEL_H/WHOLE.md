# R22 finite existing-channel probe — complete author object

AUTHOR_RESEARCH. NOT H. No native verification was run.


---

# Artifact: S.md

# Existing-channel finite net descent with compensated exposed charts

execution_backend: PHAROS. Worker stage11r2a, continuation R22.
Status: AUTHOR_RESEARCH, UNVERIFIED. This is a complete partial-result
candidate and a precise remaining-interface report, not a completed H.
No fact_submit is authorized by the current TASK and none is made.

The only mathematical predecessors used are accepted facts
be009316fe50f7a8 and 0344a2af43a272ae. The finite-family continuity
statement of accepted 9c6765dbbdd8695f is used only at its stated C1
scope. All new arguments, including the R19-type lattice calculation,
are internal to this manuscript. R19, R20, R21 and the advice cards are
not predecessors. Historical AUTHOR headings in native copies do not
change the native status of those three accepted facts.

## Fixed physical data and observation

Fix k>0 and d in S² first, and retain only p(x)=exp(ik d.x), with
coefficient one. A legal material is nonempty, bounded and path
connected, has complete connected compact embedded one-sided C∞
boundary, and has connected own exterior. For such a material E,
U_E is its actual complete sound-soft total field for this p.
For outgoing v, its FF4 coefficient F_v is defined by
v(rω)=exp(ikr)F_v(ω)/(4πr)+O(r^-2).

Choose the be009 orthonormal coordinates with e3=d. Put R0=32/k,
a=8/k and
B={(sqrt(x1²+x2²)-R0)²+x3²<a²}.
Choose the accepted complete inward continuation width ε_B and set
δ=min(ε_B/4,1/(2k)), b=a-δ,
C={(sqrt(x1²+x2²)-R0)²+x3²<b²}, Γ=∂C.
Write W for the actual continuation of U_B to all G_C, V=U_C,
g=W|Γ, q_C=∂ν_C V, and P for the full exterior Poisson operator
on C, with physical-area kernel P_y. Thus W=V+Pg.
The material normal points into the fluid. Put
K_y(x)=∂ν_C,x P_y(x) for x≠y on Γ.

Use exactly the master real Hilbert observation space

 X=H²({50/k<|x|<52/k};C) ⊕ H²(S²;C),
 ||v||_X²=||v||_H²({50/k<|x|<52/k})²+||F_v||_H²(S²)².

The analogous Y_plus uses 46/k<|x|<54/k and the identical full FF4
term. We identify an outgoing field with this pair when writing a
norm or inner product. All physical paths below are supported inside
|x|<44/k. No deep or complex continuation is required by these norms.

Parameterize Γ by
Y(θ,φ)=((R0+b cosθ)cosφ,(R0+b cosθ)sinφ,b sinθ),
J(θ)=b(R0+b cosθ). The actual analytic g depends only on θ.
Set f=(Re g,Im g,cosφ), H0=(Pf1,Pf2,Pf3), c0=(1,i,0)^T,
F0=H0^∞ and E0=||F0 c0||_L²(S²)².
Superscript ∞ denotes ordinary far field, so FF4 is 4π times it.

For any real three-column source map H, write
F=H^∞, G=F*F, b_load=4πF(-d), and
ρ(H)=-Im(c0* b_load)/(k||F c0||²).
The full G, its cross terms and all three equations are retained.

## Candidate proposition: what is actually constructed

Choose, before the grid and geometry are frozen, a point θ_* such that

 Im(conjugate(g(θ_*))g'(θ_*))≠0,
 g(θ_*+π)≠0.                                             (S1)

The proof establishes that such a point exists; the second condition
is not inferred from the first. Put y_*=Y(θ_*,0).
For a sufficiently large even integer n, let s=2π/n and use the
unchanged positive product periodic rule with nodes
θ_i=θ_*+(i+1/2)s, φ_j=(j+1/2)s,
i,j=-n/2,...,n/2-1, and raw rows v_ij=s²J(θ_i)f(θ_i,φ_j).
Make a real perturbation of total size at most s^8 so all directions
are distinct and all first and third coordinates are nonzero.
Let p0=(n/2-1,n/2-1), w=(n/2-2,n/2-1),
p+=(0,0) and p-=(-1,0).

Replace the one existing p0 row, as in 0344, by its nonzero horizontal
feedback row (Re ζ,Im ζ,0) at y_*. Set e_src=s³/k.
The initial ζ solves the complete passive feedback equation.
It is chosen only once. There are exactly m=n² physical channels;
the original far p0 endpoint has no channel thereafter.

There is a smooth real path, defined on a neighborhood of [0,1],
which changes only three existing whole-row strengths:

 σ_w(τ)=1+τ,
 σ_+(τ)=1+x_+(τ),  σ_-(τ)=1+x_-(τ),
 |x_+(τ)|+|x_-(τ)|≤C s²,  x_+(0)=x_-(0)=0.              (S2)

All other strengths, including that of ζ, equal one. Every multiplier
is positive. Endpoints and all row directions stay fixed.
For these full columns H_τ let ρ_τ=ρ(H_τ). The two balancing variables
solve the exact two-real equation

 q_C(y_*)/ρ_τ+
 Σ_(p≠feedback) σ_p(τ)(r_p1+i r_p2)K_y_p(y_*)
             =-ζ/(2π e_src³).                           (S3)

No complex row is reselected and no free feedback equation is invoked
after the initial design. The scalar multipliers in (S2) are the
actual extra source controls used to maintain (S3).

Let c_τ=ρ_τ c0. The full real symmetric interpolation matrix A_τ
specified in P satisfies

 (A_τ-ikG_τ)c_τ=b_load,τ,
 G_τ≥λ_min(G0)I/2, 3/4<ρ_τ<5/4.                         (S4)

All six entries of A_τ are implemented by the same six cavity controls.
They are not unused controls after another retuning.

Define y_bar=Y(θ_*+π,π), f_bar=f(θ_*+π,π),
D=J(θ_*+π)P_y_bar f_bar^T, and

 r_D=[-Im(c0* b_D)-2k Re〈F0c0,F_Dc0〉]/(kE0),
 L=Dc0+r_D Pg, b_D=4πD^∞(-d), F_D=D^∞.                  (S5)

Here r_D is real. The candidate proves L≠0 in X and, uniformly in
τ∈[0,1],

 R_src(τ):=Pg-ρ_τ H_τc0=(1-τ)s²L+O_Y_plus(s³).          (S6)

This is the COMPLETE original finite-source residual, including raw
quadrature, real-row perturbation, removed row, fixed feedback row,
passive rescaling and the third column. The raw periodic quadrature
error is O(s^4), proved for the actual source kernel without an
assumed analytic strip.

The complete source conormal
q_src,τ=q_C+ρ_τΣ_p σ_p(r_p1+i r_p2)K_y_p
has exposed transverse zeros of opposite index throughout the path.
On its positive-index moving chart Ψ_τ, constants independent of n
give, after reducing a fixed κ>0,

 r_s=κs³,   c s²≤λ_τ≤C s²,
 ||D(q_src,τ∘Ψ_τ)-λ_τI||≤λ_τ/32 on |z|≤2r_s.           (S7)

These charts stay in a preassigned source-free pair of surface
neighborhoods of size O(e_src), with room for the whole center path.
They are not claimed to remain in the initial tiny chart.

There is one finite set of actual routes, with all its original
rounding included, and one strictly positive h_* such that the
literal radius family

 r_p(h_*,τ)=ℓ_p h_*[1+h_*β_p(τ)],
 β_p(τ)=β_p(0)+μ^-1 log σ_p(τ),                           (S8)

together with the SAME six real roots
Re Z(h_*,β(τ),u_h(τ))=t_*² A_τ,
t_*=h_*³exp(-μ/h_*),
gives a smooth path D_τ of actual legal materials. In (S8) radii are
dimensionless; physical radii are divided by k.
The rounding is the full be009 smoothed-min construction at width
h_*²/100. Mouth rims move; the proof accounts for this motion.
No fixed-mouth C1 transmission theorem is imported.

At this SAME h_*, the actual residual R_τ=U_B-U_Dτ satisfies

 sup_(0≤τ≤1)||R_τ-(1-τ)s²L||_X≤s²||L||_X/32,             (S9)
 ||R_(3/4)||_X≤(9/31)||R_0||_X<||R_0||_X/2,
 ||R_(15/16)||_X≤(3/7)||R_(3/4)||_X<||R_(3/4)||_X/2.    (S10)

Both comparisons are against the actual residual before that update,
with no preprocessing that increases it. Along the entire path the
norm is at most (33/31)||R_0||_X. The original physical initial body
is D_0. The design, channel count and h_* do not change.

The complete physical fields, including the complementary field,
original load and actual third coefficient, converge uniformly to
the above source path before h_* is selected. The actual exposed
charts, their inverses, positive annuli and winding margins are paid
uniformly. Channel radii are ≥c_m h_*/k, complete reach is
≥c_m h_*²/k, and the outer gap is ≥δ. For every fixed integer j,
P gives finite bounds for the complete ambient maps and inverses,
their cumulative C^j costs, finite regraphs, full weak inverse,
source maps, and exposed-chart inverse derivatives. These bounds
can be large; no sum over infinitely many updates is asserted.

## Exact obstruction and uncompleted part of H

Let S_n be the real span in X of all
P_y_p and iP_y_p, using EVERY endpoint of the final existing list.
It contains the output of any three-mode solve with those endpoints,
irrespective of the chosen positive strengths and six real A entries.
The candidate constructs the norm-one real functional

 ℓ_n(v)=Re〈r_perp,v〉_X/d_n,
 r_perp=Pg-Π_Sn Pg,  d_n=||r_perp||_X>0.                 (S11)

An explicit finite Gram formula for d_n is given in P.
On a predeclared compact positive-strength/symmetric-A box containing
the path, its full physical model error ε_phys(h) tends uniformly
to zero. We may additionally choose the initial h_* so that
ε_phys(h_*)≤d_n/4. Every state in that entire box then obeys

 ℓ_n(U_B-U_D)≥3d_n/4.                                   (S12)

Consequently a half-step within that box is impossible from a state
with residual norm <3d_n/2. This is a quantitative threshold for that
restricted finite-endpoint family, not a claim that the initial or
first updated residual lies below it. Equations (S9)–(S10) prove the
opposite of an asserted first-step obstruction.

Two finite successful updates do not provide a noncircular full H
input class closed under the required later ordinary inner/outer
motions, with every new target eligible for a further affordable
update. The class cannot be defined as the path's successful
outputs, and the finite-endpoint floor cannot be hidden by such a
definition. The still missing arrow is an actual next-target/control
criterion on an independently specified class allowing the needed
whole-wall motion, proved at this new state with its full costs.

This packet establishes neither that such first reentry is impossible
nor that it has been achieved. It gives a candidate for the concrete
finite physical decrease and chart part, plus a rigorous-scope floor
test for its restricted continuation. H and the original equal-FF4
endpoint remain unproved; no new fact is claimed.


---

# Artifact: P.md

# Complete partial-result proof and H interface audit

AUTHOR_RESEARCH. The new arguments in this file are one self-contained
candidate; no intermediate statement here is a verified predecessor.
The accepted inputs are be009316fe50f7a8 and 0344a2af43a272ae, cited
at their precise scope. No external theorem is imported independently
of those accepted proofs. This is not a proof of the original target.

## 1. Fixed kernel bounds and a justified initial choice

The complete native be009 proof §§1–2 gives the actual W,V,g,P of S,
analyticity and axisymmetry of g, independence of Re g and Im g,
real positive G0, and

 Im(c0* b0)+k E0=0.                                      (1.1)

It also gives the full fixed-domain exterior inverse for C.
The native 0344 proof §5 gives, in physical surface distance r,

 Re K_y(x)=1/(2πr³)+O(r^-2),
 |D_x^a D_y^b K_y(x)|≤C_ab r^(-3-a-b),                   (1.2)

off the diagonal for every fixed needed order, and the smooth joint
imaginary kernel

 Im K_y(x)=k∫_S² conjugate(P_x^∞)P_y^∞.                  (1.3)

The real order-zero symbol remainder is included in (1.2).
In local source coordinates its differentiated remainders have their
corresponding orders. These are the complete torus kernels, not a
flat or real-only replacement.

Here is the extension of the fixed source estimates to the master
observer. For real x in the closure of A_plus and y in Γ,
|x-y|≥6/k+δ. The exact formula in be009 §1 is

 P_y(x)=∂ν_y Φ_k(x-y)-Λ_C[Φ_k(x-·)|Γ](y),
 Φ_k(z)=exp(ik|z|)/(4π|z|).                              (1.4)

For every fixed number of x and y derivatives, the first kernel and
the boundary function on the right have bounded corresponding
derivatives on this separated compact product. The fixed complete
DtN maps H^(r+1)(Γ) to H^r(Γ); its bounds at every fixed r follow
from the complete local boundary parametrix corrected by the fixed
outgoing inverse, as used in the accepted proofs. Take r above the
number of required y derivatives plus two. Sobolev embedding on the
two-dimensional Γ bounds those derivatives uniformly in x. The same
reasoning applied after up to two x derivatives gives the H²(A_plus)
bound. Taking one more derivative proves continuity in that norm.
For the full far field, taking the ordinary far field in (1.4) gives

 4πP_y^∞(ω)=∂ν_y exp(-ikω.y)
             -Λ_C[exp(-ikω.(·))|Γ](y).                   (1.5)

All angular derivatives through order two and all fixed source
derivatives of this expression are bounded. Thus, for every fixed j,

 K_j^+=sup_y ||D_y^j(P_y,4πP_y^∞)||_Y_plus<∞.             (1.6)

No observer norm is identified with the old collar norm. Equations
(1.4)–(1.6) establish the required new bounds directly. The old
collar norm may also be included in a product norm when invoking the
accepted source construction; the argument and all finite constants
remain valid on that product.

If Im(conjugate(g)g') were identically zero, on a nonzero interval
g would have constant phase. One fixed real analytic function
Im(exp(-iχ)g) would vanish on that interval and hence on the circle,
contradicting the accepted real independence. Therefore the open
set O={θ:Im(conjugate(g)g')≠0} is nonempty. The analytic function g
is not identically zero, so its zero set has no accumulation on the
circle: a nonzero analytic Taylor series at an accumulation point
would have an isolated first nonzero order, a contradiction.
In particular {θ:g(θ+π)=0} has empty interior. Choose θ_* in its
complement inside O. This proves both conditions (S1) before n is
selected. Set g_*=g(θ_*), ω_*=Im(g'(θ_*)/g_*)≠0.

This is an admissible new initial design selection. It neither claims
that the old R19 maximizing point satisfied the antipodal condition
nor replaces a previously H-qualified design.

## 2. Complete periodic quadrature and the fixed initial feedback

For each column use the Y_plus-valued periodic function
T_j(θ,φ)=J(θ)f_j(θ,φ)(P_Y(θ,φ),4πP_Y(θ,φ)^∞).
Equation (1.6), with four and then five source derivatives, makes
T_j a C4 periodic Banach-valued function with bounded derivatives.
For its Fourier coefficients, integrate twice by parts using
(1-∂θ²-∂φ²)²:

 ||hat T_j(l)||≤M4(1+|l|²)^-2,   l∈Z².                  (2.1)

The sequence on the right is summable in two dimensions. Hence the
Fourier series converges absolutely in the observation Banach space.
Its sum equals T_j: convolution with the product Fejér kernels
converges uniformly to a continuous periodic Banach-valued function
by uniform continuity, and both functions have the same coefficients.
The finite periodic rule therefore may be applied term by term.
Every nonconstant frequency surviving the rule has l=nq, q≠0.
Arbitrary grid shifts contribute only factors of modulus one, so

 ||H_raw-H0||_(C³→Y_plus)
 ≤C M4 Σ_(q≠0)(1+n²|q|²)^-2 ≤C_Q s^4.                  (2.2)

This is cancellation in the actual periodic rule, not a sum of
absolute local second remainders and not a new set of weights.
The positive weights satisfy Σw_p=4π²bR0, and max|v_p|≤Cs².

For completeness an explicit admissible perturbation is available.
Enumerate all m=n² rows. Let a=s^8/(sqrt(3)m),
N=3m+10, t_l=l/(N+1), 1≤l≤N, and try
v_p+a(t_l,t_l²,t_l³). The first and third coordinates exclude at
most four choices. Nonparallelism to each previously chosen nonzero
row excludes at most three, because at least one cross-product
component is a nonzero polynomial of degree at most three.
It cannot vanish identically since its three vector coefficients
would make e1,e2,e3 all parallel to that row. Fewer than N choices
are excluded. Select the first allowed one. Then

 Σ_p |r_p-v_p|≤s^8.                                     (2.3)

Every direction is distinct, all first and third coordinates are
nonzero, and no direction is a cavity pole. The full observation
cost is ≤K_0^+s^8.

Delete p0 as reference coefficient data only. Its limiting endpoint
is y_bar, a fixed distance from y_*. This costs O(s²) in the full
three-column norm and in every fixed conormal derivative near y_*.
Write H^- for the remaining columns and
S^-(x)=Σ_(p≠p0)(r_p1+i r_p2)K_y_p(x).
The positivity/optical computation in accepted 0344 §2, using
(1.1), supplies a fixed neighborhood of H0 on which

 G≥λ0 I/2, E≥E0/2, 3/4<ρ<5/4,
 |ρ-1|≤C||H-H0||, ||D^jρ||≤C_j                         (2.4)

for each fixed j, where λ0=λ_min G0. The norm can be the product
observer just described. The load uses point evaluation of the
smooth full far field at -d, controlled by (1.5); no estimate of
arbitrary L² point values is used.

We reconstruct the source background estimates needed for feedback.
Use local coordinates u=(θ-θ_*,φ), and put
A_*=R0+b cosθ_*, R(u)=(b²u1²+A_*²u2²)^(1/2).
At observer y_* the complete kernel has expansions

 Re K_Y(u)(y_*)=(2π)^-1 R(u)^-3+O(|u|^-2),
 ∂θ Re K_Y(u)(y_*)=3b²u1/(2πR(u)^5)+O(|u|^-3),
 ∂φ Re K_Y(u)(y_*)=3A_*²u2/(2πR(u)^5)+O(|u|^-3).         (2.5)

These follow by differentiating
dist_Γ(y_*,Y(u))²=R(u)²+O(|u|³), with observer derivatives
∂θ r²=-2b²u1+O(|u|²), ∂φ r²=-2A_*²u2+O(|u|²), and
using (1.2). All observer derivatives hold every source point fixed.

Let Λ=(Z+1/2)² and use an even smooth cutoff supported in a fixed
small coordinate square. In each shell r≤|u|<2r, r≥cs, the number
of grid points is at most C(r/s)². Consequently

 s²Σ |u|^-p ≤ C, C log(2/s), C s^(2-p)
 according as p<2, p=2, p>2.                             (2.6)

The positive convergent lattice constants are

 a_lat=J_*/(2π) Σ_(l∈Λ)R(l)^-3,
 b_lat=3J_*b²/(2π) Σ_(l∈Λ)l1²R(l)^-5,
 χ_lat=b_lat/a_lat∈(0,3).                               (2.7)

Write the unperturbed sum as g_*A_s+E_s, with A_s real:
A_s=Σ_(p≠p0)w_p Re K_y_p and
E_s=Σw_p(g_p-g_*)Re K_y_p+iΣw_p g_p Im K_y_p.
Oddness of the leading terms in u1 or u2, with the even cutoff,
and (2.5)–(2.6) give at y_*

 A_s=a_lat/s+O(log(2/s)),   dA_s=O(s^-1),
 E_s=O(1),
 ∂θ E_s=(b_lat/s)g'(θ_*)+O(log(2/s)),
 ∂φ E_s=O(log(2/s)).                                    (2.8)

In detail, for the value of E_s the linear g' u1 leading kernel
sum cancels; the remaining summands are bounded by Cs²|u|^-1.
For its θ derivative the uncancelled term is
3s²J_*b²g' u1²/(2πR(u)^5); its infinite sum gives b_lat g'/s.
Every error is bounded by Cs²|u|^-2. The φ derivative leading
term has u1u2 and cancels. For dA_s the constant-J degree-minus-four
term is odd; all errors sum to O(s^-1). The tails outside the
cutoff are bounded, and (1.3) pays all imaginary-kernel sums.
Perturbation (2.3) costs O(s^(5-j)) in derivative order j≤3
on a small cell disk; its distance to every original node is ≥cs/k.
Thus it does not change any displayed leading term.

For β^-=q_C+ρ(H^-)S^- these estimates imply

 |β^-(y_*)|~s^-1, |dβ^-(y_*)|≤C/s,
 Im(dβ^-/β^-)(y_*)=χ_lat ω_* dθ+O(s log(2/s)).            (2.9)

For the ratio, write β^-=ρ g_*A_s+Q with Q=O(1).
Then dβ^-/β^-=[dA_s/A_s+dQ/(ρg_*A_s)]/
[1+Q/(ρg_*A_s)]. The first numerator term is real and bounded;
its imaginary contribution after division is O(s). Equation (2.8)
gives the second term and (2.9). There is no differentiation of
a moving-grid asymptotic.

On the whole small cell disk (2.6) also gives
||β^-||_Cj+||S^-||_Cj≤C_j s^(-1-j), j≤3.                 (2.10)

Now set e=e_src=s³/k and H(ζ)=H^-+P_y_*(Re ζ,Im ζ,0).
Use the exact accepted feedback map, here restated:

 ζ=-2πe³[q_C(y_*)/ρ(H(ζ))+S^-(y_*)].                    (2.11)

Its value at zero has magnitude comparable to e³/s. Its Lipschitz
constant is at most C e³, by (2.4). On a disk of radius C'e³/s,
choose C' large enough for the center value and then s small enough
that the Lipschitz constant is ≤1/4. The map sends that disk strictly
into itself. Its unique fixed point satisfies |ζ|~e³/s~s^8:
the upper bound is the disk radius, and the lower bound follows
by subtracting the at-zero value and using the 1/4 contraction.
The difference of ρ from ρ(H^-) is O(s^8).

The final feedback row is horizontal and nonzero; every other row
has nonzero third component. Directions remain distinct and avoid
the poles. All endpoints are distinct. The scalar source constant

 C_s=-ζ/(2πe³)=q_C(y_*)/ρ(H(ζ))+S^-(y_*)                 (2.12)

has magnitude comparable to s^-1. This completes the initial finite
source selection. It is not yet a physical body.

## 3. Two genuine positive-strength balancing controls

Hold ζ and all directions and endpoints fixed. For the two near
nodes p± define α_±=r_p±,1+i r_p±,2 and
B_±=α_± K_y_p±(y_*). For the surviving far neighbor w define
α_w similarly. The real linear map

 B_s:R²→C,  B_s(x)=x_+B_++x_-B_-                       (3.1)

is invertible with ||B_s^-1||≤C, uniformly for small s.
Here is the determinant, including the singular curvature error.
Let R_half=(b²/4+A_*²/4)^(1/2) and
c_half=J_*/(2πR_half³)>0. The two real kernels are
(2πR_half³)^-1s^-3(1+O(s)); their imaginary parts are O(1).
Dividing their columns by the fixed g_* gives

 Re(B_±/g_*)=c_half/s+O(1),
 Im(B_±/g_*)=±c_half ω_*/2+O(s).                        (3.2)

To check the second estimate, the O(s^-2) kernel remainder is real:
its product with the leading g_* contributes only to the real
row after division. Its product with ±(s/2)g' contributes O(s).
The smooth imaginary kernel contributes O(s²); (2.3) contributes
O(s^5). The real Jacobian determinant is therefore

 det[Re(B_+/g_*),Re(B_-/g_*);
     Im(B_+/g_*),Im(B_-/g_*)]
       =-c_half² ω_*/s+O(1).                            (3.3)

It has absolute value ≥c/s, while the matrix norm is ≤C/s.
The explicit inverse of a 2-by-2 matrix proves (3.1).

For parameters τ,x define H(τ,x) by adding τ times the whole row
w and x_± times the whole rows p± to the complete initial H(ζ).
All three entries of every changed row are multiplied together.
The observation norm of each added row is O(s²), so on |τ|≤2,
|x|≤1 the columns stay O(s²) from H0 and (2.4) holds.
Equation (S3) is equivalent to

 x=-B_s^-1{τ α_wK_y_w(y_*)+
          q_C(y_*)[ρ(H(τ,x))^-1-ρ(H(0,0))^-1]}.          (3.4)

The far endpoint is uniformly separated, so the first term is O(s²).
The second is O(s²)(|τ|+|x|). Differentiating it with respect to x
costs at most Cs², since each changed full column has norm O(s²).
Thus (3.4) maps a ball |x|≤C_x s² into itself and has Lipschitz
constant ≤1/4 after one fixed increase of C_x and a reduction of s.
This works uniformly for τ in, for example, [-1/16,17/16].
It proves a unique x(τ), with x(0)=0 and |x(τ)|≤C_xs².
The finite-dimensional derivative in x is identity plus an operator
of norm ≤1/4. Differentiating (3.4) repeatedly proves smoothness
and finite bounds for every fixed τ derivative; in particular
|x'(τ)|≤Cs². Positivity 1+x_±≥1/2 follows for small s.

This is an actual real control calculation. It does not grant a
new complex feedback coefficient, move an endpoint or retune the
feedback direction. Equation (S3) holds identically, with all
load and radiation changes inside ρ.

For c=ρc0=x_c+iy_c, b=u_b+iv_b, set
X_c=[x_c,y_c], Y_c=[u_b-kGy_c,v_b+kGx_c],
Q_c=X_c(X_c^TX_c)^(-1/2), R_c=Y_c(X_c^TX_c)^(-1/2), and

 A=R_cQ_c^T+Q_cR_c^T-Q_c(Q_c^TR_c)Q_c^T.                (3.5)

The exact definition of ρ gives Im(c*b)+kc*Gc=0, so
X_c^TY_c is symmetric. Direct multiplication gives AX_c=Y_c
and hence (A-ikG)c=b. This is the accepted real symmetric
interpolation formula, now applied to the newly constructed path.
It retains the third equation and all cross terms even though c3=0.
Also ||A||≤3||Y_c||/ρ is uniformly finite. Smoothness and all fixed
derivative bounds follow from ρ≥3/4 and the polynomial formula.

## 4. The complete leading residual and its nonvanishing

Let D_s=s^-2 P_y_p0 r_p0^T. Smoothness of f,J,P away from the observer
and (2.3) imply D_s=D+O(s) in the full column Y_plus norm, where D
is defined in S. The far neighbor is only distance O(s/k) from p0
in source coordinates. Thus

 P_y_w r_w^T=P_y_p0 r_p0^T+O_Y_plus(s³).                 (4.1)

The near balances add O(s²) times rows of norm O(s²), hence O(s^4).
The fixed feedback contributes O(s^8). Using (2.2) and (2.3),

 H_τ=H0-(1-τ)s²D+O_Y_plus(s³),                          (4.2)

uniformly on [0,1]. The same estimate holds in the product with
the old collar norm and in the smooth full far-field norms used
for b and G. No estimate singles out only the first two columns.

Write N(H)=-Im(c0*b(H)), E(H)=||F(H)c0||².
At H0, N=kE0 and ρ=1. Differentiation gives precisely r_D in (S5).
Since E is bounded away from zero, the quotient has bounded second
derivative on the fixed column neighborhood. Taylor's formula in
(4.2) therefore gives

 ρ_τ=1-(1-τ)s²r_D+O(s³),
 Pg-ρ_τH_τc0=(1-τ)s²(Dc0+r_DPg)+O_Y_plus(s³).            (4.3)

The leading field cannot vanish. Indeed Dc0 is
J(θ_*+π)g(θ_*+π)P_y_bar with a nonzero coefficient.
Suppose L=0 in X. It vanishes on the open exterior annulus,
and analyticity of homogeneous Helmholtz solutions propagates
that equality throughout the connected G_C. On every open
source-free part of Γ, P_y_bar has zero trace whereas Pg has
trace g. Hence r_D g=0 on Γ\{y_bar}. If r_D≠0 this contradicts
nonzero analytic g. If r_D=0 it would give P_y_bar=0 in G_C,
which is impossible: its conormal on nearby source-free wall
points is K_y_bar, with the nonzero r^-3 leading term (1.2).
This proof uses neither a cancellation-blind lower bound nor
continuity of singular fields through the source point.
Put L_X=||L||_X>0.

Let C_R be a fixed bound for the remainder in (4.3). Choose the
initial n sufficiently large that C_R s≤L_X/64, as well as all
earlier source conditions. Then, before any physical transfer,

 sup_τ ||R_src(τ)-(1-τ)s²L||_X≤s²L_X/64.                (4.4)

The value of L_X depends only on the fixed initial housing, target,
and selected θ_*. It does not depend on n or h.

## 5. Uniform source zeros without a free feedback update

Write S_τ(x) for the sum excluding the unchanged feedback row and
β_τ=q_C+ρ_τS_τ. Equation (S3) states exactly

 B_τ:=β_τ(y_*)=ρ_τ C_s=-ρ_τζ/(2πe³).                    (5.1)

Therefore |B_τ|~s^-1 and the normalized singular coefficient
ρ_τζ/B_τ=-2πe³ is real and independent of τ.
The far-row change in dS at y_* is O(s²).
The near changes in dS are O(s²)s^-2=O(1).
The change in ρ is O(s²). Equations (2.8)–(2.10) now give

 Im(dβ_τ/B_τ)(y_*)=χ_latω_*dθ+O(s log(2/s)),
 ||β_τ||_Cj≤C_j s^(-1-j), 0≤j≤3.                        (5.2)

For example, the O(1) near change in dS divided by |B_τ|~s^-1
is O(s); the bounded real scalar change of ρ cannot introduce
an uncontrolled phase. The value at the center is already fixed
by (5.1), so there is no unbalanced imaginary constant divided by e.

Let a_τ=|Im(dβ_τ/B_τ)(y_*)| in the physical surface metric.
It lies between fixed positive constants. Choose an oriented
orthonormal frame at y_* whose first vector is the direction of
this covector, and let X_e,τ(z) be its surface exponential chart
at scale e. This frame is smooth in τ. On fixed disks about
z_±=(0,±1), use

 F_τ(z)=(Re(q_src,τ/B_τ), e^-1Im(q_src,τ/B_τ))∘X_e,τ.

Taylor's formula for β_τ, (5.1), and the COMPLETE kernel (1.2)–(1.3)
give

 ||F_τ-(1-|z|^-3,a_τz1)||_C1≤C s.                       (5.3)

For clarity the potentially largest imaginary Taylor error is
e||β_τ||_C2/|B_τ|≤Ce s^-2=O(s); the real curvature error is O(e).
It is not divided by e because its coefficient is real by (5.1).
The smooth imaginary radiation term contributes O(e²).
These estimates include all angular and source derivatives needed
for C1 on these fixed z disks.

The model Jacobians at z_± have rows 3z_±^T and (a_τ,0).
Their smallest singular values are uniformly bounded below.
Choose fixed small doubled disks on which the variation of these
model Jacobians, after multiplication by their inverses, is <1/16.
Choose s so the C1 error in (5.3) has inverse-weighted norm below
min(1/16,r0/16). On each disk the Newton map with the center model
Jacobian is a strict contraction and maps the disk into itself.
There is one zero z_τ,± in each, smooth in τ, with the model's
opposite Jacobian signs. This is the parameter-uniform version
of the explicit contraction used in accepted 0344 §5.

At the positive-index zero let
L_τ=D_z(q_src,τ∘X_e,τ)(z_τ,-), λ_τ=σ_min(L_τ).
Undoing the output scalings in (5.3) shows
λ_τ~|B_τ|e~s² and ||L_τ||~|B_τ|~s^-1.
Second z derivatives of q_src,τ are bounded by C/s on the
fixed zero disks: the feedback term contributes C|B_τ|;
the background contributes C e²s^-3, which is smaller.
Set Ψ_τ(t)=X_e,τ(z_τ,-+λ_τL_τ^-1t).
The matrix λ_τL_τ^-1 has norm one, so its composed derivative
varies by at most (C/s)|t|. Taking r_s=κs³ with κ small gives
(S7) uniformly.

This calculation also gives physical chart singular values between
cs^6/k and Cs³/k. The image of its radius-r_s disk has diameter
≤Cs^6/k and contains a geodesic disk of radius cs^9/k.
The chart centers can move over the larger fixed e-sized zero
disks; these entire disks have distance ≥c e from y_* and ≥cs/k
from all other endpoints. They are declared before h.

Integration of (S7) gives
|q_src,τ(Ψ_τ(t))-λ_τ(t1+it2)|≤λ_τ|t|/32.
On r_s/2≤|t|≤r_s this yields a positive lower bound and positive
angular phase derivative. The quantitative physical transfer and
the complete actual-chart version are in §7.

## 6. One physical radius corridor and uniform same-root transfer

All rows and endpoints have now been chosen once. Fix the finite
disjoint routes of accepted be009 §3/0344 §6, straight and normal
near both ends, with inner directions ξ_p=r_p/|r_p| and route lengths
ℓ_p in dimensionless coordinates. All positive strength changes
leave ξ_p and the outer endpoints unchanged, so these SAME routes
serve the whole path. Fix the protected six-control patch once.
Let γ>0 be the complete entrance/exit cell constant from the accepted
proof and set β_p(0)=μ^-1 log(|r_p|/
[γ sqrt(3/(4π))ℓ_p³]).
Then (S8) has limiting row σ_p r_p. Its positivity follows from
h max|β_p|≤1/2. At the feedback row σ=1 and its original β is fixed.

It is useful to work on an independent box somewhat larger than the
path. Allow σ_w in [1/2,5/2], σ_± in [1/2,3/2], and the other
existing strengths in [1-ε_b,1+ε_b], with 0<ε_b<1/2 chosen so that
their total additional column norm is below one eighth of the
fixed neighborhood in (2.4). The three exceptional rows have total
column norm O(s²), so for the already small s the whole box retains
G≥g_K I for some g_K>0. Shrink ε_b if necessary. The feedback can
also be included in this latter interval for the box, although its
strength along our path is exactly one. All directions stay fixed.
Let K_β be the compact logarithmic image of these intervals.
Let K_A={A real symmetric:||A||≤A_max}, where A_max exceeds by one
the explicit uniform bound from (3.5). These boxes are chosen before
h. They are not defined by successful residual reduction.

The actual rounded domain is precisely the be009 formula

 Dhat_(h,β)={F_(h,β)>0},
 F_(h,β)=m_(h²/100)(G_in,G_C,G_1(β),...,G_m(β)),          (6.1)

in dimensionless coordinates, with
G_p=(dist(z,γ_p)²-r_p(h,β)²)/(2r_p(h,β))
in the fixed tube neighborhood, and the accepted fixed extensions.
Here m_ε is the specified smooth convolution of min. The actual
material is T_u(k^-1 Dhat_(h,β)), with the original six-control
ambient map T_u. Formula (6.1) includes the changing mouths and
all rounded junctions. There is no use of an interior-core or a
fixed-lip transmission formula.

We give the uniformity argument instead of differentiating a C0
limit. In the accepted complementary-inverse proof, all geometric
limits are the same cavity K0 plus exterior G_C as h tends to zero.
For any sequence h_l→0, β_l∈K_β, take a convergent subsequence of β_l.
All radii divided by h_l lie in fixed positive bounded intervals,
all limiting arcs and control supports are fixed, and the relative
rounding width tends to zero. The weak-limit and compact-energy
contradiction in be009 §4 therefore applies to this sequence.
It gives one uniform complementary inverse bound M_W and one
complex u ball for all β∈K_β. In particular,

 ||w_j-φ_j||_H1≤C(h^(3/2)+|u|), ||Z(h,β,0)||≤Ch³,
 D_u Re Z(h,β,0)→L                                    (6.2)

uniformly in β, where L is the SAME invertible six-quadratic
Gram from be009 (4.4). Second u derivatives are uniformly bounded.
For a bounded A∈K_A the root contraction thus has the same ball
|u|≤C_Ah³ and contraction constant ≤1/2, uniformly in (β,A).
It gives the unique root in that ball

 Re Z(h,β,u_h(β,A))=t_h² A,  t_h=h³exp(-μ/h).             (6.3)

At a fixed positive h the boundary (6.1) is a smooth finite
parameter family. Local ambient pullbacks put its complete weak
problems on fixed spaces. The nonzero wall gradient and implicit
function theorem give these pullbacks directly; §8 supplies their
costs and a choice preserving K0 as a set. Differentiating the
bounded-inverse weak equations gives smooth dependence on parameters.
Their scalar moment constraints are pulled back as well. On the
fixed set K0 their transformed densities are smooth functions of
parameters with all finite spatial derivatives; zero extension
outside the same K0 introduces no moving characteristic function.
The physical moments have the fixed right inverse given by the
three φ_j. Their pulled-back finite Gram is invertible locally,
so no moment derivative is discarded.
The unique root (6.3) therefore is smooth at fixed h.
This statement uses ordinary fixed-h smoothness, not normalized
C1 convergence in β. Local roots agree on overlaps by their
uniqueness in the same ball, so the path never switches roots.

The accepted receiver and transmission proof §§6–7 is uniform on
compact β boxes. More explicitly, its positive deficit in the
weight μ/h-C_* can be chosen using max_Kβ |β|, its fixed route
curvatures and the same straight end lengths. The shared receiver
coercivity contradiction has the same limiting complete exterior
problem. Both cell blowups have bounded positive radius ratios,
and the uniqueness argument identifies every subsequential limit
even for varying β. This is the explicit compact-β C0 assertion
in be009 §7. The holomorphic u estimate is uniform on |u|≤ch²;
its use at (6.3) still costs only C h t_h in trace L1.
Thus at the SAME roots, uniformly on K_β×K_A,

 μ_h,j=t_h^-1 Tr_Γ(w_h,j^phys)dS,
 max_j||μ_h,j||_TV≤M_TV,
 e_mass(h):=sup_(β,A)max_jΣ_p
   |μ_h,j(aperture p)-σ_p r_pj|→0,
 d_ap(h)≤C_m h/k.                                       (6.4)

The full complementary trace has norm ≤C_bg h³.
All constants here are for the now frozen finite design and box.
No rate uniform in n is asserted.

The linked actual identities are exactly

 Z=Re Z-ikG_h, G_h=F_h*F_h,
 b_h=4πF_h(-d), Zα_h=b_h,
 U_D=w_h^phys α_h+v_h^phys.                              (6.5)

The full lift volume forcings cancel the complementary forcing,
as in accepted be009 §5. Let H(β) denote the limiting source
columns, G(β)=H(β)^∞*H(β)^∞ and b(β)=4πH(β)^∞(-d).
The limiting coefficient on the box is
c(β,A)=(A-ikG(β))^-1 b(β); it need not have third coordinate zero.
On the constructed path it equals ρ_τc0 by (3.5).
Put C_c=sup_K |c|<∞, H_K=sup_K||H|| and

 e_H^+(h)=sqrt(3)[K_0^+e_mass(h)+K_1^+d_ap(h)M_TV],
 Δ_b(h)=sup_K||t_h^-1b_h-b||,
 Δ_G(h)=sup_K||t_h^-2G_h-G||,
 e_c(h)=2(Δ_b+kΔ_G C_c)/(kg_K).                          (6.6)

The first estimate controls the full normalized lift columns by
the exact exterior Poisson formula and (1.6). The full far-field
convergence, including its C0 norm, controls Δ_b and Δ_G, with
Δ_G≤(2sup||F||+δ_F)δ_F. Hence all three moduli tend to zero.
For Δ_G≤g_K/2, taking imaginary energy in the exact normalized
matrix equation gives ||t_hα_h-c||≤e_c(h).
In particular the actual third coefficient is retained.

Define the COMPLETE model-error bound

 E_plus(h)=C_bg K_0^+h³+e_H^+(h)C_c+
                         (H_K+e_H^+(h))e_c(h)→0.        (6.7)

It follows on the whole box that
||U_D-[V+H(β)c(β,A)]||_Y_plus≤E_plus(h).
This is a uniform C0 finite-path transfer. For anchored increments
its bound is 2E_plus(h). It is never differentiated.

## 7. The one positive scale, net decreases and actual chart costs

On the union T of slightly enlarged source zero disks from §5,
choose fixed source caps T_src containing all mouths for small h
and disjoint from T. Their separation is positive after n and e
are fixed. On this product define

 K_T,j,0=sup_(y∈T_src)||K_y||_Cj(T),
 K_T,j,1=sup_(y∈T_src)||D_yK_y||_Cj(T).                  (7.1)

They are finite for every fixed j by the complete off-diagonal
kernel; their e dependence is retained. On the path, put γ_h=t_hα_h
and ν_h=Σ_(j=1)^3γ_h,j μ_h,j+ν_bg,h. Let

 M_ν=sqrt(3)sup|γ_h|M_TV+C_bg h³,
 e_ν=sqrt(3)sup|γ_h|e_mass+
                         e_c sup_τΣ_p|σ_p r_p|+C_bg h³.

All suprema are on the actual root path. They include background
and the actual third coefficient. The exact representation on G_C
and its exposed wall is

 U_D=V+Pν_h,
 ||q_h,τ-q_src,τ||_Cj(T)
       ≤K_T,j,0 e_ν+K_T,j,1 d_ap M_ν=:E_q,j(h)→0.        (7.2)

This is concentration with bounded total variation, not
total-variation convergence to a Dirac measure.
In particular, crude bounds K_T,1,0≤Ce^-4 and
K_T,1,1≤Ce^-5 recover the conservative R19 demands, but here
all finite source constants have already been fixed.

Let λ_min=min_τ λ_τ≥c s² and let C_Ψ be the largest C1
composition bound of the source charts on the fixed compact path.
The explicit final h conditions are

 h<h_geo,  h max_Kβ|β|≤1/2,  Δ_G(h)≤g_K/2,
 E_plus(h)≤s²L_X/64,
 C_Ψ E_q,1(h)≤λ_min r_s/64,
 E_q,2(h)≤1,                                            (7.3)

plus the scaled-zero condition
C_X E_q,1(h)/[min_τ|B_τ| min(1,e)]
<min(j_*r0/32,j_*/32), where j_*>0 is the uniform model
Jacobian margin in §5. Require all mouths and their rounding
to stay in T_src, including the feedback mouth of diameter <e/8.
These are finitely many eventual inequalities: each error tends
to zero uniformly, the source margins are fixed positive numbers,
and the geometric inequalities hold for all sufficiently small h.
Their intersection contains (0,h_0) for some h_0>0. Keep this
interval for the single initial selection of h_* together with
the independently positive floor reserve in §9. No physical
update or scale selection is made between these two calculations.

Combining (4.4) and (6.7) proves (S9). In particular, with
M=s²L_X,

 e_0≥31M/32, e_(3/4)≤9M/32,
 e_(3/4)≥7M/32, e_(15/16)≤3M/32.                         (7.4)

The two claimed ratios follow. The maximum along [0,1] is
≤33M/32≤(33/31)e_0. There is no source padding or reset.
The same full physical U_D,τ and U_B occur on both sides.

On source charts (7.2)–(7.3) and (S7) give

 q_h,τ∘Ψ_τ=λ_τ(t1+it2)+E_h,τ,
 ||E_h,τ||_C0≤λ_τ r_s/16,
 ||D E_h,τ||_C0≤λ_τ/16.                                 (7.5)

The map t↦-E_h,τ(t)/λ_τ is a strict contraction on |t|≤r_s/4.
The full map is injective on |t|≤r_s by integration of its
derivative along line segments, and its derivative has smallest
singular value ≥15λ_τ/16. Thus it has exactly one actual zero
there, of positive index. On every circle r_s/2≤|t|≤r_s,

 |q_h,τ|≥λ_τ r_s/4,  ∂angle arg q_h,τ≥1/2.               (7.6)

For the phase inequality, |E|≤λr'/8 and
|∂angle E|≤λr'/16; the numerator
Im(conjugate(q)∂angle q) is at least
(1-1/8-1/16-1/128)λ²r'² and the denominator at most
(1+1/8)²λ²r'². The ratio exceeds 1/2. The radial homotopy
to λ(t1+it2) has no zero on the circle, so winding is +1.
The opposite disk is treated with its opposite orientation.

If actual q-centered coordinates are required, center at the
actual zero, normalize its actual derivative and reduce the
parameter radius by a common factor. The C2 bound in (7.3)
and the source C2 bound give one common derivative-variation
radius. The inverse function estimates use
||(Dq_h,τ)^-1||≤C/λ_min in these coordinates, and repeated
differentiation of q∘q^-1=identity gives every finite inverse
derivative bound. These use the NEW actual q, not q_src or q_C.

All chart centers stay inside the preassigned e-sized protected
neighborhoods T. A moving chart is paid, rather than assumed to
fit the initial tiny annulus. Its physical parameterization,
area density and inverse have positive uniform bounds on this
compact path. If a later real profile is transported between two
such charts, writing their area densities as J_0 and J_τ,
the formula r_τ(Ψ_τ(t))=r_0(Ψ_0(t))J_0(t)/J_τ(t)
preserves its physical-area integral exactly. Derivatives of this
formula are bounded by the same chart and reciprocal-area
constants. This supplies transport and mean bookkeeping only;
it does not supply a new residual target price.

## 8. Finite complete geometry, inverse and regraph ledger

The following bounds are for the one frozen n,h_* and compact
parameter corridor. They do not assert cheapness as n increases,
summability over infinitely many steps, or a uniformly small
global C^j graph.

First, the geometric proof in accepted be009 §9 is uniform on K_β.
In a normal wall/tube corner only two defining functions in (6.1)
are active; their gradients have an angle bounded away from
opposition. The derivatives of the smoothed min are nonnegative
and sum to one, so its zero-level gradient is bounded below by a
fixed c_∇>0. On single pieces the same bound follows directly.
For small h, all radii are between ℓ_min h/2 and 3ℓ_max h/2;
all unused route clearances have a fixed positive lower bound.
At a corner rescale by h². The smoothed graph has uniformly
bounded second derivatives and nonzero gradient. Nonlocal
pieces have distance ≥c_m h; the only closer encounters are
these specified corner charts. Their local normal injectivity
and that nonlocal separation give reach ≥c_m h²/k.
The six-control map has C2 displacement O(h³) on its fixed
protected support, so it preserves this estimate after reducing
c_m. The complete topology is the same torus/cavity-sphere
wall with m joining annuli; all mouth radii stay positive.
Its wall, material and own fluid remain connected. The material
remains in C, hence its gap to ∂B is at least δ.

Here are explicit ways to bound the actual ambient maps without
assuming that their C1 difference is small at every rounded lip.
Along the radius path in dimensionless variables let F=F_(h,β(τ)).
In a fixed thin band about its zero level take a smooth cutoff
which is one on a smaller band, and set

 V_rad,τ=-cutoff ·(∂τF)∇F/|∇F|².                        (8.1)

Extend it by zero with cutoffs in the fixed finite corner/tube
neighborhoods. The denominator is bounded below there.
Near an inner mouth we choose an equivalent velocity preserving
K0 as a set, which is useful for the fixed moment constraints.
In that corner (G_in,G_p) are independent coordinates. Choose
the smooth dual vector X with dG_in(X)=0, dG_p(X)=1 and set
V=-∂τG_p X. Only these two defining functions are active there,
so V(F)=-∂τF. The field is tangent to G_in=0 and extends into
K0 tangentially near its boundary, with a radial cutoff further
inside. Where the mouth functions are inactive the field can
be zero. Patch this velocity with (8.1) on overlaps where both
satisfy the wall equation, using a partition of unity; keep the
tangent choice on G_in=0. The resulting flow preserves K0 as
a set. The independence bounds for the two gradients pay the
dual-vector derivatives, with the same estimates below.
The flow preserves the equation F=0, because
∂τF+∇F.V_rad=0 on the wall. Its compact support is inside
|x|<44/k, and it is the identity near B.
For fixed j≥0 direct differentiation gives bounds

 v_j(h):=sup_τ||V_rad,τ||_Cj
       ≤C_j h^(2-2j) sup_τ|β'(τ)|                       (8.2)

in dimensionless variables, with fixed k conversion factors in
physical coordinates. Indeed ∂τr_p=ℓ_p h²β'_p;
near an active tube wall ∂rG_p=-(1+dist²/r_p²)/2 is bounded.
Each additional derivative of the rounding or a cutoff on its
h² band costs at most a fixed h^-2. Derivatives of the tube
functions cost at most h^-1 per order and are absorbed by this
larger bound. Differentiating 1/|∇F|² is paid by c_∇ and the same
finite product rule. No normalized transmission derivative is
being estimated in (8.2).

For the ambient flow Φ_rad,τ, let B_j bound its jth derivative
uniformly in space and τ. B_0 is bounded by the total integral
of v_0 plus the fixed support diameter. One may take
B_1=exp(∫v_1). For j≥2 the differentiated flow equation gives

 B_j≤exp(∫v_1)∫ Σ_(π partition of {1,...,j}, |π|≥2)
        v_|π| Π_(Q∈π) B_|Q|.                           (8.3)

The B_l on the right have l<j, so this is a finite recursive
bound. For the inverse flow reverse time and apply the identical
recursion. The cumulative C^j displacement/velocity cost is
bounded by the same composition polynomials times ∫v_l.
There is no assertion that (8.2) is small for large j.

Compose this flow with T_u_h(τ) and T_u_h(0)^-1. These are the
actual complete ambient maps from D_0 to D_τ. Spatial derivatives
of T_u through order j are bounded by a fixed polynomial in
1+|u| and the fixed cutoff/profile C^(j+1) norms; their inverse
derivatives are obtained by differentiating T_u^-1∘T_u=identity,
with ||DT_u^-1||≤2. The small |u|≤C_Ah³ was already established.
To include path length, not just endpoint cost, the derivatives
u_h^(r)(τ) have the following noncircular finite recipe.
Pull back the actual weak operator and its three moments by the
already constructed radius charts. Their coefficient derivatives
and moment derivatives are explicit finite products of (8.1)–(8.3),
the fixed moment functions and Jacobians. Let E_r(h) bound their
parameter derivatives through order r on the compact box.
These E_r are finite bounds on known coefficient functions, not
unknown inverse estimates.

The uniform complementary inverse M_W implies the differentiated
inverse formula

 ||(B_W^-1)^(r)||≤M_W
       Σ_(a=1)^r binom(r,a) E_a(h)
                         ||(B_W^-1)^(r-a)||,            (8.4)

with initial value M_W. If moment coordinates vary, use their
finite moment Gram inverse first, whose derivatives satisfy this
same identity. It supplies the corresponding bounds on lifts and
on all partial derivatives F_ab(h) of
F_root(τ,u)=Re Z(h,β(τ),u)-t_h²A_τ. The inverse of its u derivative
is at most J_L=2||L^-1|| after decreasing h.
Implicit differentiation then bounds U_r=sup|u_h^(r)| by

 U_r≤J_L Σ r! F_(a,|b|)(h)/
                    [a! Π_j b_j!(j!)^b_j] Π_j U_j^b_j,  (8.5)

where a+Σ_(j=1)^(r-1)j b_j=r and the sum omits the single
highest derivative term already moved to the left. For r=1
the sum is simply F_10. Thus (8.5), starting at U_0=C_Ah³,
is a finite recursion; all mixed derivatives are retained.
In particular ∫|u_h'| is paid. Together (8.2)–(8.5) and the
ordinary composition rule bound all fixed C^j costs for the
complete ambient maps, their inverses and the whole path.

The exact full weak inverse is also paid, rather than replaced
by its three-dimensional Gram. Decompose a complete pulled-back
zero-wall space into the three lifts and W. The W block has
inverse norm M_W, all lift and moment maps have bounded H1 norms
at this fixed design, and
||Z^-1||≤2/(kg_K t_h²) by (6.5)–(6.6).
Solving these two blocks gives

 ||B_full^-1||_(H1-dual→H1)
             ≤C_m(1+2/(kg_K t_h²))=:M_full(h)<∞.         (8.6)

This estimates the full complement, receiver and retained
resonances. It is not a favorable h-uniform forward estimate.
At each higher fixed wall order, flatten the complete finite
atlas obtained above, apply the localized H2 estimate with
cutoffs, differentiate tangentially and solve the equation
for the highest normal derivative. If E_wall,r(h) denotes
the explicit coefficient/chart bound from (6.1),(8.2)–(8.3),
this gives recursively

 K_(r+1)(h)≤C_r(E_wall,r+2(h))
             [K_r(h)+M_full(h)],                        (8.7)

after increasing a finite polynomial C_r for the cutoff/product
terms. Start at the weak H1 bound (8.6).
These finite-order estimates cover the actual whole field,
normal trace and their parameter derivatives; they do not
claim a global Gevrey bound for the rounded C∞ wall.
On the exposed patch the sharper source bounds (7.1)–(7.2)
give directly
||q_h||_Cj(T)≤||q_C||_Cj(T)+K_T,j,0 M_ν.

For regraphing, set r_re=c_m h²/(8k), below the complete reach.
The actual velocity has finite C1 norm by (8.2)–(8.5).
Partition [0,1] into finitely many subintervals so that the
integrated C1 displacement on each is less than a fixed small
constant and its C0 displacement is <r_re/4. The nearest-normal
projection to the starting complete wall on each subinterval
has nonsingular derivative. Its inverse derivatives satisfy the
same inverse/composition recursion used above. This supplies
finite graph heights, graph derivatives and coordinate changes
at every fixed order, without forcing the entire corridor into
one tiny initial graph ball.

Actual q chart inverse derivatives and area reciprocals are
paid similarly. The identity Dq^-1=(Dq)^-1 starts with the
positive bound in (7.5); higher derivatives are finite sums
of lower inverse derivatives and D^jq, solved by that same
inverse matrix. The area density is positive and its reciprocal
derivatives follow by differentiating J·J^-1=1. The exposed
support remains in the declared T, and B is unchanged on this
path, so its actual field, conormal and inverse bounds are its
fixed complete ones. These are all finite, explicitly defined
recursive constants for this same physical instance.

## 9. Full-X separating functional and the exact limited obstruction

This section concerns the complete independent parameter box of §6,
not only the original three-column image and not only the three
strengths varied in our path. Let e_p be the observation in X of
the point Poisson field P_y_p, for every endpoint in the final list.
These m complex vectors are independent. If Σa_pP_y_p vanished
in X, it would vanish in connected G_C by its annulus equality.
Its conormal near y_p, away from the other endpoints, would be
a_p K_y_p plus a smooth function. The singular term in (1.2)
forces a_p=0, one p at a time.

Also Pg does not belong to their complex span. Otherwise equality
on the observer, and then throughout G_C, would give g=0 on
every wall patch avoiding the endpoints, since the point columns
have zero trace there. This contradicts nonzero analytic g.

With inner product conjugate-linear in the first entry, form the
positive definite matrix K_pq=〈e_p,e_q〉_X and vector
b_p=〈e_p,Pg〉_X. All integrals include the full H² annulus and
the full complex FF4 H² sphere term. Put

 a=K^-1b, r_perp=Pg-Σ_p a_p e_p,
 d_n²=||Pg||_X²-b*K^-1b>0.                              (9.1)

The complex span is the same real space as the span of e_p and
ie_p. Its orthogonal projection is the sum in (9.1).
The real functional ℓ_n(v)=Re〈r_perp,v〉_X/d_n has norm one,
annihilates EVERY point column in both phases, and gives
ℓ_n(Pg)=d_n. Thus for every complete limiting response on the box,
irrespective of A, c, positive strengths or their coupling,

 ℓ_n(Pg-Hc)=d_n.                                        (9.2)

Use the uniform physical bound E_plus(h) from (6.7). Add the one
eventual initial requirement E_plus(h)≤d_n/4 to (7.3).
Since n is already fixed and d_n>0 this is compatible with all
earlier inequalities. Now select the first dyadic h_*=2^-N,
N a positive integer, satisfying all those inequalities and
the complete native finite-design small-h thresholds.
Such an N exists since all inequalities hold eventually.
This is the only physical scale selection, before the first
update. Freeze h_*, all routes and the channel count for the
entire path. Then for EVERY actual state on the box,

 ℓ_n(U_B-U_D)≥d_n-E_plus(h_*)≥3d_n/4.                    (9.3)

All physical errors, including background and the third mode,
are charged in this inequality. If a current state has e<3d_n/2,
no target state in this box can have norm ≤e/2.
This proves the threshold asserted in S.

It does NOT show d_n-E_plus>e_0/2 or >e_(3/4)/2.
Indeed (7.4) explicitly constructs decreases from both those
states. A nonzero finite-dimensional floor is not promoted to
an obstruction of the first H instance. Nothing in this argument
applies after moving the source endpoints, changing the housing
or permitting a new ordinary full-wall response outside this
box with an unboundedly different model error.

## 10. Reentry audit and the first remaining arrow

There are now three distinct statements.

1. The source and physical path in §§1–8 is explicit and pays its
own actual first decrease, positive geometry, original plane,
full inverse, all fixed C^j path costs, new actual q charts,
phase and physical-area transport. In addition, a second
actual decrease is paid at the first endpoint on the same
finite design and h. This is stronger than a single isolated
deleted-row calculation or arbitrary infinitesimal descent.

2. One can predeclare geometric/operator bounds using the larger
box in §6 and the recursions of §8. The constructed endpoints
satisfy those bounds with positive slack, including their new
actual fields and conormals. A small full-wall C6 neighborhood
at each of finitely many compact path pieces has the same
finite inverse and C1 chart properties: use the fixed-domain
Neumann identity for the weak operator and the C1 actual
conormal continuity of accepted 9c6765dbbdd8695f. This permits
ordinary inner AND outer motions locally. The allowed smooth
walls need not be globally Gevrey. This is a geometry/operator
neighborhood, not an H target-price theorem on that neighborhood.

3. The proof does not give an independently defined full H class
whose NEXT target/control hypotheses, including a further
same-class update, are verified at the first new state.
Defining a class as this path's selected successful points
would fail the task's noncircular requirement. Defining it
as the fixed-endpoint box and asserting permanent reuse
would conflict with (9.3) once residuals approached its
positive floor. Merely adding ordinary whole-wall motions
to its definition supplies no target-specific estimate for
those newly allowed states.

The direct attempt to infer the missing third statement from
the first two was tested in two ways. First, continue the same
τ schedule: the estimate (4.3) has a fixed O(s³) remainder,
so its relative certificate deteriorates as 1-τ shrinks.
The second step above is valid by the chosen constants, but
this argument gives no uniform unlimited recursion at this n.
Second, allow every A and every endpoint column in the finite
span: the explicitly physical-error-paid functional (9.3)
still gives a floor. This second test rules out a proposed
unlimited selfmap of this restricted corridor with uniform
half-descent; it does not rule out a first genuine reentry
or a continuation using full-wall geometry.

The first unpaid arrow is therefore not finite-source
feasibility or an automatically impossible first decrease.
It is a noncircular actual next-target condition, with its
affordable full-wall control and new-state budgets, which
is both satisfied at this specific endpoint and appropriate
for a reusable H input class. This manuscript leaves that
interface open and does not attach it as a new hypothesis
to a theorem called H.

No equality of complete far fields, second exact zero wall,
summable infinite deformation, uniform endless iteration,
or distinct exact limiting CB pair follows. All new
mathematics remains AUTHOR until the main agent selects
and independently gates a complete consumer.


---

# Artifact: RESULT.md

# Result: a finite physical descent candidate; H remains open

AUTHOR_RESEARCH, not a fact. No native gate was run.

The complete candidate S/P gives a concrete mechanism in the requested
existing-channel family. One surviving far neighbor absorbs part of the
missing row. Two existing near-chart channels balance the full complex
background using positive scalar multipliers of their whole real rows.
The feedback row, all endpoints, all directions and the channel count
stay fixed during the path. The full A/G/b system is recomputed, and
the same six physical cavity controls implement that A.

The new signed calculation is

 R_src(τ)=(1-τ)s²L+O_Y_plus(s³),  L≠0.

It includes passive rescaling, rather than treating the removed atom
alone as the original defect. The actual periodic rule has O(s^4)
raw error. The extra antipodal nonvanishing condition is proved
available at initial selection, before any H instance was qualified.
The two near strengths are O(s²) from one; their exterior contribution
is O(s^4). Their exact two-real balance preserves the normalized
feedback equation without changing the feedback row.

The candidate then uses the literal rounded radius family. The
compact-β C0 cell transfer and complete six-root argument are made
uniform on an independent finite parameter box. This pays one initial
positive h_* after the finite source path is fixed; h_* is unchanged
throughout. Moving mouth rims and rounding are included, and C0
convergence is never differentiated.

At that same physical scale, the claimed bounds are

 e_(3/4)≤(9/31)e_0<e_0/2,
 e_(15/16)≤(3/7)e_(3/4)<e_(3/4)/2.

The full path has e_τ≤(33/31)e_0. These are complete master-X
residuals of the original plane, not a prepared residual. Actual
exposed q zeros/annuli, topology, positive radii, gap, full inverse,
moving charts, physical area and every fixed C^j path/regraph cost
are included in the proof. No favorable cross-design or infinite
cost claim is made.

This is not advertised as H. An independently specified full-wall
input class with the actual next-target/price and same-class update
conditions has not been established. Two paid decreases show that
the first endpoint does not immediately exhaust this particular
path, but are not a reusable closure theorem.

The concrete restricted obstruction is stronger than merely saying
"the span is finite." For ALL existing point-Poisson columns the
proof defines a norm-one full-X real functional with
ℓ(Pg)=d_n>0 and ℓ(P_y_p)=ℓ(iP_y_p)=0. The complete physical model
error is paid below d_n/4 on the whole parameter box. Thus every
actual state in that box has residual at least 3d_n/4, and a
half-step there is impossible from e<3d_n/2. This does not rule out
the first decrease or first reentry, nor does it apply to unrestricted
whole-wall motion.

Route worth continuing: yes, with this finite physical mechanism as
a concrete endpoint for the next-target investigation. The recommended
next action is a whole-object independent reading coordinated by main,
especially P §§3–8. If the candidate is retained, the research task
should concern a noncircular new-state criterion allowing required
ordinary inner/outer motion. It should not claim indefinite
redistribution inside the fixed-endpoint box.

No fact graph node, original equal-FF4 pair, new incident source,
extra actor, mathematical computation, external publication, protected
Goal action, or frozen-file change occurred.


---

# Artifact: SELF_AUDIT.md

# Self-audit and exact limits

Status: author self-audit only. It is not independent acceptance.
Current TASK reserves the sole whole-consumer gate for main; no
fact_submit was called.

## Claim audit

- The actual source is the accepted g from the sole original plane.
  The proof selects a point in its nonconstant-phase open set while
  avoiding the shifted zero set. It does not infer antipodal
  nonvanishing from g(θ_*)≠0.
- The positive periodic rule is unchanged. O(s^4) follows from a
  four-derivative Banach-valued Fourier argument on the actual fixed
  kernel. It is not an imported exponential quadrature assertion.
- The lower bound is on the entire leading residual L, including
  Dρ[D]Pg. Its nonvanishing is proved by the actual source-free
  trace and point-kernel singularity; separate upper bounds are
  not combined into a lower bound.
- The two balancing controls multiply complete three-component
  real rows. Their 2-by-2 determinant is computed using the real
  singular kernel and smooth imaginary kernel. The O(s^-2)
  curvature error is not falsely treated as complex-singular.
- The feedback row is selected once. The exact later compensation
  is achieved by two other physical strength variables. No
  endpoint/direction movement or free two-real feedback solve is
  hidden in the path.
- The full A is the real symmetric interpolation of the current
  H,G,b and ρc0. All six entries use the same six root variables.
  The third limiting coefficient is zero, but the third equation,
  all cross terms and the actual finite-h third coefficient remain.
- Actual physical columns and the complementary field use the
  same outgoing root. The complete volume forcings cancel in the
  total field, as in the accepted construction.
- The new physical family is the literal full-radius family.
  Its mouth rims and all rounded corners move. The proof supplies
  their ambient velocity and fixed-order bounds; it does not cite
  the unavailable fixed-mouth advice or the old two-end C1 author
  result as a theorem.
- Compact-β C0 transfer is used only for a compact path and one
  initial h choice. Fixed-h parameter smoothness follows separately
  from ambient pullbacks and the root inverse. No derivative of
  the C0 convergence modulus is taken.
- The radius pullback is chosen to preserve K0 as a set, so the
  moment densities are differentiated on a fixed domain. All
  moment-coordinate derivatives are included in the finite
  inverse/implicit recursions.
- Source charts may move inside predeclared larger exposed disks.
  The proof pays uniform NEW actual q zeros, inverses, area
  factors and phase annuli, instead of comparing an O(s²) change
  directly with the old s^5 reserve on its initial tiny chart.
- The master X and Y_plus are instantiated using spatial and
  angular kernel derivatives. The old collar norm is not renamed.
- Every choice precedes the single dyadic h_* selection. The
  optional floor reserve is included in that initial selection,
  not paid by reducing h after an update.

## Quantifier audit

The statement is existence of one finite design and positive h_*
supporting the displayed compact physical path and two specified
net decreases. It does not start at an already qualified h and
replace it. Constants can depend on that finite design, its routes,
the control patch and h_*. All fixed C^j costs are finite recursive
expressions; they are not asserted small or summable.

The full-X floor is proved for a predeclared compact strength/A box
with fixed endpoints, after its actual model error is charged.
Its positive value is not shown to exceed either initial half-target.
There is no first-H impossibility claim.

## Unproved H obligation

A geometric/operator neighborhood can be declared before the
update and does contain the actual new state with positive margins.
That alone does not supply an H target/control criterion on that
class. The two explicit decreases do not prove all further outputs
remain in a reusable full-wall input class. This is the first
remaining interface, not an assumption of a theorem called H.

The finite-endpoint floor tests and excludes an unlimited selfmap
restricted to that corridor with the same small uniform model
error. It does not exclude a different continuation involving
ordinary inner/outer motions, changing endpoints, or a different
paid source representation.

## Review priorities

The whole object should be read, particularly the near-row
determinant and exact balance (P §3), full passive expansion and
nonvanishing (P §4), uniform actual-root transfer (P §6), simultaneous
actual q/residual inequalities (P §7), and complete moving-mouth,
moment and fixed-order cost recursions (P §8). The floor in §9
does not substitute for reviewing those positive claims.

No computational evidence, external black-box theorem, independent
correctness claim or new accepted dependency is used.


---

# Artifact: SOURCE_READINGS.md

# Reading, source scope and preservation

execution_backend: PHAROS. Continuation R22. AUTHOR_RESEARCH.

## Steering read

- Current TASK.md, including its bounded existing-channel probe,
  one-worker restriction, no autonomous gate, initial-h quantifier
  and required report/artifact delivery.
- Current activation paragraphs in expert_guidance/GUIDANCE.md.
  Historical paragraphs were consulted for scope; no claim of a
  new full historical audit is made.
- Complete pinned PHAROS_LONG_TERM_TASK.md, using its main body
  and final sections 6–9; the full current INTERFACE.md.
- FINITE_CHANNEL_H_ARCHITECTURE_ADVICE.md: the proposed physical
  family, complete source/coupled equations, chart and transfer
  tests, reentry requirements and all-column separating functional.
  This is advice, not an accepted predecessor.
- ACTUAL_SOURCE_RELATIVE_DOMAIN_ADVICE.md: exact signed residual
  and actual trace-measure ledger, quadrature/deleted-row warning,
  fixed master observer and initial-design versus physical limits.
- FIXED_MOUTH_TRANSFER_SOURCE_ADVICE.md was not present when
  requested. No theorem or claim was inferred from that missing file.
  The proof instead uses the literal be009 rounded radius family.

## Native correctness sources

Fresh native fact_get calls omitted the project argument.

1. be009316fe50f7a8, full statement and complete P §§1–9 read.
   In particular the full receiver/curved propagation, compact-β
   cell convergence, original-load/Gram identity, six actual roots
   and complete topology/reach proof were read. A new copy of the
   returned statement/proof is in sources/be009316fe50f7a8.md.
2. 0344a2af43a272ae, full statement and complete P §§1–9 read.
   Used scope: complete torus conormal kernel, full passive
   feedback, arbitrary finite admissible edited list, actual
   same-root measure comparison and exposed annulus argument.
   A new native copy is in sources/0344a2af43a272ae.md.
3. 9c6765dbbdd8695f, fresh full statement read. Only its stated
   actual conormal C1 continuity for small C6 ambient changes
   is used in the final neighborhood discussion. Its global
   generic theorem is not needed. The proof was not freshly
   reread for a stronger parametric claim.

Native fact_search was performed before the new source subgoal
and again for the finite point-Poisson span. No accepted result
already supplying this physical path or its source balance was found.
Global memory queries recalled main directions 09527cd5ffd3b3e9
and 11838f39185d465f, the R19 author record and relevant accepted
verification summaries. The whole main synthesis 11838 was read.
No shared store was scanned.

## Author materials and original work

The own-worker R19 S and carrying lattice/source P §§1–5 were
read. Its proof is rebuilt inside P §§1–5 here; it is not cited as
a fact. The saved R20 source-regularity P §1 was consulted for its
fixed-kernel method only. R20's saved P ends at §4; no claim to
use its unfinished later conclusions is made. No R20 file was
edited. R21's prior scope was recovered from own local memory;
its same-order Gevrey argument is not used in this path.

New this round: four-derivative periodic cancellation in the
master observer; the justified antipodal choice; full passive
leading nonvanishing; two existing positive-strength balances;
uniform literal-radius same-root path and finite cost extension;
the two actual net ratios; and the physical-error-paid full-X
finite-endpoint functional. These are all author claims awaiting
the main-coordinated whole-consumer correctness process.

Skills applied: query-memory, obtain-immediate-conclusions,
propose-subgoal-decomposition-plans, direct-proving and
construct-counterexamples. No external literature result was
needed beyond the accepted facts, no mathematical computation
was run, and no sub-agent was spawned.

All new files are under this worker's new FINITE_CHANNEL_H
directory, except append-only own local memory and the required
new timestamped worker report. No prior author/frozen file,
shared master file, protected Goal, model/account or other
project was changed. No external message or publication was sent.


---

# Artifact: PARAMETER_LEDGER.json

{
  "execution_backend": "PHAROS",
  "worker": "stage11r2a",
  "round": "R22",
  "status": "AUTHOR_RESEARCH_NOT_H",
  "selection_kind": "Analytically defined finite choices; not a numerical computation. The least-admissible even n and first-admissible dyadic h select one finite instance.",
  "accepted_predecessors": [
    "be009316fe50f7a8",
    "0344a2af43a272ae",
    "9c6765dbbdd8695f"
  ],
  "physical_invariants": {
    "incident": "exp(ik d.x), coefficient one; k>0,d in S2 fixed first",
    "observer": "H2(50/k<r<52/k) plus complete complex FF4 H2(S2)",
    "larger_observer": "H2(46/k<r<54/k) plus the same FF4 term",
    "support": "r<44/k",
    "outer_body": "fixed actual be009 torus B",
    "number_of_channels": "m=n^2, frozen after initial selection",
    "scale": "one h_*, frozen throughout tau in [0,1]",
    "no_extra_port": true,
    "feedback_row_fixed_during_path": true,
    "whole_real_rows": true
  },
  "choices": [
    {
      "order": 1,
      "quantity": "B,C,delta,W,V,g,P,H0,G0,E0 and fixed kernel constants",
      "definition": "Accepted same original plane construction; new master-domain kernel constants P(1.4)-(1.6)",
      "depends_on": [
        "k",
        "d",
        "initial analytic continuation width"
      ],
      "constraints": [
        "lambda_min(G0)>0",
        "E0>0",
        "fixed full outgoing inverse of C"
      ],
      "next_state": "unchanged on this path"
    },
    {
      "order": 2,
      "quantity": "theta_*",
      "definition": "Choose in the nonempty open set Im(conj(g)g')!=0 outside the shifted zero set g(theta+pi)=0",
      "depends_on": [
        "actual g"
      ],
      "constraints": [
        "g(theta_*)!=0",
        "omega_*=Im(g'/g)(theta_*)!=0",
        "g(theta_*+pi)!=0"
      ],
      "proof": "P1",
      "next_state": "fixed"
    },
    {
      "order": 3,
      "quantity": "leading field L and L_X",
      "definition": "D=J(theta_*+pi) P_Y(theta_*+pi,pi) f_bar^T; r_D=D rho(H0)[D]; L=Dc0+r_D Pg; L_X=||L||_X>0",
      "depends_on": [
        "choice 1",
        "choice 2"
      ],
      "constraints": [
        "nonvanishing proved from complete trace and point-kernel singularity"
      ],
      "proof": "P4",
      "next_state": "fixed"
    },
    {
      "order": 4,
      "quantity": "even n and s=2pi/n",
      "definition": "Least even n>=8 satisfying all finite source inequalities in P2-P5, with constants enlarged to common upper bounds first",
      "depends_on": [
        "fixed source and kernel constants",
        "L_X"
      ],
      "constraints": [
        "column distance inside the fixed Gram/rho neighborhood",
        "C_value s log(2/s) below half the nonzero value margin",
        "C_phase s log(2/s) below half chi_lat |omega_*|",
        "near-balance determinant >=c/s and inverse <=C",
        "balance contraction <=1/4",
        "C_x s^2<=1/2",
        "scaled-zero C1 error below min(j_*r0/32,j_*/32)",
        "C_R s<=L_X/64"
      ],
      "proof": "P2-P5",
      "next_state": "n and grid never change"
    },
    {
      "order": 5,
      "quantity": "real perturbed rows, deleted reference p0, surviving w,p+,p-, feedback zeta",
      "definition": "Finite polynomial selection with total perturbation <=s^8; e_src=s^3/k; initial feedback contraction P(2.11)",
      "depends_on": [
        "n",
        "actual g and K"
      ],
      "constraints": [
        "all original directions distinct, first/third coordinates nonzero",
        "feedback horizontal nonzero and distinct",
        "|zeta| comparable to s^8"
      ],
      "next_state": "all row directions and feedback row fixed"
    },
    {
      "order": 6,
      "quantity": "positive strength path and full A_tau",
      "definition": "sigma_w=1+tau; sigma_pm=1+x_pm(tau), unique solution of P(3.4); full A from P(3.5)",
      "depends_on": [
        "finite rows",
        "zeta",
        "full rho"
      ],
      "constraints": [
        "|x|<=C_x s^2",
        "x(0)=0",
        "sigma_p>=1/2",
        "q_C/rho+S(y_*)=-zeta/(2pi e_src^3)",
        "G>=lambda0/2",
        "3/4<rho<5/4"
      ],
      "next_state": "at tau=3/4 then 15/16, same equations and channels"
    },
    {
      "order": 7,
      "quantity": "source zero neighborhoods, source charts and margins",
      "definition": "Uniform model contraction P5; r_s=kappa s^3, lambda_tau comparable to s^2; common T separated from all endpoints",
      "depends_on": [
        "whole source path"
      ],
      "constraints": [
        "chart derivative defect <=lambda_tau/32",
        "T distance >=c e_src from feedback endpoint",
        "T distance >=c s/k from all other endpoints"
      ],
      "next_state": "moving chart centers remain within declared T"
    },
    {
      "order": 8,
      "quantity": "finite routes, six supports, K_beta, K_A",
      "definition": "One accepted finite admissible routing; beta_p(0)=mu^-1 log(|r_p|/(gamma sqrt(3/(4pi)) ell_p^3)); independent strength box and A_max in P6",
      "depends_on": [
        "all finite directions and endpoints"
      ],
      "constraints": [
        "positive mutual clearances and straight end lengths",
        "fixed protected six-control patch",
        "K_beta compact",
        "G>=g_K>0 on entire box",
        "A_max>sup_tau ||A_tau||"
      ],
      "next_state": "same routes/supports, beta changes by mu^-1 log sigma"
    },
    {
      "order": 9,
      "quantity": "uniform complete error moduli and d_n",
      "definition": "e_mass,E_plus,E_q,j from actual full same-root measures P6-P7; d_n^2=||Pg||_X^2-b* K^-1 b>0 from all point columns P9",
      "depends_on": [
        "fixed finite design and independent box"
      ],
      "constraints": [
        "all moduli tend to zero as h->0 uniformly on the stated box/path",
        "d_n>0"
      ],
      "next_state": "fixed moduli/positive floor, no shrinking h iteration"
    },
    {
      "order": 10,
      "quantity": "single h_*=2^-N",
      "definition": "First positive integer N for which every initial physical inequality and native threshold holds; existence from the uniform eventual estimates",
      "depends_on": [
        "choices 1-9"
      ],
      "constraints": [
        "h<h_geo and all complete native complement/root/transmission thresholds",
        "h max_Kbeta |beta|<=1/2",
        "Delta_G<=g_K/2",
        "E_plus<=s^2 L_X/64",
        "E_plus<=d_n/4",
        "C_Psi E_q,1<=lambda_min r_s/64",
        "E_q,2<=1",
        "scaled-zero conormal error within P7 slack",
        "all mouths and their rounding inside T_src and feedback diameter <e_src/8"
      ],
      "proof": "P6-P9",
      "next_state": "frozen"
    },
    {
      "order": 11,
      "quantity": "finite physical costs",
      "definition": "Actual smoothed-min geometry and root; velocity P(8.1), v_j, flow/inverse recursion, moment/operator inverse recursion and implicit root recursion P(8.2)-(8.7)",
      "depends_on": [
        "one n,h_* and fixed compact corridor"
      ],
      "constraints": [
        "r_min>=c_m h_*/k",
        "reach>=c_m h_*^2/k",
        "gap>=delta",
        "M_full<=C_m(1+2/(k g_K t_*^2))",
        "all fixed C^j costs finite"
      ],
      "next_state": "uniform on the whole path; no summability asserted"
    }
  ],
  "net_comparisons": {
    "normalization": "M=s^2 ||L||_X",
    "uniform_error": "<=M/32",
    "first": "e_(3/4)/e_0<=9/31<1/2",
    "second": "e_(15/16)/e_(3/4)<=3/7<1/2",
    "path_max": "sup e_tau<=33 e_0/31",
    "physical_floor": "e>=3d_n/4 on independent compact box",
    "floor_countertest": "half-step inside that box impossible if current e<3d_n/2; not asserted for initial or first updated state"
  },
  "missing_H": {
    "geometric_and_operator_endpoint_margins": "candidate proved",
    "second_explicit_actual_step": "candidate proved",
    "independent_reusable_full_wall_target_class": "unproved",
    "actual_next_target_price_on_that_class": "unproved",
    "first_H_accepted": false,
    "unlimited_iteration": false,
    "exact_pair": false
  },
  "operations": {
    "fact_submit_calls": 0,
    "subagents": 0,
    "mathematical_computations": 0,
    "goal_actions": 0,
    "external_publications": 0
  }
}

