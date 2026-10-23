# N51 — the actual common-budget comparison

execution_backend: PHAROS. Worker stage11n, continuation round51.
Status: AUTHOR_RESEARCH / UNVERIFIED. No native submission is authorized
in this round. This is a complete audit and proof attempt, not H.

Fix k>0, d in S² and the coefficient-one incident plane
p(x)=exp(ik d·x). All bodies below are legal CB materials: nonempty,
bounded and path connected, with connected compact embedded one-sided
C∞ complete boundary and connected own exterior. Material normals point
into their own fluid. U_E is the actual sound-soft total field for E.
For an outgoing field w use FF4, w(rω)=exp(ikr)F_w(ω)/(4πr)+O(r^-2).

The observer is unchanged throughout:

  A={50/k<|x|<52/k}, A+={46/k<|x|<54/k},
  ||w||_X²=||w||_H²(A)²+||F_w||_H²(S²)²,
  ||w||_Y+²=||w||_H²(A+)²+||F_w||_H²(S²)².

The spaces and their duals are real; fields and all angular data are
complex. All material motion has support in |x|<44/k. There is no
observation norm change, inward inversion, angular truncation or extra
physical illumination.

Use the toroidal seed of accepted be009316fe50f7a8 and exposed-zero
construction of accepted0344a2af43a272ae. B is its enclosing torus, C
its fixed inner housing, and D_(m,h) its entire perforated material.
m denotes the complete finite design, including all routes, rows,
three cavity modes, six tuning profiles and real Schur target.
h>0 is its dimensionless channel scale, and t_h=h³exp(-μ/h), where
μ² is the first Dirichlet eigenvalue of the unit disk. All three lifts,
the whole zero-moment complement and the linked original load remain.

On an exposed patch let x_h(w) be actual q_h coordinates,
q_h=∂νU_D, q_h(x_h(w))=w1+iw2, dS=μ_h(w)dw. A fixed nonzero
annulus K in the q image carries the phase support. For Gevrey order
σ>1 and a radius ρ>0 chosen before the target, put

  |a|_(σ,ρ)=Σ_α ρ^|α|/(|α|!)^σ ||∂^α a||_∞,
  V_h=G_(σ,ρ)(K;R) ⊕ {r in G_(σ,ρ)(K;R):∫μ_h r=0}.

The sum is the norm on V_h. Smooth zero extension is included. The
supported witness operator is

  K_h(f,r)=Obs{E_D(q_h f)+(i/4)E_D(r/conj(q_h))}.       (S1)

The full permitted operator still contains ordinary real controls on
both complete walls, E_D(q_D f_D)-E_B(q_B f_B), and this phase slot.
The supported witness does not restrict that permitted space.

## 1. Positive part: the h dependence can be removed where it is used

P§§1–4 rebuild the needed local factorization and N50 dual argument.
For a fixed design, its actual original seed, and sufficiently small
positive h, all constants USED by that price proof can be chosen
independent of h. This includes the incoming adjoint, its propagation,
actual q inverse and density, source widths, balanced tests and scalar
normalization. The propagation uses the exterior of C and an exposed
wall cap; it never uses a cavity norm or travels down a channel.

This is a replacement of the global entrances in N50, not a claim
that its original global inverse bound becomes uniform. Full inverse
norms at spheres45/k and56/k remain different and may diverge. P§2
constructs the required48/k-source adjoint using a bounded free-layer
transfer to45/k, with the complete incoming problem at45/k. It pays
precisely the required restricted map, without identifying those norms.

For R=U_B-U_D, e=||R||_X, let Z=-R+α Z0 be the exact A36 scalar
projection, Z0=E_B(iq_B), α=O(e²). The fixed B supplies constants
C_X,C_+ and e_bar>0 with, for 0<e≤e_bar,

  ell_D(Z)=0, ||Z+R||_X≤C_Xe²≤e/8,
  7e/8≤||Z||_X≤9e/8,
  ||Z||_Y+≤||R||_Y++C_+e².                            (S2)

Here ell_D(Z)=Im∫_(|x|=47/k)(Z∂n conj(U_D)-conj(U_D)∂nZ).
Set L_R=(||R||_Y++C_+e²)/e. The rebuilt estimate supplies ONE actual
Gevrey pair with exact physical mean and

  B_f+B_r≤e K_cert,
  ||R+K_h(f,r)||_X≤17e/64,
  K_cert=(7/128)[(128/7)C_D L_R]^(1/β),
  β=ϑ 2^(-J), ν=1/β-1.                              (S3)

C_D is the explicit product of the local test, auxiliary-ball,
finite-chain and target-trace bounds in P. J counts the harmonic
three-ball steps. At ρ within the paid kernel width, ϑ=1/2; otherwise
the supported Fourier test in P gives its stated positive exponent.
Equivalently K_cert=C_*(64/7)^ν L_R^(ν+1),
C_*=2^ν C_D^(1/β). No target price is an input to these constants.

Uniformity in h is a fixed-design assertion. The source residual has
a nonzero fixed-design limit, so decreasing h does not make it
arbitrarily small. No estimate uniform in changing m is asserted.

## 2. The actual grid comparison and first failed certificate

For the R22 compensated grid, write s=2π/n, n an even integer, and
τ for the existing-row-strength parameter. The letter s here is
grid spacing, not Gevrey order. Its two-real balancing equations and
full passive rescaling are reconstructed in P§5. At the original state
τ=0 or either updated state τ=3/4,15/16, the entire source residual is

  R_src(τ)=(1-τ)s²L+O_Y+(s³), L≠0,
  R_src'(τ)=-s²L+O_Y+(s³),
  ||R_src''(τ)||_Y+≤C_slope s⁴.                       (S4)

