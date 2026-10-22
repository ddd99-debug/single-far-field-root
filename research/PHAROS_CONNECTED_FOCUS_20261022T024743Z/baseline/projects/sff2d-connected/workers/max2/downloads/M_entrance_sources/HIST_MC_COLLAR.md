# M / R003 / almost-everywhere regular mixed-source branch collar

RH_MODE=RETHLAS_ONLY. New author theorem on the SAME actual M004 component. This is a legal one-sided boundary-collar result; it does not continue the physical field through a smooth material wall and is not N2 exclusion.

## Exact statement

Keep the original hypothetical strict nested pair, actual source functions, proper determinant
  D=V H#-V# H,
normalization nu:S->C, canonical R, and the particular angular measure mu of M_ANGULAR_ARRIVALS_001. There is a fixed integer m>=1 and the globally defined holomorphic function
  F=partial_z^(m-1) D on Omega=G x G*
such that
  F|S=0,
  (partial_z F)|S and (partial_w F)|S are not identically zero.

At mu-almost every finite arrival, both F_z and F_w have NONZERO one-sided values. In particular at almost every mixed arrival (b,c,ell_b), b in Gamma and c in G*, the actual component has the following local collar.

There are a small source-wall arc Gamma_0 about b, a connected one-sided exterior neighborhood Z_e of that arc, and a function phi holomorphic on Z_e and C-infinity up to Gamma_0, with phi(b)=c, phi'(b)!=0 and phi(Z_e union Gamma_0) contained in G*. The graph w=phi(z) lies in the SAME actual component C and has its unique regular normalization lift. For one fixed actual local integer n,
  R(z)=L0(z,phi(z))+2pi i n,
  U_n(z,phi(z))=U#_n(z,phi(z))=0
throughout this collar. The integer is the one carried by the arriving branch; it is not selected afterward. All finite boundary points of this collar satisfy the full two source equations and the same action Psi=0.

The reflected assertion holds at a w-source mixed arrival. At corners the nonvanishing F_z,F_w conclusion still holds almost everywhere, but this theorem does NOT assert that the intersection of the two exterior inequalities is a regular one-sided collar. Arbitrary tangencies and disconnected local intersections there are retained. The theorem also does not assert positive mixed-face mass: both faces can have mass concentrated on off-diagonal corners.

## Dependencies

1. M004's actual component and I's proper determinant, with nonzero actual H on an initial physical outer-wall germ. These full proofs were read; no coordinate projection properness is added.
2. N2b and M008's actual source kernels have C-infinity one-sided extensions at all finite product-boundary points. The localized single-log proof transfers repeated Cauchy derivatives onto smooth densities and is uniform in the other characteristic variable. This regularity was fully read and reconstructed in R1's exact earlier scope; the new use of arbitrarily high but FIXED finite derivatives is explicitly paid by that same integration-by-parts argument, not by an analytic source-wall assumption.
3. M's direct no-growth angular uniqueness proof on the disk cover. The following extension of its use is proved below.
4. For the last common-action sentence only, B/SOURCE_ACTION_002 and its continuous finite-sheet trace. The collar theorem itself does not need the action primitive.

No new external theorem is imported: the smooth implicit-function theorem and elementary holomorphic identity theorem are used in their local forms. A finite-order reflection extension for the smooth implicit step is given explicitly.

## 1. A fixed global differential function detects the actual component

Choose a regular point of the initial physical outer-wall complexification away from other local determinant components. Its curve has the form w=s(z), with s'(z)!=0: on a physical arclength parametrization the derivative is conjugate(tau)/tau. Let t=w-s(z). In the holomorphic coordinates (z,t), the nonzero holomorphic D vanishes on t=0. Its Taylor expansion in t has a finite least nonzero coefficient. Choose the point on this germ where that coefficient is nonzero. Then in a neighborhood
  D=a(z,w) t^m,  a!=0,  m>=1.
This requires only a nonzero holomorphic determinant and the smooth analytic actual starting germ, not an analytic inner wall or a finite global degree.

