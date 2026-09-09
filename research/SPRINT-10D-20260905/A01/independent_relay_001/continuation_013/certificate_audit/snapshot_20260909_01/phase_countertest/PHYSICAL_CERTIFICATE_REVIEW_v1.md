# Bounded adversarial review of the fresh root physical certificate

This is an author-side helper review, not a native proof-verifier result or the final nonauthor audit. The exact inspected files and their byte hashes are in REVIEW_SOURCE_SNAPSHOT_v1.json. Earlier helper files and its first checksum manifest are preserved unchanged. This supplement records the root-requested extension of the bounded task.

## Outcome and scope

I found no unsupported implication in the inspected finite-interval implementation, boundary residual estimate, extension-error transfer, and stated Banach/Morse chain for one two-sphere physical obstacle. The mathematical chain is substantially stronger than small residual evidence: it supplies analytic interpolation between nodes, rigorous infinite multipole tails, an infinite-dimensional boundary correction, and a strict fixed-point contraction. This assessment is conditional only on the final written root proof matching the equations checked here; I did not call a separate verifier.

The first unresolved implication for the original inverse endpoint is unchanged: excluding a whole bounded Dirichlet discrepancy chamber. A physical vortex ring or positive-volume region of periodic current trajectories supplies no second equal-far-field obstacle by itself.

## 1. Interval arithmetic

The I endpoints are Decimal strings, which preserve their exact rational values. Addition, multiplication and reciprocal division use the separate 55-digit ROUND_FLOOR/ROUND_CEILING contexts. The reciprocal formula is correct on both positive and negative zero-free intervals. Sign reversal uses copy_negate, and magnitude uses copy_abs, which do not silently round through the default context. The exact constants in multipoles_v1.json, including center and preconditioner, are strings; integer operations do not introduce binary floating inputs.

Decimal sqrt may round to nearest regardless of the context's rounding selection. The implementation expands its result by one neighboring representable number at each end, which safely encloses the exact square root; the lower endpoint is clipped to zero. Squaring correctly treats zero-containing intervals separately.

For sincos, the 120 included terms give sine through degree239 and cosine through degree238. The Lagrange bounds |mid|^240/240! and |mid|^239/239! are therefore valid, since all real derivatives of sine and cosine are bounded by one. Recurrence arithmetic is outward. The input-interval radius is added using the real Lipschitz constant one. A potential midpoint-rounding concern is resolved: the midpoint is rounded downward and hence lies at or below the true midpoint; the outward upper distance x.b−mid dominates the distance to either endpoint. Thus taking the maximum with the other distance is safe even if the midpoint falls slightly below x.a.

Complex multiplication/division and the Hankel/Legendre recurrences preserve enclosures. The radial derivative formulas in field are correct: h_0'=e^{ir}(1/r+i/r²), h_l'=h_{l-1}−(l+1)h_l/r, ∂ρμ=−μρ/r², ∂zμ=(1−μ²)/r. The Legendre derivative recurrence uses the newly appended p[-2]=P_l, so its indexing is correct.

The pi enclosure used for Chebyshev nodes is independently supported in complete_certificate_v2.py by rational alternating arctangent bounds and Machin's identity. The exponential estimates e³<21 and e^{9/4}<10 follow from its explicitly bounded e series. I found no unsupported transcendental call in these steps.

## 2. The crucial between-node estimate

For the jth sphere write the approximate boundary residual as

\[
R_j(\mu)=P_j(\mu)+g_j(\mu),
\]

where P_j is the degree50 self-sphere polynomial and g_j consists of the incident field and the other sphere's outgoing trace. The ellipse_M in the code bounds g_j, not the entire R_j. This is valid precisely because degree50 interpolation reproduces P_j exactly. The final proof must make that separation explicit.

On the Bernstein ellipse with parameter2, |μ|≤5/4 and |Imμ|≤3/4. The other-center radius satisfies r²=265±96μ, whence Re(r²)≥145>144 and |Im(r²)|≤72. Choosing the analytic square-root branch with positive real part gives Re r>12 and |Im r|<3, so |r|>12. The other-center polar argument satisfies |μ_other|≤(16+3·5/4)/12=79/48. There is no branch singularity inside this ellipse because Re(r²)>0.

