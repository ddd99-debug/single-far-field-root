# Independent audit of Sections 7–11

Run: `20260918T002304Z_a5b57fced903`

Role: bounded independent reconstruction of part (C). `RH_MODE=AUDIT_RH`.
Allowed history: current statement, proof, AGENTS instructions, and required sequential-verification skill only. No previous run, project verdict, or computational result is used.

## Hypotheses and scope

The only numerical parameter is arbitrary real `k>0`. The requested construction is local in an open cylinder and requires no global obstacle completion, incident wave, outgoing condition, or far field. This review checks all the construction's stated properties and does not adjudicate parts (A), (B), references, or Appendix F.

## Sequential reconstruction

1. **Section 7, sector and branch.** Rotating by `exp(-i*pi/4)` changes the angular interval of `S3` to `(-13*pi/16,13*pi/16)`. Its width is less than `2*pi`, so the chosen square root is well-defined. The real part of `w^(-1/2)` is at least `cos(13*pi/32)*|z|^(-1/2)>0`. Every derivative of `H` has the stated exponential decay times a finite sum of inverse powers, with maximal exponent `3*l/2` at derivative order `l`. This proves uniform infinite-order flatness.

2. **Section 7, cutoff.** The closure of the angular interval of `S1` is compactly contained in that of `S2`, which in turn is contained in `S3`. A smooth periodic cutoff with the required support exists. On its support the branch is defined; near the omitted angular seam the function is zero. Every angular differentiation costs only polynomial inverse-radius factors, absorbed by the exponential bound. Thus the extension `h(0)=0` is globally smooth and flat in the disk and agrees exactly with `Re H` in `S1`.

3. **Section 8, implicit graphs.** For bounded `t`, all mixed derivatives of `h(x,xt)/x^2` are finite sums of inverse powers of `x` times derivatives of the flat function `h`; the norm of `(x,xt)` is comparable to `|x|`. These derivatives vanish to arbitrary order as `x` tends to zero, uniformly for `t` in a small fixed interval. The extended function is smooth and flat in `x`. The derivative in `t` of the full equation at `(0,0)` is `1`, so the smooth implicit function theorem gives `T`. Differentiating its identity gives zero for every derivative of `T` at zero. Consequently `f=xT` is smooth and flat and is an exact nodal graph. The argument for `g` is the same.

4. **Section 8, off-contact analyticity and intersection.** The flat graph lies in arbitrarily small cones about both halves of its axis, and these cones lie in `S1` after shrinking. Along the first graph, `v_y=x+o(|x|)`, and along the second, `v_x=y+o(|y|)`. The analytic implicit function theorem applies at every nonzero graph point. The bounds with `eta<1` give `|x|<=eta^2|x|` at a simultaneous graph point, so the only intersection is the origin. The tangents there are the two coordinate axes.

5. **Section 8, nonanalyticity.** On the positive real axis the real part of `H` is exactly the displayed decaying cosine. At `x_n=(sin(pi/8)/(2*pi*n))^2` it is strictly positive. Therefore `f(x_n)` cannot equal zero; together with flatness this rules out analyticity. The same exact sequence on the positive imaginary axis treats `g`. At every point of the contact line, an analytic sheet would have an analytic graph over `(x,s)` or `(y,s)`, since the tangent projection is invertible. Restricting the graph to a fixed `s` would contradict the proven nonanalyticity of `f` or `g`.

6. **Section 8, solids and accessibility.** The strict graph inequalities define relatively open one-sided solids in `Q`; their relative closures use the corresponding weak inequalities, giving exactly the asserted exterior domains and internal sheets. The normals at the contact line are the two coordinate unit vectors and hence orthogonal. The positive diagonal lies in both exteriors for all sufficiently small positive `a`, providing an explicit approach to every contact point.

7. **Section 9, actual-domain containment.** Outside `S1`, the planar angle belongs to `[pi+delta,3*pi/2-delta]`; hence both coordinates are at most `-sin(delta)*r`. The graph bounds imply `f(x)>=-eta*r` and `g(y)>=-eta*r`. Since `eta<sin(delta)/2`, the point satisfies both strict solid inequalities. Thus the union of the actual exterior domains is contained in `S1`, and no cutoff transition occurs in either fluid domain.

8. **Section 9, complete fields.** In that union, `v=xy+Re H` is harmonic. The identity `partial_s^2 exp(iks)=-k^2 exp(iks)` proves the full homogeneous Helmholtz equation exactly. The globally smooth formula supplies smoothness up to the complete internal sheets and their exact zero traces. Equality on the intersection follows from using the same formula. At a fixed small positive diagonal point, `v=a^2+exp(-(sqrt(2)*a)^(-1/2))>0`. Any real linear relation between the real and imaginary parts therefore yields a relation between `cos(ks)` and `sin(ks)` on the entire open `s` interval. Evaluation and differentiation at zero, using `k>0`, make both coefficients zero.

9. **Section 9, jets and nonextension.** Every derivative of `exp(iks)h` vanishes at the contact line. The degree-two leading polynomial at `(0,0,s0)` is `exp(ik*s0)*xy`, which is nonzero. If an analytic extension agrees with a field in its exterior near that point, equality of derivatives in the open exterior followed by continuity to the point gives exactly the smooth boundary Taylor series. Analyticity would then force equality with `exp(iks)xy` on a ball. The strictly positive diagonal value of `h` contradicts that equality. The same reasoning applies to an extension of only the common field, since its intersection domain contains the diagonal and is open.

10. **Section 10, distribution identity and sign.** Each zero extension is continuous and piecewise smooth with bounded first derivatives on compact sets, so it is locally `H1`. Green's second identity gives `U*partial_n phi-phi*partial_n U` on the fluid boundary. The first term vanishes and the fluid outward normal equals the negative of the solid outward normal, giving the claimed positive density `partial_nu U`. Compact support of the test function removes all cylinder-side and end terms. Along the first sheet, the nodal identity `v_x+f'*v_y=0` gives the density `exp(iks)*sqrt(1+f'^2)*v_y`; the analogous calculation gives the second density. Each is zero on the line and nonzero elsewhere after shrinking. Their sheets are disjoint away from the line; a test supported near a point on one sheet and away from the other proves both sources and their signed difference are nonzero.

11. **Section 11, scope.** The construction fulfills the local hypotheses tested in (C), including the actual physical-side domains, complete fields, finite leading jets, and both surface sources. It does not construct original bounded scattering obstacles or impose prescribed global incidence and radiation. The limited conclusion and expressly unresolved global alternatives match the construction.

## Findings

No critical error or gap was found in Sections 7–11. There is no first unsupported implication within this bounded subproof. The explicit construction proves the listed local counterexample properties. This independent review is mathematical reconstruction, not a numerical certificate or a global uniqueness decision.

## Reproducibility

Recompute the rotated angular endpoints and exponential bound; differentiate the flat quotient; apply the ordinary smooth and analytic implicit function theorems at the specified points; check the two coordinate inequalities for the omitted angular interval; and apply Green's second identity with the stated solid-outward normal. No numerical approximations or installed runtime changes are needed.