The derivative claims are new calculations from the exact source
equations, not derivatives of a C0 physical approximation. L depends
only on the fixed housing and the selected source point, not on n,h.
For a single sufficiently small positive h selected before the path,
the full physical error E_+(h) can be made ≤s³. Consequently, uniformly
at these three states, e is comparable to (1-τ)s²||L||_X and

  1≤L_R≤2||L||_Y+/||L||_X+1+C_+e_bar.                (S5)

This pays the actual relative norm factor, including original load,
third coefficient, background and passive rescaling. R22's source
and physical arguments are AUTHOR; their needed carrying arguments
are rebuilt here. They are not accepted predecessors.

The conservative exposed charts actually supplied by that construction
have q-image radius comparable to s⁵, physical diameter O(s⁶/k),
and a certified inscribed disk of radius c s⁹/k. P§6 inserts these
scales into N50's specified common-radius chain, with

  c0 s^(-9)≤J≤C0 s^(-9)+C1.

Taking all certificate constants at least one, even the favorable
ϑ=1/2 gives

  K_cert≥(7/128)(128/7)^(2^(J+1)).                     (S6)

Thus e K_cert exceeds every fixed small amplitude threshold for all
sufficiently small s. This is a lower bound on THIS COMPUTED UPPER
CERTIFICATE, not on the least control norm or on B_r. N50 does not
identify the split B_f,B_r or exclude a much cheaper selected control.
No conclusion about optimal reachability follows from (S6).

A second, variable-radius chain improves J to O(log(1/s)), but its
explicit certificate still has log(K_cert)≥c s^-9. It therefore
also fails this polynomial-residual comparison. Neither construction
is asserted to give the optimal propagation exponent or price.

The first failed comparison is therefore the amplified continuation
price against the polynomial original residual, already before
Gevrey reentry. Shrinking h pays none of it. The explicit remaining
factor is [(128/7)C_D L_R]^(1/β); the transmission t_h factors have
canceled on the relevant adjoint maps, while β and the support/width
costs still deteriorate with the finite source design.

P§7 and SELECTION_LEDGER.md retain every R18 error and its geometry.
For damping θ in (0,1], phase ratio K_r=B_r/e, amplitude ε=θB_r,
and allocation η θe to EACH of the middle and last terms, their
simultaneous upper-bound certificate necessarily satisfies

  θ e C_3² C_2^13 λ^16 K_r^16≤η^15.                   (S7)

λ≥1 is the carrier normalization of the UNIT physical profile ball.
This condition follows from the actual B_r/N and N^(13/2) terms.
It is a condition on that sufficient error certificate, not an
optimal-frequency or control lower bound. The log-frequency, first
error, Taylor, ordinary, mixed, support and width tests are also kept.
The actual target controls have not been shown to pass them.

## 3. A new target-specific test, with its first unpaid factor exposed

At ONE fixed finite n and positive h, the literal R22 path is smooth.
Let R_h(τ) be its actual residual and K_2(h) a full-X bound for its
second τ derivative on the required interval. Let
M_2(h)=K_2(h)+C_slope s⁴ and a=1-τ. For every permitted secant
length δ>0,

  ||R_h(τ)+a R_h'(τ)||_X
   ≤C_def s³+E_+(h)
        +a[2E_+(h)/δ+M_2(h)δ/2].                     (S8)

If δ=2sqrt(E_+/M_2) fits the actual parameter interval, the bracket
is 2sqrt(E_+ M_2). The exact ordinary control is a times the actual
normal velocity of the COMPLETE radius/root path; its outer slot
is zero in this witness. Its finite C^j costs are paid by the
literal path derivatives, not by N50. On the exposed housing the
velocity is zero, so its local ordinary Gevrey height is zero.

A useful sharp test at any of the three states is therefore

  C_def s³+E_++2a sqrt(E_+M_2)≤e/8.                    (S9)

This would put the leading actual target within e/8 of a priced
ordinary direction, so no phase response is needed at that linear
accuracy. It does not by itself pay a finite nonlinear macro-step,
the remote geometry, or first reusable H reentry.

P§8 gives a noncircular complete physical curvature bound. If K is
the complete pulled-back weak inverse, D_j bounds its actual form's
jth τ derivative, L_p the fixed plane-load norm, and C_obs the
fixed sphere-to-X map, one may take

  K_2≤C_obs L_p(2K³D_1²+K²D_2).                      (S10)

With the presently available generic K≤C_m(1+t_h^-2), this leaves
an E_+(h) t_h^-6 factor, together with the specified coefficient and
path costs. C0 convergence E_+(h)→0 supplies no bound on that product.
An explicit smooth-curve counterexample in P§8 prevents differentiating
that convergence. It is not a physical CB counterexample.

There is a concrete source-specific way to remove that loss: test
the first derivative of the COMPLETE normalized aperture columns
and background along this retuned radius path. P§9 writes the exact
derivative, including load, full Gram, six real root and every third
component. Bounds on those specific derivative errors, rather than
a global inverse norm, would transfer (S4). They have not been proved
here. The missing estimate is identified at the actual sources, not
renamed as an unknown target inverse.

No same-instance affordable N50/R18/R21 correction or H first reentry
has been obtained. The actual pair theorem remains open. This round
supports continuing the source-aligned ordinary test; merely making
the generic N50 bound h-uniform does not close the common budget.
