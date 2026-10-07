# Proof of the CB connector obstruction

This file preserves the first planar proof. The preferred carrying extension, with C∞ nonanalytic walls, is proved separately in `SMOOTH_SEAM_SUCP.md`.

This proves only the scoped theorem in `STATEMENT.md`. It does not establish CB or SC uniqueness in their full classes.

## 1. Analyticity of a local Helmholtz solution

For a weak solution `(Δ_x+k²)u=0` on an open subset of `R³`, define `v(x,s)=exp(ks)u(x)`. Distributionally, `Δ_(x,s)v=0`. The mean-value/Poisson representation on smaller four-dimensional balls makes `v` smooth and real analytic: on a ball strictly inside the domain the Poisson kernel is a convergent analytic power series in the interior variable, uniformly on every smaller ball, so integration against the fixed boundary values gives the convergent series and its derivative bounds. The same argument follows after mollification for an initially weak solution. Restriction to `s=0` proves real analyticity of `u`. Real and imaginary parts are treated separately.

Consequently a Helmholtz solution that vanishes on an open subset of a connected open domain vanishes throughout it: extend the zero analytic germ along overlapping balls on any path. This is the only interior unique-continuation property needed below.

## 2. Exact odd reflection across a Dirichlet plane

Let `Q=Q'×(-c,c)` be a Cartesian box, let `Q+=Q'×(0,c)`, and let `u∈H¹(Q+)` solve Helmholtz weakly and have zero trace on `Q'×{0}`. On a smaller box set

`ũ(t,y,z)=u(t,y,z)` for `z>=0`, and `ũ(t,y,z)=-u(t,y,-z)` for `z<0`.

The zero trace gives `ũ∈H¹`. For a compactly supported smooth test function `φ` on the full box, change variables `z↦-z` in the lower half. The weak form for `ũ` becomes the weak form for `u` with test function

`ψ(t,y,z)=φ(t,y,z)-φ(t,y,-z)` on `Q+`.

This `ψ` has zero trace on the plane and compact support away from the remaining faces. It is admissible by H¹ approximation with test functions vanishing at the boundary. Hence

`∫_Q (∇ũ·∇φ-k²ũφ)=0`.

There is no surface delta source: the reflected function has the same normal derivative on the two sides. Section 1 now makes `ũ` analytic in the full box.

Primary-source crosscheck: Hu–Liu, *Unique determination of balls and polyhedral scatterers with a single point source wave*, WIAS Preprint 1952 (2014), Lemma 3.1, states precisely the local planar reflection principle: in a connected reflection-symmetric domain split by a hyperplane into two connected sides, a Helmholtz solution on one side with zero trace on the separating hyperplane extends to the other side by the negative reflected value. `paper_id=WIAS1952`, `theorem_id=Lemma 3.1`, `arxiv_id=not identified`. The paper and relevant explanation were downloaded/read; our weak proof above supplies the local argument instead of importing its point-source inverse-scattering theorem. The latter theorem has different global hypotheses and is not used.

## 3. Flat analytic graph lemma

Work on a smaller box where the analytic series of `F` converges. Fix a real `y∈I`. Put `F_y(t,z)=F(t,y,z)`. Since `F_y(t,0)=0`, it has a convergent expansion

`F_y(t,z)=Σ_(m>=1) a_m(t) z^m`

with analytic one-variable coefficients near `t=0`. If `F_y` is not identically zero as a germ at `(0,0)`, let `m` be the least index with `a_m` not identically zero as a germ. Division by the preceding powers gives

`F_y(t,z)=z^m[a_m(t)+z R(t,z)]`,

with `R` analytic and bounded on a smaller box. Smoothness of `h`, together with its vanishing for `t<=0`, implies, for this fixed `y` and every positive integer `N`,

`h(t,y)=O_y(t^N)` as `t↓0`.

For `t>0` the graph height is strictly positive, so its zero identity may be divided by `h(t,y)^m`. It gives

`a_m(t)=-h(t,y)R(t,h(t,y))=O_y(t^N)` for every `N`.

A nonzero convergent power series has a least nonzero power, so this is impossible for a nonzero analytic `a_m`. Thus every `F_y` vanishes as a germ.