The code bounds |P_l(μ_other)| by the positive absolute-value Legendre recurrence. It bounds |h_l(r)| by its exact finite polynomial, using e^{|Imr|}<21 and |r|>12. The coefficient denominator |h_l(3)| is bounded from below by outward intervals. The incident factor is bounded by e^{9/4}<10. Although the M loop indexes one coefficient block while node_residual uses the other block, taking the maximum over both blocks makes the common M valid for both boundary residuals.

At the 51 Chebyshev roots, the complex residual is bounded by eps in l1 magnitude. The degree50 interpolating polynomial has sup norm at most (2·50+1)eps, and therefore at most102eps, using the discrete cosine coefficient formulas. For analytic g_j bounded by M on the ellipse, the Chebyshev coefficient bound and aliasing give interpolation error at most4M·2^{-50}. Hence eta=102eps+4M·2^{-50} bounds the complete residual uniformly on each real sphere boundary. The inspected outputs give eta<1.656×10^{-12}. This is an all-boundary estimate, not a collocation-only assertion.

## 3. Passage to the exact physical field

The separately established C_3(13)<4/5 is stronger than the root's chosen5/6. Every point of either sphere lies at distance at least13 from the other center. Thus the off-diagonal trace map K has norm below5/6 in the product mean-L2 norm, and I+K is invertible with inverse norm at most6. For residual bounded by eta, solve (I+K)b=−R. Each component b_i has mean-L2 norm at most6eta. The outgoing correction S_1b_1+S_2b_2 has exactly the required negative boundary residual, so adding it to the incident-plus-finite-outgoing approximation gives the actual physical field by exterior uniqueness.

The interval code checks that both center distances on the complete root box exceed18/5. Our bounds C_3(18/5)<5 and G_3(18/5)<11 justify the root's looser field estimate84eta and gradient estimate132eta. These are complex field/vector-gradient bounds; the real two-component Jacobian error has row norm at most twice the complex gradient bound. No unproved finite-mode equality is used.

## 4. Fixed point, simple zero, ring, and recurrent current

Let F=(ReU,ImU), let A be the exact decimal-rational preconditioner, and let δ=10^{-5}. The code bounds ||ADF_approx−I||∞ by bn. For the exact field it follows that

\[
\|ADF-I\|_\infty\le bn+2\|A\|_\infty(132\eta)=\kappa<0.026.
\]

For T(x)=x−AF(x), the bound using approximate derivatives and the uniform field correction is

\[
\|T(x)-x_0\|_\infty
\le\|AF_{approx}(x_0)\|_\infty+bn\delta+
 \|A\|_\infty(84\eta)<2.6\times10^{-7}<\delta.
\]

Thus T maps the closed box strictly into itself and is a contraction. Banach's theorem gives a unique zero in its interior. Since det A>0 and ||ADF−I||∞<1, the path I+s(ADF−I) remains nonsingular, so det DF>0. This establishes a simple zero, not merely existence suggested by a residual.

For this axisymmetric obstacle and incidence, uniqueness gives ∂φU=0. Let Δ=det DF>0 at the meridional zero. Direct differentiation of J=ReU∇ImU−ImU∇ReU gives

\[
DJ=\begin{pmatrix}0&-\Delta\\\Delta&0\end{pmatrix}
\]

in (ρ,z) coordinates. Since div(ρJ)=0, define the local streamfunction by Jρ=ρ^{-1}Ψ_z and Jz=−ρ^{-1}Ψ_ρ. Then HessΨ=−ρ₀ΔI at the zero, a definite Hessian. The Morse lemma gives small regular oval level curves around it; J is nonzero and tangent on each oval, so every such trajectory is periodic. Rotating these meridional ovals about the symmetry axis gives a positive-volume neighborhood filled by periodic current trajectories around the physical nodal ring. These stream surfaces are not asserted to be Dirichlet surfaces.

## Reproducibility limits

I inspected the complete three requested source files, the exact fixed constants, the finite certificate, the exact postprocessing certificate, and their actual root stdout logs. I did not rerun the root script because it creates its certificate with exclusive mode, and no duplicate verifier was requested. I did independently execute and preserve the exact-rational sphere extension certificate used in its error transfer. No final model-verifier output is claimed.
