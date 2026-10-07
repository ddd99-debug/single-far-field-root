# Strict-hemisphere entire waves: exact one-way bounds and the remaining curved-trace question

Status: independent analytic candidate, 2026-09-09. No fresh native verification has been requested by this subagent. This packet establishes method boundaries and a precise remaining implication; it does not settle strict-hemisphere bounded nodal domains or the original fixed-plane physical scattering problem.

## Common setting

Let k>0, let g be a complex distribution of arbitrary finite order on S², and set
\[
 W_g(x)=g_\omega(e^{ikx\cdot\omega}).
\]
Assume supp(g) is contained in {ω·v≥a>0}, where v is any fixed real vector. The zero distribution is trivial and is set aside when normalizing. For g≠0 necessarily v≠0 and a≤|v|. Put e=v/|v| and a₀=a/|v|∈(0,1], and rotate e to e₃. All directional statements below use this explicitly normalized direction.

The word “boundary” means the entire boundary of a nonempty bounded smooth open set, unless a local patch is explicitly specified. No general Dirichlet simplicity assumption is made.

## T1. Exact one-way representation and flat uniqueness

There is a compactly supported distribution h on the transverse frequency disk with
\[
 K=\operatorname{supp}h\subset\{|\xi|\le k\sqrt{1-a_0^2}\},\quad
 p(\xi)=\sqrt{k^2-|\xi|^2},\qquad
 W_g(y,z)=h(e^{i(y\cdot\xi+zp(\xi))}).
\]
Consequently ∂zW_g=i p(D_y)W_g on this fixed compact-frequency space.

If W_g vanishes on any nonempty relatively open patch of a plane whose unit normal n satisfies inf_supp(g) ω·n>0, then g=0. This includes every plane z=b·y+c with
\[
 |b|<a_0/\sqrt{1-a_0^2}
\]
when a₀<1, and every finite b when a₀=1. It also excludes a zero graph z=f(y) whose deviation from a qualifying tangent plane is flat to infinite order at one point. It does not exclude a general curved graph merely because its tangent plane qualifies.

## T2. An exact inclined-plane countertest, with its slope restriction

The nonzero two-atom wave
\[
 W(x,y,z)=e^{ik(3x+4z)/5}-e^{ikz}
\]
has support in ω₃≥4/5 and vanishes exactly on a union of planes, including z=3x. It has a regular zero at the origin, with ∂zW(0)=−ik/5.

The plane z=3x does not satisfy the positive-normal condition: the two normal frequency components have opposite signs. Its slope 3 is outside the sufficient small-slope range |b|<4/3. This example refutes unrestricted local graph uniqueness inferred solely from the one-way equation. It refutes neither a proposed small-slope positive-normal graph assertion nor a horizontal-tangent version. This field cannot vanish on the entire boundary of any nonempty bounded open set.

## T3. Exact matching of every finite jet, and its cost

Fix 0<a₀<1 and any nonempty relatively open C⊂{ω₃>a₀}. Let R=π/k, x₀=(0,0,R), and
\[
 J(x)=\frac{\sin(k|x|)}{k|x|},
\]
with its entire continuation at the origin. For every integer N≥1 there is a nonzero finite atomic complex measure μ_N supported in C such that
\[
 \partial^\alpha W_{\mu_N}(x_0)=\partial^\alpha J(x_0)
 \quad (|\alpha|\le N).
\]
At most binom(N+3,3) atoms are needed. Thus all finite jets of a real regular spherical zero wall, including its horizontal tangent and curvature, can be matched by genuine global strict-cap Helmholtz waves. These are exact finite jets, not an actual zero graph. None of these waves vanishes on the whole original sphere |x|=R.

Any finite complex measure μ supported in {ω₃≥a₀} and matching these jets through N≥9 obeys
\[
 \|\mu\|_{\mathrm{TV}}\ge
 \frac{[2/(1-a_0)]^N}{4(N+1)}.
\]
More generally, no sequence of such jet interpolants can have simultaneously a fixed finite distributional order and a uniform bound in its global C^m dual norm. The proof gives an exponential lower bound for every fixed order m and every fixed support buffer 0<ε<a₀.

These cost estimates concern approximation to this particular radial wave. They are not a no-go theorem for a different unknown complete zero wall.

## T4. A complete smooth zero wall would supply a positive-normal analytic graph

If a nonzero W_g with strict-cap support vanished on the entire smooth boundary of a nonempty bounded open set, then some boundary point q would admit coordinates with z along its outward normal such that:

1. every supported frequency has ω·e_z≥a₀/2>0;
2. ∂zW_g(q)≠0;
3. the boundary is locally a real analytic graph z=f(y), with f(0)=0 and ∇f(0)=0;
4. locally in complex variables, W_g=A(y,z)(z−F(y)), where A is nonvanishing holomorphic and F is holomorphic and real on real y. W_g and W_g#(x)=overline{W_g(overline x)} share this local factor.

No extension of this factor to a global entire factor of controlled exponential type or controlled Fourier support is proved.

## Exact remaining implication

For compact K in {|ξ|<k}, p=√(k²−|ξ|²), and a real analytic graph f with f(0)=0 and ∇f(0)=0, consider
\[
 T_fh(y)=h_\xi(e^{i[y\cdot\xi+f(y)p(\xi)]}).
\]
Does T_fh=0 near 0 imply h=0 for every finite-order distribution supported in K?

This local injectivity statement is sufficient, by T4, to rule out the hypothesized bounded zero wall. This packet proves it for f=0 and the qualifying affine planes in T1. It neither proves nor disproves it for a general curved critical graph. The exact infinitely many moment constraints and the invalid flattening shortcut are given in PROOF.md.

The old scalar imaginary-translation obstruction remains a failed intermediate argument at precisely its recorded scope. The present packet does not turn a local Cauchy solution, a finite jet, a nonzero-boundary example, a finite scan, or a high-frequency heuristic into a complete bounded-boundary result.
