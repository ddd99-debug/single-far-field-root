# Sequential verification trace

Run: 20260909T013709Z_d8872ccb9a18

RH_MODE = AUDIT_RH. The current submitted statement and proof are the mathematical task packet. Prior verdicts and canonical seeds are excluded. The root reconstructed all deductions below in textual order; independent bounded audits were corroborating checks only.

## 1. Section 1, definitions and (1.1)

- The spaces distinguish global regular complex Helmholtz solutions, outgoing exterior solutions smooth at a, and distribution-Herglotz solutions. No finite-measure assumption is substituted.
- The map is real-linear because shape functions are real and kappa_R Psi multiplies them. The target is the explicitly fixed linearization.

Critical errors: none. Gaps: none.

## 2. Section 1, (1.2) and sequence conventions

- Writing Psi=sqrt(1-t^2)e^{i phi} gives norm 2pi integral_{-1}^1 (1-t^2)(P_l')^2 dt =4pi l(l+1)/(2l+1).
- Legendre Sturm-Liouville integration by parts proves weighted derivative orthogonality; sqrt(N_l) is polynomially comparable to sqrt(l), preserving all stated sequence classes.

Critical errors: none. Gaps: none.

## 3. Section 2, regular series (2.1)

- Substitution into r^2 f''+2r f'+(r^2-l(l+1))f=0 gives coefficient recurrence a_s=-a_{s-1}/[2s(2l+2s+1)].
- The displayed Pochhammer formula agrees with this recurrence and a_0=1/E_l. Bounding (l+3/2)_s below by (l+3/2)^s gives the stated compact-uniform exponential estimate.

Critical errors: none. Gaps: none.

## 4. Section 2, outgoing formula and reversal (2.2)-(2.4)

- The displayed h_0 and h_1 and three-term recurrence generate (2.2).
- For q=l-s, division by the top coefficient D_l r^{-l} yields factor (-ir)^s/s! times product_{q=0}^{s-1}2(l-q)/(2l-q), so (2.3), including its complex sign, is exact.
- Each product belongs to (0,1] and tends to 1 for fixed s. Dominating by M^s/s! proves compact-uniform convergence to e^{-ir}; multiplication by e^{ir} gives limit 1.
- On positive compact real intervals, the real part of the normalized Hankel expression gives y_l=-D_l r^{-l-1}(1+o(1)); (2.1) supplies the regular estimate.

Critical errors: none. Gaps: none.

## 5. Section 2, Q_l identity and lower bound (2.5)-(2.6)

- For u=rh_l and V=1-l(l+1)/r^2, Q=|u|^2 satisfies Q'''+4VQ'+2V'Q=0, precisely the displayed identity.
- Conjugate cross terms of odd total degree cancel in the finite expansion, giving an even polynomial in r^{-1} with constant term 1.
- Coefficient comparison gives C_{q+1}/C_q=(2q+1)[l(l+1)-q(q+1)]/[2(q+1)], solved by the displayed factorial formula.
- All coefficients through q=l are positive, the last is D_l^2, and C_{l,1}=l(l+1)/2. Hence Q_l>Q_1 for l>=2 and |h_l(r)|>=D_l r^{-l-1}.

Critical errors: none. Gaps: none.

## 6. Section 2, Wronskian, root locations and phase (2.7)-(2.8)

- The radial ODE makes r^2(j_l y_l'-j_l' y_l) constant; leading sine/cosine terms give +1. Thus alpha_l'=1/Q_l.
- For j_1=(sin r-r cos r)/r^2, there is no positive zero below pi and the first two lie in (pi,3pi/2) and (2pi,5pi/2). tan r-r has derivative tan^2 r and crosses exactly once on each stated interval.
- The equations a=pi+arctan a and b=2pi+arctan b give pi<b-a<3pi/2.
- Consecutive zeros of the real part of nonvanishing h_1 and positive phase derivative force phase increment pi. Q_l>Q_1 gives increments strictly between 0 and pi for l>=2.
- Delta_l=Im(conj(h_l(a))h_l(b)) is therefore positive for l>=2. Delta_0=sin(b-a)/(ab) is nonzero, and Delta_1=0: no other degree resonates.

Critical errors: none. Gaps: none.

## 7. Section 2, asymptotic determinant (2.9) and kappa_R

- The positive dominant determinant term is b^l/[a^{l+1}(2l+1)], and the opposite term has relative size (a/b)^{2l+1}(1+o(1)).
- Differentiating j_1 and substituting sin R=R cos R gives j_1'(R)=cos R!=0. Finite nonresonant degrees are controlled by the phase proof, without a numerical cutoff.

Critical errors: none. Gaps: none.

## 8. Section 3, necessity of entire coefficient condition

- Projecting a globally smooth Helmholtz solution onto degree l gives the radial ODE; origin smoothness removes y_l.
- Orthogonality bounds |z_l j_l(r)|sqrt(N_l) by the sphere L2 norm. For any fixed r>0, the large-l bound j_l(r)>=r^l/(2E_l) applies. Arbitrarily large r imply supergeometric z_l/E_l.

Critical errors: none. Gaps: none.

## 9. Section 3, solid-wave sufficiency (3.1)

- The exact denominator identity 2^s(2l+2s+1)!!=E_l 4^s(l+3/2)_s makes (3.1) agree with (2.1).
- H_l=(x+iy)r^{l-1}P_l'(z/r) is a homogeneous harmonic polynomial. Its finite Legendre formula has coefficients bounded exponentially times a fixed polynomial in l.
- On each complex ball, |x.x| is bounded and E_l/(2l+2s+1)!!<=(2l+3)^{-s}; hence the remaining s-sum is bounded by E_l^{-1} exp(C_M/[2(2l+3)]).
- Supergeometric z_l/E_l absorbs the fixed exponential and polynomial bound. Normal convergence on larger compact sets gives convergence of all derivatives and the Helmholtz equation, including at the origin.

Critical errors: none. Gaps: none.

## 10. Section 3, distribution-Herglotz criterion and (3.2)

- A distribution on compact S2 has finite order. The addition formula and rotation-generator bounds imply polynomial growth of its harmonic coefficients.
- Conversely coefficients with polynomial growth act continuously on smooth test functions because repeated spherical Laplacians give arbitrarily rapid coefficient decay; multiplicities and normalization factors are polynomial.
- Bilinear integration of e^{ix.omega}Y_l(omega) gives 4pi i^l j_l(r)Y_l(theta), with no missing conjugation. Thus polynomial z_l is exactly the distribution-density condition.
- Finite coefficients give the displayed smooth density. No characterization of finite measures by polynomial coefficients is asserted.

Critical errors: none. Gaps: none.

## 11. Section 3, outgoing necessity and uniform converse (3.3)

- Sommerfeld radiation projected onto one harmonic removes the incoming radial solution; smooth boundary traces imply rapid d_l h_l(a).
- For r>=a, the positive absolute coefficient sum in (2.2) decreases with r and is at most its value at a. Reversal at a bounds it by D_l a^{-l} sum_{s=0}^l a^s p_{l,s}/s! <= e^a D_l a^{-l}.
- Differentiating e^{ir}r^{-q-1} under (partial_r-i) produces -(q+1)e^{ir}r^{-q-2}; q+1<=l+1 proves both displayed uniform estimates.
- The exact lower bound on |h_l(a)| gives |d_l|D_l a^{-l}<=a|t_l|. Rapid t_l dominates every fixed angular derivative bound.
- Every fixed radial derivative on [a,M] adds at most a polynomial in l and a constant depending on a and derivative order. All mixed derivatives converge to the boundary; termwise Helmholtz and uniform u=O(1/r), r(partial_r-i)u=O(1/r) follow.

Critical errors: none. Gaps: none.

## 12. Section 4, arbitrary real shape invariance

- The m=1 projection of Psi f_R is Psi times the azimuthal average of f_R. This average is real, so its P_l' expansion has real coefficients.
- Equivalently, integral_{S2} Psi f_R conjugate(Y_l)=integral_{S2}|Psi|^2 f_R P_l'(t) is real. This directly proves invariance under all real smooth shapes, including nonaxisymmetric ones.
- Real kappa_R preserves that property, so shape terms cannot alter imaginary m=1 harmonic coefficients.

Critical errors: none. Gaps: none.

## 13. Section 4, forced system (4.2) and asymptotics (4.3)

- Im(z_l j_l+d_l h_l)=(Im z_l+Im d_l)j_l+(Re d_l)y_l at real radii.
- Solving the two-boundary matrix with determinant Delta_l gives A_l=-q_l y_l(a)/Delta_l and B_l=q_l j_l(a)/Delta_l, including signs.
- Combining Sections 2 estimates gives A_l=E_l b^{-l}q_l(1+o(1)) and B_l=q_l a^{2l+1}/(D_l b^l)(1+o(1)). The multiplier interpretation remains valid when q_l=0.

Critical errors: none. Gaps: none.

## 14. Section 4, necessity in both range equivalences

- Outgoing trace smoothness and (2.6) give |d_l|<=C_N(1+l)^{-N}a^{l+1}/D_l. Consequently d_l is rapid and d_l/E_l is supergeometric; D_l>=l! and E_l>=(l+1)! suffice.
- For an entire incident field, (Im z_l+Im d_l)/E_l is supergeometric. The asymptotic nonzero tail multiplier in A_l/E_l=b^{-l}q_l(1+o(1)) then forces q_l supergeometric.
- For a distribution-Herglotz incident field, z_l is polynomially bounded and d_l rapid, so A_l is polynomially bounded. This is equivalent to polynomial boundedness of E_l b^{-l}q_l.
- Finite modes do not alter either sequence class. No cancellation through other azimuthal modes or arbitrary shapes changes the forced system.

Critical errors: none. Gaps: none.

## 15. Section 4, sufficient preimages (4.4)-(4.5) and resonance

- With z_l=iA_l,d_l=B_l real, the imaginary traces solve the prescribed two-boundary system exactly. The real traces are sum B_l j_l(R)Y_l and are canceled by the displayed real shapes.
- B_l h_l(a)=O(q_l(a/b)^l) on the tail, so its trace is rapid. Also B_l j_l(R)=q_l a^{2l+1}R^l/(D_l E_l b^l)(1+o(1)); factorial denominators give rapidly decreasing shape coefficients at R=a,b.
- Polynomial derivative bounds on P_l' imply smooth shapes, including at poles. The entire and Herglotz criteria prove the claimed incident membership.
- The weighted polynomial condition implies q_l supergeometric, so the Herglotz construction also satisfies all entire and outgoing requirements.
- Both loads have zero degree-one projections in all three harmonic components, hence satisfy every degree-one trace compatibility before adding shapes.

Critical errors: none. Gaps: none.

## 16. Section 5, two countertests and scalar flat families

- eta^l is rapid but fails supergeometric decay for any T>1/eta. Differentiating the Legendre generating function and removing the l=1 term gives (5.1) exactly.
- Its branch point t=(eta+eta^{-1})/2 lies above 1, so it is analytic on a neighborhood of the real sphere.
- (2b)^l/E_l is supergeometric; the polynomial angular harmonics have at most exponential growth on complex compact sets, yielding a holomorphic function on the complex angular quadric. Its weighted sequence is exactly 2^l, which is not polynomially bounded.
- Multiplying by the nonzero real scalar exp(-1/epsilon^2) preserves each range distinction when epsilon!=0. At epsilon=0 every fixed smooth boundary seminorm is flat. These are deliberately chosen loads only.

Critical errors: none. Gaps: none.

## 17. Section 6, disjoint bumps and flatness (6.1)-(6.2)

- The nth support interval is [(7/8)2^{-n},(9/8)2^{-n}]; adjacent intervals are disjoint. At every positive t at most one harmonic is present.
- A k-th parameter derivative contributes 8^k 2^{nk}; fixed sphere derivatives of Y_{n^2} contribute only a power of n. Thus C_{k,m}2^{nk}n^M eta^{n^2} bounds each term.
- This bound is o(2^{-np}) for every p, since log(eta)<0 and the negative quadratic term dominates every linear term in n. On supports t is comparable to 2^{-n}.
- Every derivative extends as zero at t=0, giving C-infinity flatness in every boundary seminorm. Bump support edges are smooth, and every value has a finite smooth-Herglotz preimage from (4.4).

Critical errors: none. Gaps: none.

## 18. Section 6, exclusion of jointly bounded preimages (6.3)-(6.4)

- At t_n, l=n^2 and q_l=eta^l. The shape-invariant identity gives |A_l|<=|z_l|+|d_l|, regardless of regularity of shapes.
- Orthogonality on r and a gives inequality (6.3). For fixed r>b/eta, |j_l(r)|/|h_l(a)|<=C a^{l+1}r^l/(D_l E_l) tends to zero.
- The left side is asymptotic to sqrt(N_l)(eta r/b)^l and tends to infinity. Uniform boundedness of both indicated norms is therefore impossible.
- Continuity at zero in the stated topologies would imply those two bounds. The proof requires no continuity or bound on the real shapes, and asserts no nonlinear residual obstruction.

Critical errors: none. Gaps: none.

## 19. Section 7, finite incident field and analytic implicit graph (7.1)-(7.3)

- The field is j_1Y_1+e j_2Y_2, because P_2'=3t. Formula (3.2) gives exactly density (7.2), a smooth finite sum with degree-one coefficient fixed at one.
- F_R(g,e,t) is real analytic near g=e=0 for t near [-1,1], and partial_g F_R=kappa_R!=0 there. Scalar analytic IFT yields the unique small real root.
- Uniformity follows by compactness and local uniqueness; alternatively F depends on the product e t, so a single scalar analytic solution G_R(e t) works near the whole compact interval.

Critical errors: none. Gaps: none.

## 20. Section 7, exact coefficients and genuinely nonzero defects (7.4)-(7.5)

- The recurrence gives j_2(R)=-j_0(R)=-kappa_R, the derivative recurrence gives j_2'(R)=3kappa_R/R, and the j_1 ODE gives j_1''(R)=-2kappa_R/R.
- Taylor expansion with g=3et+c e^2 gives second-order coefficient kappa_R c+(-9+27)kappa_R t^2/R. Hence c=-18t^2/R.
- Using g=3et without the correction gives +(18kappa_R/R)e^2 t^2 Psi. Analytic dependence gives the remainders in every fixed sphere derivative norm.
- At any fixed direction with t Psi!=0, the nonzero e^2 coefficient dominates the O(e^3) remainder for all sufficiently small nonzero real e.

Critical errors: none. Gaps: none.

## 21. Section 7, obstacle geometry and exact whole-boundary zero

- Uniform smallness of g_R keeps both radii positive and their difference above (b-a)/2. The resulting domains contain a ball about the origin and are bounded, nonempty and strictly nested.
- A positive real analytic radial graph is an embedded real analytic surface bounding a one-sided star-shaped domain. The radial coordinate difference is a local defining function with nonzero radial derivative.
- Every exterior point has an outward radial path to an enclosing sphere; that sphere is connected, so each individual exterior is connected.
- F_R=0 enforces V_e=0 at every boundary direction. It includes the poles and does not divide by Psi.

Critical errors: none. Gaps: none.

## 22. Section 7, physical scattering uniqueness and zero far fields

- The zero scattered field satisfies the exterior Helmholtz equation, outgoing condition, and Dirichlet boundary data -V_e=0.
- For another homogeneous outgoing solution, Green's identity on a truncated exterior makes the imaginary outer flux zero. Expansion in normalized spherical harmonics gives r^2 Im(conj(h_l)h_l')=1 and therefore flux sum_{lm}|d_lm|^2.
- Smooth solution and normal traces justify Parseval and convergence of the flux sum. All outgoing coefficients vanish, so the solution is zero outside the enclosing sphere.
- Unique continuation for the constant-coefficient Helmholtz equation in the connected exterior makes it zero throughout. Thus the physical scattered fields and full complex far fields both vanish exactly.

Critical errors: none. Gaps: none.

## 23. Section 7, nonlinear flat repair and illumination exclusions

- The correction g_R(e,t)-3et equals e^2 times a smooth function of (e,t), uniformly in every fixed sphere norm.
- Composition with e=exp(-1/epsilon^2), extended by zero, is C-infinity flat; derivatives introduce only powers of 1/epsilon times exponentially small factors.
- The correction removes the actual boundary defect by the exact scalar equation, rather than by finite-order cancellation.
- The incident field stays nontrivial with fixed degree-one coefficient. On the real z-axis it vanishes, including the origin by regular extension, so it cannot be a coefficient-one plane wave.
- Its first epsilon derivative at zero is zero. The construction does not meet the prescribed p-U_0 tangent.

Critical errors: none. Gaps: none.

## 24. Section 8, complete dependency boundary and assumption audit

- All four stated parts follow from the checked arguments in order. Reality of q and shapes, distribution rather than measure densities, global incident regularity, boundary smoothness of outgoing fields, eta in (0,1), and real small e are used at their stated steps.
- The proof relies on no old verification verdict, canonical/Borel residual identification, formal recursion, numerical cutoff or hidden model consensus.
- Items 1–3 remain a fixed linear-map result for chosen loads. Item 4 remains a variable auxiliary illumination result. No original fixed-plane uniqueness or physical exact-pair alternative is resolved.

Critical errors: none. Gaps: none.

## Standard dependency checks

### Section 7, analytic implicit-function theorem

Real analytic implicit function theorem: if F(g,p) is real analytic near (g0,p0), F(g0,p0)=0 and the derivative with respect to g at (g0,p0) is invertible, then there exists a unique real analytic function g(p) near p0 with g(p0)=g0 and F(g(p),p)=0.

The source gives the scalar complex analytic implicit theorem for f(x0,0)=0 with f_x(x0,0)!=0, producing a unique nearby analytic root. The submitted problem reduces to this scalar parameter form using u=e t and F(g,u)=j_1(R+g)+3u j_2(R+g). Its derivative in g is kappa_R!=0. The real coefficients and uniqueness make the root real for real u; composition G_R(e t) gives the jointly real analytic graph near the whole compact t interval.

Taking |t|<1+delta and |e| small enough keeps |e t| in the scalar theorem neighborhood. The two radii have a common small parameter interval by taking the minimum radius of validity. Analytic derivatives are uniformly bounded on a smaller compact parameter neighborhood.

Source: [W. R. Young, Asymptotology (2025), The implicit function theorem, printed page 36](https://pordlabs.ucsd.edu/wryoung/teaching/pdfz/Asymptotology2025.pdf#page=37).

ArXiv-first retrieval disposition: 2312.05250 and 1801.01352 only state differentiable variants. 1408.0900 concerns p-adic analytic maps, so it is not accepted as a real analytic match.

### Section 7, elliptic unique continuation in the exterior

Unique continuation for the Helmholtz equation: let Omega be a connected open subset of R^3 and let u be a smooth complex-valued solution of (Delta+1)u=0 in Omega. If u vanishes on a nonempty open subset of Omega, then u vanishes identically in Omega.

The source establishes local uniqueness for smooth real-principal elliptic operators and the connected-domain consequence. Take P=-Delta-1, whose principal symbol is |xi|^2 and whose coefficients are smooth real constants. Apply separately to real and imaginary parts. If using the stated H1 global theorem, restrict to any bounded connected truncated radial exterior containing an open zero shell; smoothness up to the analytic inner boundary gives H1 there. This avoids imposing H1 at infinity on an arbitrary outgoing field.

The flux computation first makes every outgoing coefficient zero, giving a nonempty open zero region outside an enclosing sphere. Each truncated radial exterior is connected by radial paths and an enclosing sphere. Unique continuation then propagates the zero field to every remaining exterior point.

Source: [Camille Laurent and Matthieu Leautaud, Unique continuation and applications (2020), Corollary 2.3.4 and Theorem 2.3.8](https://leautaud.perso.math.cnrs.fr/files/UCPApplications.pdf#page=60).

ArXiv-first retrieval disposition: 2303.15843 treats nonlinear A-harmonic surface equations. 2302.04498 Lemma 2.1 uses a compact Riemannian manifold, not the present exterior domain. 1407.1669 uses a weighted divergence operator L=V^{-1}div(V A grad) with no Helmholtz zeroth-order term; V is a measure density, not a potential. None is accepted as a direct matching application.