To avoid an implicit uniform-radius assumption, expand `F` first in `t,z` in a fixed small polydisc with coefficients analytic in `y`. The preceding argument says all these coefficients vanish for every real `y` in a smaller interval. They are therefore zero there. The common convergent series is identically zero on a full open box. This proves the lemma.

Nothing in this proof requires `∂_zF≠0`; arbitrarily high finite nodal multiplicity is covered. It is also a complex proof: no common phase, sign, or reality assumption is made.

## 4. Equality of complete far fields implies equality outside the larger obstacle

For completeness, take an enclosing sphere of radius `R`. The difference `w=s_1-s_2` is outgoing and solves Helmholtz outside it. Projection onto the complete spherical harmonics `Y_lm`, `l>=0`, `-l<=m<=l`, gives the radial ODE

`w_lm''+(2/r)w_lm'+[k²-l(l+1)/r²]w_lm=0`.

Its outgoing solutions are `a_lm h_l^(1)(kr)`. The asymptotic formula

`h_l^(1)(kr)=(-i)^(l+1)exp(ikr)/(kr)+O(r^-2)`

for each fixed `l` follows from the finite spherical-Hankel recurrence starting at `h_0^(1)(z)=-i exp(iz)/z`. Thus the `(l,m)` coefficient of the far field in the prescribed normalization is `4π(-i)^(l+1)a_lm/k`. If the complete complex far fields are equal, every `a_lm=0`. Completeness implies `w=0` outside the enclosing sphere. Interior analytic continuation gives `w=0` on the connected exterior `G_2` because `D1⊂D2`. This is the exact Rellich implication needed, with every `m` retained.

Consequently the physical total fields satisfy `U_1=U_2` on `G_2`. On a piece of `∂D2` lying in `G_1`, continuity (or smooth boundary regularity followed by the interior trace) gives `U_1=0` there.

## 5. The scoped theorem

Assume, for contradiction, equality of far fields. On the local positive half-box above the inner wall, `U_1` is a homogeneous Helmholtz solution with zero trace at `z=0`. Section 2 supplies a real-analytic odd extension `F` across that plane.

For `t>0`, the outer graph `z=h(t,y)>0` lies strictly in `G_1`. By Section 4 and the zero boundary condition of `U_2`,

`F(t,y,h(t,y))=U_1(t,y,h(t,y))=0`.

The shared side has `h=0`, and smoothness makes the departure infinitely flat at `t=0`. Section 3 therefore forces `F=0` on a neighborhood. Hence `U_1=0` on an open subset of `G_1`; Section 1 and connectedness imply `U_1=0` throughout `G_1`.

But `U_1=p+s_1`, with the original coefficient-one `p=exp(ik d·x)`. Outside a large ball the outgoing scattering expansion gives `s_1=O(r^-1)`, whereas `|p|=1`. The identity `s_1=-p` is impossible. This contradiction proves different complete far fields.

Equivalently, along the ray `x=-rd`, `∂_r(-p)-ik(-p)=2ik exp(-ikr)`, which also directly violates the Sommerfeld condition. No adjustable incident coefficient or auxiliary local illumination has entered the argument.

## 6. Retuning, resonance, and scope

The proof applies to the newly solved `U_1` for each geometry separately. It never inserts a frozen old field. It therefore survives all retuning that preserves the local planar wall/flat-flare hypotheses and connected nested exteriors. Changing a shell eigenvalue, adding all kernel coefficients at a resonant port, or adding non-axisymmetric field components cannot evade this local contradiction.

The proof does not establish a uniform positive lower bound for the norm of the far-field difference as tube radius tends to zero. Distinct far fields may approach each other. It proves exact non-equality at every fixed legal geometry in this family.

Limitation of this planar proof: replacing the flat inner collar by an arbitrary C∞ collar makes the pulled-back coefficients nonconstant. The separate proof in `SMOOTH_SEAM_SUCP.md` closes the regular detachment-strip case using a reflected Lipschitz metric and strong unique continuation, not the old C095 holomorphic input norm. Arbitrary contact sets remain outside the result.
