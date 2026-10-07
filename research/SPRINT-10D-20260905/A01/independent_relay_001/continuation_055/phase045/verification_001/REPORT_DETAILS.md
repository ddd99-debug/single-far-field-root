# Sequential verification details

Run: `20260918T002304Z_a5b57fced903`

## Section 1 — dependency and scope boundary

- The input is usable mathematical proof text.
- Appendix F is supplied in full; it is audited as part of this submission, not accepted from an earlier verdict.
- Claims about prior reading or deterministic construction are not used as mathematical evidence.
- The target is A–C only; original global uniqueness and original-scattering realization are explicitly excluded.

Critical errors: none. Gaps: none.

## Section 2 — reduction to a monic analytic root equation

- The transverse directions and directions where the first nonzero homogeneous Taylor polynomial does not vanish are open dense; their intersection permits a graph coordinate and finite vertical order q.
- A small contour isolating y=0 at x=0 remains zero-free for small complex x, and the number of enclosed roots remains q.
- Contour logarithmic-derivative integrals give root power sums, including multiplicities; Newton identities give holomorphic monic coefficients.
- Reality follows from conjugation symmetry for real x. Continuity of the smooth graph puts g(x) inside the contour, so P(x,g(x))=0.

Critical errors: none. Gaps: none.

## Section 3 — one-variable smooth roots

- Over the characteristic-zero field of convergent meromorphic germs, P/gcd(P,P_y) is monic, square-free and has the same distinct roots away from isolated exceptional parameters.
- Shrinking the punctured disk removes coefficient poles and discriminant zeros; simple roots form a finite holomorphic covering.
- A finite power substitution kills the monodromy. Original monic-root bounds make the branches bounded at zero, and removable singularities give convergent Taylor expansions.
- Continuity forces the smooth root to select one branch on each connected positive half-interval.
- The Taylor coefficients of h(z^N) vanish in degrees not divisible by N; hence the analytic branch is a convergent series in t=z^N.
- Applying the same argument on the negative side and matching all smooth derivatives gives the same analytic germ. The argument works at every interior parameter.

Critical errors: none. Gaps: none.

## Section 4 — multivariable convergence and equality

- Every line restriction satisfies a monic analytic polynomial and is analytic at every point by Section 3.
- For each direction, convergence gives an exponential coefficient bound; the closed E_N therefore cover the complete cube.
- Baire supplies a cube with a uniform exponential bound for all homogeneous Taylor polynomials.
- Tensor Chebyshev coefficient integrals bound coefficients by 2^m times the sup norm; the recurrence and affine substitution give the stated exponential monomial-coefficient bound.
- The factor (j+1)^m can be absorbed into an exponential, yielding an absolutely convergent power series on a fixed complex polydisk.
- Both the smooth function and the constructed analytic function are analytic on each full radial segment and have the same germ there; the one-variable identity theorem makes them equal throughout the real ball.
- For n=1 the zero-dimensional hypersurface assertion is immediate.

Critical errors: none. Gaps: none.

## Section 5 — complex fields and critical points

- A nonzero complex analytic germ has at least one nonzero real or imaginary germ to which A applies.
- For Helmholtz solutions, exp(kt)U is harmonic in one extra real dimension because Delta U=-k^2 U.
- Interior harmonic analyticity yields unique continuation on a connected domain.
- The fixed modulus-one incident wave and outgoing O(1/r) correction exclude an identically zero total field; connectedness excludes a locally zero germ.

Critical errors: none. Gaps: none.

## Section 6 — physical application, nesting and scope

- The identical coefficient-one incident wave cancels in the difference; equal full far fields and Appendix F imply equality on the unbounded connected common exterior.
- Strict inclusion of the wall patch in the other exterior gives an actual full analytic neighborhood there; exposure supplies equality on its fluid half-neighborhood.
- Continuity and the entire sound-soft trace force the other field to vanish on the wall. Its germ is nonzero, so A applies even at critical zeros.
- Under closure(D1) compactly contained in D2, G2 lies in G1 and is connected as assumed for the admissible physical exteriors; hence Omega=G2.
- Every point of boundary(D2) has a full neighborhood in G1, so the exchanged-index conclusion covers the entire boundary.
- The identified contact-to-full-neighborhood implication is explicitly described as unsupported; it is not used to prove B.

Critical errors: none. Gaps: none.

## Section 7 — sector function and smooth flat extension

- With delta=pi/48, rotating S3 by -pi/4 gives |arg w|<13pi/16; hence Re(w^(-1/2)) >= cos(13pi/32)|z|^(-1/2)>0.
- The chosen square-root branch is holomorphic on the sector, whose width is less than 2pi.
- Differentiating exp(-w^(-1/2)) l times yields polynomial inverse powers bounded by C_l|z|^(-3l/2) times its exponential decay for |z|<1.
- The nested angular sectors leave room for a smooth periodic cutoff supported in S2 and equal to one on the closure of S1.
- Angular differentiation introduces only inverse powers of radius; exponential decay therefore gives a globally smooth flat extension at zero.
- The full function v=xy+h is harmonic on S1 and has Taylor series xy at zero; harmonicity is not asserted in the cutoff transition.

