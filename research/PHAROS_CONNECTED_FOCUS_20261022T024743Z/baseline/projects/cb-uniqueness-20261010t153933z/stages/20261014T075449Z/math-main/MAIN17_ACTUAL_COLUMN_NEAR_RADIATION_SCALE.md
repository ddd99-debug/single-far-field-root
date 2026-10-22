# MAIN17 — real near-field energy versus radiation on actual source columns

2026-10-14. Main AUTHOR_UNVERIFIED. This checks a particular norm-based
implementation of A04's full real/imaginary DtN comparison. It does NOT
refute an estimate for the antisymmetric cross-wall scalar, whose leading
diagonal terms cancel. It uses the original actual q, not an independently
chosen density, new obstacle, or additional measured illumination.

## 1. The same physical wall and a genuine source family

Fix either original smooth wall in the exposed orthogonal setting. Use
surface coordinates (s,t), s arclength on a small curve segment, t the
actual transverse wall coordinate, with the metric equal to the identity
at t=0. Accepted actual finite-order entrance gives, on a smaller segment,

 q(s,t)=b(s)t^(n-1)+O(t^n), n positive even, b not identically zero. (1)

All derivatives needed below have the corresponding finite Taylor bounds.
Choose a real smooth h(s) compact in that segment with h b not identically
zero, and a nonzero even smooth compact cutoff chi. Define

 g_e(s,t)=h(s)chi(t/e)q(s,t),
 v_e=P_G g_e, L v_e=0 in the COMPLETE own exterior, outgoing.      (2)

This is precisely an actual real shape-source Dirichlet column, up to
the conventional minus sign. No equal-data deformation path is assumed.
A fixed translation factor z.nu can be included in h b if it is nonzero
on the chosen segment; this does not change the calculation. All the
complementary wall has zero input, but the response on the whole exterior
is retained. Let Lambda use the material-outward normal and let F_e be
the FF4 far field. Put gamma=k/(16pi²).

## 2. Leading positive real energy, with the full response retained

Let phi(T)=chi(T)T^(n-1), an odd nonzero function. Let Hphi be its harmonic
Poisson extension to the flat half-plane N>0. Use the Fourier convention
hat(phi)(xi)=int exp(-i xi T)phi(T)dT. Direct Fourier integration gives

 E_phi=int_(N>0)(|partial_T Hphi|²+|partial_N Hphi|²)dT dN
       =(1/(2pi))int |xi| |hat(phi)(xi)|² dxi >0.          (3)

Also int|Hphi|²=(1/(4pi))int |hat(phi)|²/|xi| is finite, because phi
has zero mean. These are exact elementary half-plane integrals.

In boundary Fermi coordinates use the approximate outgoing (compactly
supported) lift

 w_e(s,t,n_f)=e^(n-1) h(s)b(s) Hphi(t/e,n_f/e),            (4)

with fixed cutoffs in its tube and n_f the distance into the own fluid.
Its leading Dirichlet trace is the leading term of (2). The remaining
boundary trace O(e^n) profiles have H^(1/2) norm O(e^n) and a full own
outgoing lift of the same local H1 order. This follows from the same
one-dimensional rescaling in (3); their zero mean is not required for
the H^(1/2) energy bound.

The full divergence-form metric in this tube equals the flat one at
(t,n_f)=0. The error in its gradient form acting on (4) is
o(e^(n-1)) in H^-1: after t=eT,n_f=eN, apply dominated convergence
to |g(s,eT,eN)-Id|²|grad Hphi|². Its dominator is integrable by (3).
Longitudinal derivatives and the k² term have size O(e^n) in that norm.
Fixed-cutoff derivative errors are o(e^(n-1)); they lie in tails of the
same finite-energy scaled extension. This argument uses no truncated
frequency inverse and no PDE extension through material.

The fixed-frequency complete outgoing zero-Dirichlet resolvent maps
compact H^-1 forcing to local H1 with a fixed bound (the accepted full
own-exterior construction in ccec/2ab, not a resonant material inverse).
Correcting the residual and the small boundary trace therefore gives

 ||v_e-w_e||_H1(K)=o(e^(n-1))                             (5)

