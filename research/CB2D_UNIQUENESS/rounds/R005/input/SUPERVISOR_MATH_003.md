R005 supervisor fresh candidate for the COMPLETE corner-only obligation C.
Unreviewed author derivation, not acceptance and not general N2. This extends MATH_002 by a weighted-tail moment argument. Please reconstruct/attack the whole chain; if it survives, prioritize it over mere small-value sufficient conditions. Mixed positive mass M remains wholly separate. Keep the current activation/clock and the required second substantive cycle for remaining obligations.

Additional body read fully now: R004/results/reviews/source_affine/frozen/M002_v2.md. Only its characteristic-line argument is needed below, and that argument is rederived. This does not assume all common curves affine or K nonzero.

1. Geometric escape lemma to pay (MATH_002).
For any good corner arrivals with |N_j| tending to infinity, their bases tend along a subsequence to b with H(b)=H#(b)=0, by the COMPLETE bounded reference-source equations. Suppose H_z(b)H_w(b) is nonzero. Use one fixed reference log and u0; local n_j differs from N_j by a bounded integer. The first equation is H+2i u0/n_j=0. A C1 smooth extension on a fixed product tubular chart gives its unique perturbed graphs w=phi_j(z), C1-convergent to the entire regular H-zero graph phi0. No field equation is extended through a wall: the extension is only for the real implicit-function construction.

On the genuine fluid subset the graphs are holomorphic. At each good arriving corner their actual tangent agrees with the actual S tangent, hence R003/M005 gives
  lambda_j = phi_j'(b_j) tau_z(b_j)/conjugate(tau_w(b_j)) < 0.
Uniform source derivative bounds give lambda_j -> lambda0, finite and nonzero; therefore lambda0<0. In flattened source coordinates (s,t), with t>0 the z-fluid side, the signed w-fluid distance of phi_j has a uniformly positive t derivative near b. Consequently its fluid inequality is t>h_j(s); intersection with z fluid is the connected epigraph t>max(0,h_j(s)). After shrinking once, all large j epigraphs contain the SAME small interior patch, since h_j converge uniformly to h0 and all h_j stay below a fixed positive height. This pays the uniform connected patch if the signed-distance calculation checks.

An actual arriving open patch is on that graph. The other full phase vanishes there and continues by identity over the connected genuine-fluid epigraph. This identifies the graph with the SAME actual C, with its continuation lift and R=L0+2pi i n_j. Evaluating at one fixed z_* in the common interior patch gives actual lifts whose base points stay in one compact subset of Omega but |R| tends to infinity. M004's normalization is proper over this compact set, and R is holomorphic there, contradiction. No proper coordinate projection, finite global degree or wall analyticity is used.