Critical errors: none. Gaps: none.

## Section 8 — actual nodal graphs and contact geometry

- The quotient h(x,xt)/x^2 and every mixed derivative extend smoothly and vanish to every order in x, uniformly for bounded t.
- The smooth implicit function theorem applies with derivative in t equal to one and gives a smooth flat T; f=xT is a genuine zero graph. The y-parametrized construction gives g.
- Both axis cones lie in S1 after shrinking. There the analytic implicit function theorem applies because v_y=x+flat, respectively v_x=y+flat, is nonzero off the origin.
- The bounds |f(x)|<=eta|x| and |g(y)|<=eta|y| with eta<1 force any common graph point to be zero.
- At x_n=(sin(pi/8)/(2pi n))^2 the actual value h(x_n,0) is strictly positive; hence f is nonzero arbitrarily near zero despite its zero Taylor series. The same calculation holds on the positive imaginary axis for g.
- The graph solids are open relative to Q, their relative exterior complements are the stated strict inequalities, and their internal boundary sheets meet only along L.
- Their normals along L are orthogonal. The positive diagonal approaches every point of L through the common exterior.
- An analytic surface at a contact point, with its nonsingular graph projection, would give an analytic f or g on a fixed-s slice; this contradicts flat nontriviality.

Critical errors: none. Gaps: none.

## Section 9 — physical local domains, full fields and nonextension

- Every nonzero angle outside S1 satisfies x,y<=-sin(delta)r. The eta bound then gives y<f(x) and x<g(y), placing it inside both solids.
- Therefore every point of either actual exterior lies in the harmonic sector; the cutoff transition is completely hidden from both fluids.
- For Uj=exp(iks)v the transverse Laplacian vanishes and the s-derivative contributes -k^2Uj, so both homogeneous Helmholtz equations hold exactly.
- The globally smooth defining function supplies smooth one-sided derivatives on each entire sheet, and the graph identities supply the zero traces.
- On the positive diagonal v=a^2+exp(-(sqrt(2)a)^(-1/2))>0; independence of cos(ks) and sin(ks) on an interval for k>0 proves real/imaginary independence.
- All boundary derivatives agree with exp(iks)xy along L; the first nonzero homogeneous term at s0 is exp(iks0)xy of degree two.
- Any full-neighborhood analytic extension has the same derivatives by continuity from the open fluid set and must equal exp(iks)xy near the point.
- The strictly positive diagonal correction contradicts that equality arbitrarily close to each contact point, separately for each field.

Critical errors: none. Gaps: none.

## Section 10 — weak zero extensions and surface distributions