Apply partial_z at fixed w exactly m-1 times. The result F has leading transverse term
  F=m! a (-s')^(m-1) t + O(t^2).
Consequently F vanishes on this germ and both F_z,F_w are nonzero there. The global pullback F o nu is holomorphic on connected S and vanishes on an open set, so it vanishes everywhere. The two derivative pullbacks are holomorphic and not identically zero. They have actual C-infinity one-sided finite boundary traces since F is a finite derivative of D.

The case m=1 is included. No claim is made that D itself is reduced everywhere or that its first gradient is nonzero on C.

## 2. Angular genericity for holomorphic source functions with finite traces

The argument for an entire test Q extends as follows. Let Q be holomorphic on Omega and have a continuous one-sided extension at every finite product-boundary point. If Q o nu is not identically zero, then the angular limit of Q o nu o pi at each finite good arrival is Q_e(b,c). The composition is a holomorphic disk function, with no assumed growth bound. If its boundary value vanished on a positive-measure set, the direct Privalov lemma would make it identically zero. Hence its zero arrival set is null.

Apply this to Q=F_z and Q=F_w. Their two null sets may be discarded simultaneously. This proves the asserted noncharacteristic finite boundary values. It is important that Q is an actual globally defined holomorphic derivative on Omega; a merely smooth boundary expression would not qualify.

## 3. One-sided implicit graph at a mixed arrival

Fix a good mixed arrival with z=b on Gamma and w=c strictly in G*. Choose a small disk W about c whose closure is in G*, and a tubular chart (s,t) near b with G on t>0. F(z,w) is holomorphic for t>0, w in W, and smooth up to t=0, holomorphic in w there. Its complex derivative F_w(b,c)!=0 makes the real derivative with respect to the two real coordinates of w invertible.

For precision the implicit-function step does not require analytic continuation through Gamma. For any prescribed finite r, extend F across t=0 by
  F_ext(s,t,w)=sum_{j=1}^{r+1} c_j F(s,-j t,w), t<0,
where the constants solve
  sum c_j (-j)^ell=1,  0<=ell<=r.
The Vandermonde system is invertible. This gives a C^r extension after shrinking the tubular chart; it preserves holomorphy in w because all coefficients and source-chart arguments are independent of w. A C1 extension suffices for the real implicit-function theorem, yielding a unique local graph w=phi(z) in a full real z-neighborhood. Restrict it to the actual exterior side.

On that side F is holomorphic in z,w. Differentiating the implicit relation in conjugate z gives phi_conjugate(z)=0, so phi is holomorphic. Differentiating repeatedly and using the nonvanishing F_w and smooth one-sided derivatives of F proves every derivative of phi extends continuously to the wall; equivalently apply the C^r construction and uniqueness for each r. Thus phi is C-infinity up to a smaller common source arc. Moreover
  phi'(b)=-F_z(b,c)/F_w(b,c)!=0.
Shrink to a connected one-sided disk Z_e and keep phi(Z_e union Gamma_0) inside W.

This construction proves a graph through the arriving point; it has not yet asserted that every graph point belongs to the actual component. That is proved next.

## 4. The graph really is the same actual lifted branch

The angular radial tail gives interior points of the actual C tending to (b,c). At all sufficiently late points F_w remains nonzero. Since F=0 on C, the one-dimensional analytic component agrees locally there with the unique smooth complex graph F=0; a proper analytic subset of a complex one-dimensional graph is discrete, whereas C is one-dimensional. Its normalization is locally the graph itself. In particular the actual source zero equations hold on an open subset of the z-parametrized graph.

Take a local logarithm L0 of P over the small product chart. The actual finite R arrival makes R-L0 a fixed 2pi i n along a connected sufficiently late tail. The functions
  U_n(z,phi(z))=V(z,phi(z))-H(z,phi(z))[L0(z,phi(z))+2pi i n]/(4pi)
and its full second-phase companion are holomorphic on the connected Z_e. They vanish on the preceding nonempty open subset, so they vanish identically throughout Z_e. Likewise D vanishes on the entire graph. It belongs to the same irreducible C because it is connected and shares that open branch; no other determinant component is substituted.

The graph is nonsingular and furnishes its actual normalized lift. Identity continuation identifies the canonical R with L0+2pi i n throughout it. The full one-sided source traces give the equations on Gamma_0 as well. In particular, writing z=gamma(t) on that arc, N2b retains
  U^ie(gamma(t),phi(gamma(t)))-(i/2)A_t[q]=0,
  U#^ie(gamma(t),phi(gamma(t)))-(i/2)A_t[conj(q)]=0,
with their actual common deck term if the chosen reference chart needs it. Differentiation along t retains both endpoint densities and all derivatives of the mixed and arc potentials; nothing is replaced by a local q-only equation.

B's globally defined Psi is zero on C's canonical lift and has a continuous finite-sheet trace. Therefore its same zero value holds on this entire source boundary arc. This is a pointwise conclusion, not an integral of dPsi against a probability measure.

## 5. What this pays and what it does not

Previously an almost-everywhere finite arrival could a priori be merely a nonisolated boundary accumulation. At a mixed source face, the actual source determinant and Privalov argument now give a legitimate smooth one-sided graph collar on the same zero component, with the full original jump and sheet data. This is additional regularity derived from the actual object, not a hypothesis about all ends.

This does not analytically extend phi through a nonanalytic Gamma, impose a Schwarz function on Gamma, identify the image curve with a physical zero wall, or erase the nonlocal Helmholtz reflection terms. In particular the reflected arrival remains on the other source face rather than on a physical diagonal.

Two unpaid cases remain within the single global source-exclusion obligation: whether the full mixed-arc relations on such collars are impossible for the original source, and whether arrival mass can instead sit entirely on off-diagonal corners. They are cases of one first open arrow, not two asserted solutions.

## Reproduction and first open arrow

Check local factorization at the ACTUAL physical germ; choose one fixed derivative F; apply no-growth angular uniqueness to its two global derivatives with actual finite traces; use the explicit finite-order smooth extension and local implicit graph; continue the two exact zero equations on the connected one-sided graph without crossing the source wall.

First open arrow: the complete actual unit-plane-wave source relations on these coupled, generically regular arrivals imply that the hypothetical N2 component cannot exist. Status: new author theorem pending independent review.