Thus every high-sheet good-corner accumulation lies in
  E = {H=H#=0, H_z H_w=0} intersect (Gamma x Gamma*).
This alone is not C. The following two steps would close it.

2. E is finite, without classifying curved common components.
Let Z={H=H#=0, H_z H_w=0} in C^2. It is an entire analytic set. Suppose it has a curve component B. Locally at a smooth generic point write H=chi^m h with B={chi=0}, h nonzero. If m>=2, the lowest term of H_zw=-(k^2/4)H is m(m-1)chi_z chi_w h chi^(m-2), so chi_z chi_w vanishes on B. Irreducibility implies one derivative vanishes identically there, hence B is locally a characteristic line. If m=1, H_z H_w=0 gives the same characteristic conclusion directly. The local line segment makes BOTH entire H and H# vanish on the full characteristic line by the one-variable identity theorem.

Such a line is impossible for nonzero H with this # relation: if H=H#=0 on w=b, then H=0 also on z=conjugate(b). Taylor-expand about their intersection. Both axis traces vanish, and (j+1)(l+1)c_(j+1,l+1)=-(k^2/4)c_jl annihilates all coefficients. Hence H identically zero, contrary to the original nonzero far field. The vertical case is symmetric. Therefore Z has dimension zero, is locally discrete, and meets the compact source torus in a finite set E. Please check singular-factor and local-finiteness details rather than assuming a global finite number of zero curves.

3. New weighted moment calculation: a finite E cannot carry the positive defect.
Assume corner-only. Use exactly R003/M006:
  A=R-2log(rho), a=A(s0)>0 real,
  A_b=x+iy, delta<=x<=M on the compact source torus,
  f_t(y)=t y^2/(t^2+y^2), integral f_t(y) dmu -> D=2g(z0)>0.
Put xi=e^(-A_b)=rho^2/((z_b-a0)(w_b-conjugate(a0))). It is a continuous nonzero function of the corner base, bounded above by a constant <1 and below by a positive constant.

For t>2M+a+1 and each positive integer m define
  Q_t(z)= t z^2/(z^2-t^2),
  G_(t,m)(z)=Q_t(z)(e^(-m z)-e^(-m t)).
The pole at +t is removable; the other pole -t lies outside Re z>=delta. For fixed t,m this is bounded and holomorphic on that half-plane (the exponential is bounded, the rational factor tends to t at infinity, and the sole interior pole cancels). Hence the bounded holomorphic disk mean, on the actual cover, gives
  integral G_(t,m)(A_b) dmu = G_(t,m)(a) -> 0.
No unbounded source mean is invoked.

Now Q_t(iy)=f_t(y). For 0<=x<=M and t>2M,
  Q_t'(z)=-2t^3 z/(z^2-t^2)^2
has an absolute bound independent of t,y on the horizontal segment z=iy+s, 0<=s<=x. Indeed |z-t||z+t| >= (t/2)^2+y^2, so rescaling y/t bounds this derivative. Therefore |Q_t(x+iy)-f_t(y)|<=C M; it tends to zero pointwise at each finite x,y. Dominated convergence pays the difference even after multiplication by e^(-m A_b). Also |Q_t(A_b)|<=t+C M, so e^(-mt) integral Q_t(A_b) tends to zero. We conclude the genuinely new weighted relation
  lim_(t->infinity) integral f_t(y) xi^m dmu = 0,  m=1,2,...,       (*)
while the m=0 limit is D>0.

All high-sheet bases concentrate near E by steps 1-2 and compactness. More precisely, outside any neighborhood O of E the actual good-corner |N| is uniformly bounded; otherwise take a convergent high-sheet sequence and use step 1. Since y=2pi N+Arg P, f_t(y) tends to zero uniformly there. The fixed discarded bad set is mu-null and remains null under these weights.

Let the finitely many distinct nonzero xi-values on E be xi_1,...,xi_r. Take
  P(X)=product_(j=1)^r (1-X/xi_j), so P(0)=1 and P(xi)=0 on E.
The positive measures f_t(y)dmu have bounded total mass and concentrate near E, so continuity gives integral f_t(y)P(xi)dmu ->0. But (*) and the m=0 defect identity give the same limit P(0)D=D>0. Contradiction. If E is empty, concentration already makes the total weighted mass tend to zero.

If every line survives, this proves corner-only impossible for the same actual S. It does not prove mixed mass zero: the bounded x / compact base hypotheses and the actual compatible corner orientation were used exactly where stated. Do not generalize to unbounded mixed faces or remove the remaining M obligation. No auxiliary scattering, free density, deleted regular term, omitted resonance, or invented action normalization entered the argument.

Required attack points before maturation: (i) the uniform genuine-fluid epigraph and analytic continuation of BOTH actual phases; (ii) correct use of M005 at high-sheet arrivals rather than arbitrary interior points; (iii) zero-dimensionality of Z, including multiplicity and singular points; (iv) boundedness/removable pole and DCT in (*); (v) the exact angular measure and unchanged arrival integers. If mature, freeze a complete main reconstruction and obtain the two required new nonauthor whole-chain first reports before any acceptance. My derivation is author work and is not one of those reviews.