- A smooth function with zero trace on a smooth graph has a continuous piecewise smooth zero extension with locally bounded weak first derivatives, so uj is H1_loc.
- For compactly supported test functions, Green's identity and the fluid outward normal -nu_j yield the positive solid-outward density partial_nu_j Uj; the k^2 volume terms cancel using the interior PDE.
- Compact support inside Q excludes lateral/end terms; the contact line is not an edge of either individual smooth sheet.
- The tangential derivative identities on each nodal graph give partial_nu1 U1=exp(iks)sqrt(1+f'^2)v_y and the analogous formula for sheet 2.
- The densities are nonzero off L in the sufficiently small cylinder and vanish on L because the planar gradient vanishes there.
- The two sheet supports are distinct away from L; a test function supported near one such point proves their signed difference is nonzero.

Critical errors: none. Gaps: none.

## Section 11 — downstream test and original-problem boundary

- The construction disproves exactly the proposed local-PDE/contact-to-full-neighborhood implication.
- No bounded global obstacle completion, fixed-plane outgoing realization, equal full far field, or original counterpair is inferred from the local example.
- The open original contact/whole-wall and separated nesting questions are excluded from the target, so their unresolved status is not a gap in A–C.

Critical errors: none. Gaps: none.

## Appendix F — spaces, reference form and connectedness

- The fixed smooth bounded region permits bounded H1 chart extension and the standard trace map; Fourier tail estimates after extension give H1-to-L2 compactness.
- Connectedness of the full exterior implies connectedness inside an enclosing sphere by replacing outside path portions in the obstacle-free collar.
- The outer H^(1/2) trace term and gradient term control the H1 norm: a countersequence has a constant L2 limit and zero outer trace, so is zero, contradicting normalization.
- The empty-obstacle case is included by the same argument.

Critical errors: none. Gaps: none.

## Appendix F — exact outgoing modes and diagonal DtN

- The finite inverse-power Hankel formula solves the radial equation with the specified outgoing leading coefficient; the B_l factorization agrees coefficient by coefficient.
- For m<=l, product factors are 1-h/(2l-h), and their deviation from one is bounded by m(m-1)/(2l). For m>l the missing exponential coefficient is bounded using m^2/l.
- Summing factorially weighted bounds gives B_l=exp(-iz)+O_M(1/l); Cauchy estimates give the derivative bounds on a smaller fixed disk.
- The radial Wronskian j_l y_l'-j_l' y_l=1/z^2 excludes positive-real Hankel zeros; finitely many low modes and the uniform high-mode bound give a common complex neighborhood of k>0.
- The displayed logarithmic derivative yields the DtN multiplier. Its difference from -(l+1)/R is O(1/l), giving an O((l+1)^(-2)) tail norm H^(1/2)->H^(-1/2) and compactness.
- Uniform mode estimates on complex neighborhoods give analyticity in operator norm.

Critical errors: none. Gaps: none.

## Appendix F — invertibility, actual fields and Rellich

- The Helmholtz form differs from the coercive reference by the compact L2 embedding contribution and compact trace-DtN contribution; the Fredholm index is zero.
- For real k, Im T_k,l=1/(kR^2|h_l(kR)|^2)>0 follows with the displayed normal/sign convention from the Wronskian.
- The imaginary energy identity forces every outer trace coefficient of a kernel vector to vanish; extension by its outgoing modes is zero outside, and analyticity gives zero throughout the connected exterior.
- Invertibility near k follows by a norm-convergent Neumann series. The incident-plane boundary functional gives precisely the homogeneous inner Dirichlet total field with outgoing scattered part.
- Fixed smooth-boundary elliptic estimates upgrade the H1 solution and its parameter dependence to the stated local Sobolev regularity.
- The reciprocal Hankel denominators have factorial high-mode decay; hence the far-field series and angular derivatives converge for the genuine outgoing field.
- Equivalently, representation from smooth Cauchy data on a larger sphere supplies the O(1/r) outgoing asymptotic; zero full far field kills all outgoing coefficients and analyticity propagates zero through the connected domain.

Critical errors: none. Gaps: none.

## Section 12 — completed reference and provenance audit

- Primary PDFs independently retrieved into this run, mathematical statements compared, relevant extracts retained, and representative theorem pages visually inspected using installed Poppler.
- The stated Malgrange page numbering and mathematical assertion match the source.
- Lebl's cited Section 2 results exist with the specified distinctions between analytic/subanalytic sets and manifolds with/without boundary.
- The range described as Lemmas 2.4–2.6 includes an item formally labelled Theorem 2.5 (Puiseux); the locator is unambiguous and this editorial label does not change a statement or dependency.
- Claims that the author previously read files or copied Appendix F verbatim are not independently verified provenance, and are not premises of the mathematical conclusions.

Critical errors: none. Gaps: none.

## Reference-check conclusions

- **Section 12 — Malgrange VI.3.11 and Example 3.11.2**: The source uses local real-analytic set germs and smooth embedded manifold germs of the same dimension. Its graph example requires a nonzero analytic germ Phi and a smooth root germ. This is the full-neighborhood, infinite-smoothness setting of A, including singular zeros. The antecedent matches. The hypersurface case is independently proved in Sections 2–4; neither the source's ideal-completion results nor its flat-branch argument are uninspected dependencies of this submission. [Primary source](https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf)

- **Section 12 — Lebl Theorems 2.1–2.2**: Theorem 2.1 assumes containment of a smooth submanifold in a same-dimensional subanalytic set; subanalytic means locally projected relatively compact semianalytic. Theorem 2.2 instead assumes a smooth manifold with boundary contained in a same-dimensional local analytic variety and concludes containment in an analytic manifold across the boundary. The descriptions match. No Levi-flat or global complex-geometric hypothesis is imported. These are contextual stronger theorems, not premises for A, B or C; neither supplies the missing full-neighborhood variety at C's contact. [Primary source](https://arxiv.org/pdf/0710.3801)

- **Section 12 — Lebl Theorem 2.3**: Same all-real-direction quantifier for a formal multivariable Taylor series; a weighted complex-direction result in the search return is not the exact cited theorem. The primary text supplies the exact result, while Section 4 gives its own Baire/Chebyshev proof and a separate equality argument. Context only; not used as an unchecked premise. [Primary source](https://arxiv.org/pdf/0710.3801)

- **Section 12 — Lebl Lemma 2.4**: Same smooth closed-half-ball root, monic polynomial, analytic coefficients and vanishing coefficient germs. The submission does not assume this lemma: its contour and one-variable/multivariable arguments replace it. Context only; not used as an unchecked premise. [Primary source](https://arxiv.org/pdf/0710.3801)

- **Section 12 — Lebl Theorem 2.5**: The native search supplies an exact theorem match, including irreducibility, convergent complex coefficients, the t^k substitution and roots of unity. Section 3 independently handles the more general potentially reducible polynomial by square-free reduction and finite monodromy. Context only; not used as an unchecked premise. [Primary source](https://arxiv.org/pdf/0710.3801)

- **Section 12 — Lebl Lemma 2.6**: The native search supplies the exact half-interval smooth-root statement. Source smoothness includes all right boundary derivatives, and analyticity means restriction of an analytic germ. Section 3 independently proves the required two-sided version. Context only; not used as an unchecked premise. [Primary source](https://arxiv.org/pdf/0710.3801)