on a fixed bounded enclosing part K of the own fluid. In particular
the true energy has its full leading coefficient, including all low
frequencies and the exterior correction. The L2 term in the Green form
is o(e^(2n-2)). On an enclosing sphere separated from the input support,
the complete Poisson kernel is smooth in its boundary variable. Oddness
of phi makes v_e and its fixed derivatives there O(e^(n+1)); the sphere
term in the real Green identity is therefore O(e^(2n+2)). With the
correct inner normal -nu for the exterior truncation, that identity yields

 -Re int_Gamma conjugate(g_e) Lambda g_e
   =e^(2n-2) E_phi int |h(s)b(s)|² ds+o(e^(2n-2)).        (6)

All constants are for this fixed actual geometry and source. This is
the leading real energy of the COMPLETE own response, not merely a
principal-symbol replacement for an unresolved cross-wall object.

## 3. The actual far-field scale is four powers smaller in energy

The full Dirichlet far-field map has the exact smooth kernel

 F_(P_G g)(omega)=int_Gamma K_G^infty(omega,y)g(y)dS_y,
 K_G^infty=partial_nu exp(-ik omega.y)
                 -Lambda[exp(-ik omega.y)|Gamma].        (7)

This is Green representation and bilinear reciprocity on the ONE own
exterior. It defines a mathematical kernel; no new physical observations
and no equality of two own kernels are inferred. Smoothness on the fixed
compact wall/sphere follows from the accepted outgoing smooth-boundary
construction. In (7) include the actual surface Jacobian and Taylor
expand only in t. The first moment is zero because phi is odd. The next
moment and the O(t^n) part of q give, uniformly with any fixed angular
derivatives,

                    ||F_e||_L2(S2)=O(e^(n+1)).           (8)

The exact imaginary Green identity is

 Im int_Gamma conjugate(g_e)Lambda g_e=gamma||F_e||².      (9)

For small e, g_e is nonzero. Exterior uniqueness makes the right side
strictly positive, even if its first asymptotic coefficient happens to
vanish. Combining (6)--(9),

 [-Re <g_e,Lambda g_e>]/[Im <g_e,Lambda g_e>]
                         >=c e^-4,                     (10)

for a positive fixed c and all sufficiently small e. A vanishing first
radiation coefficient only makes this lower ratio larger. Thus there is
NO fixed constant bounding the full real own-field quadratic energy by
its radiation energy on even this particular actual-q localized family.

## 4. Precisely which proposed comparison this tests

This rules out replacing the entire Hermitian norm in A04 by its
radiation norm before taking the specially paired commutator. It does
not disprove
|B_e|<=C ||F_n,e|| ||F_m,e||
for the PARTICULAR antisymmetric cross-wall B_e: its leading same-wall
energies cancel, and the logarithmic coefficient remains a different
object. A03 already showed the complete physical scalar row cancels in
that skew. A04 must use genuinely paired cancellation or additional
original-source information; a generic positive radiation Gram alone
does not supply it.

No original pair has been constructed or excluded. The conditional
source family uses (1) on the original hypothetical matching pair.
The complete primitive R_nm+p_nm, all-zero branch, hidden fluid and
sum column remain as in A03. General N/X/CB/SC stay OPEN. This is a
method-scope main derivation to check, not a proposed standalone fact.

## Sources and unfinished checking

The actual finite-order source entrance and complete own-exterior
resolvent/trace identities are accepted interfaces of e134/2c98 and
ccec/2ab/edce at their stated scopes. A03(8.2) already derived the far
field upper scale; this note does not claim that part as new. The
positive leading diagonal energy is independently reconstructed by
the explicit half-plane boundary layer above, but remains main
AUTHOR_UNVERIFIED pending checking of the full norm/cutoff estimates.
No external theorem is silently imported from an abstract pseudodifferential
symbol, and no computation was run. Native overlap search returned the
existing domain/source facts, not this norm-comparison statement; no
world-novelty certification is asserted.
