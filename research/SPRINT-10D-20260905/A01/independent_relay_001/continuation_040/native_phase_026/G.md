# A finite-cover construction for the ACTUAL isolated physical relation

## 1. Claim, scope and the gap being addressed

The complete proofs C,F,A1 are supplied before this text. All geometry and field spaces, actual outgoing solutions, finite-jet/ellipticity/resolvent certificates, normals, full trace residual F, and common admitted widths are EXACTLY those defined there. No statement below replaces the coefficient-one-plane objective by this local research class.

Let K be the COMPLETE compact isolated zero set of F in an admitted strong C32 neighborhood of the parameterized physical records x=(X,lambda), at fixed t. Alternatively let K be the complete compact isolated zero set over a compact external interval a<=t<=b, with no lateral physical zeros. All its points have nonzero outgoing field and the actual certificates of C at one common retained width with a common positive spare margin and admitted width interval. The projected x derivative has index0 on the base component, but need not be invertible. These are explicit hypotheses for the general construction. In the concrete application they are proved, not assumed, for the entire positive-t phase blocks of A1 section7.

A finite cover of a connected zero set is not an excision into isolated zero subsets. We construct a SINGLE finite-frame augmentation near K, allowing varying local cokernels. We then define its mod-two count on its finite-dimensional augmented manifold, prove independence of frames and flux choices, and prove conservation over the isolated compact interval. This addresses the finite-cover gap without either a global inverse or a continuous selection of physical zeros.

Only finite charts of the SAME actual operator at a common admitted width are compared. Arbitrary changes of width, reparametrization, or loss of the physical certificate are not covered.

## 2. Finite-coordinate cutoffs near the actual compact set

We need cutoffs whose derivatives are bounded on the weak increment space, not cutoffs of the C32 distance.

Here is their construction. The strong record space embeds continuously and injectively in the weak Hilbert coefficient space Z_h (including the finite coordinates). On the compact K these topologies agree: a continuous bijection from a compact space into a Hausdorff space is a homeomorphism onto its image. Given a finite strong-open cover of K, choose smaller relative-open sets whose relative closures lie in members of the cover. For any point, its weak distance from the appropriate compact excluded subset of K is positive. Finite coefficient projections P_N converge uniformly on compact subsets of Z_h; this follows from a finite epsilon net and their uniformly bounded norms. Thus a sufficiently large finite N separates the point and a small relative neighborhood from that compact excluded subset. Finitely many such cylinders cover K. Increase to one common N.

Choose smooth nonnegative Euclidean bumps rho_i(P_N x), supported in the larger cylinders and positive on the smaller ones. On K each support lies compactly in the strong chart U_i where its assigned objects are defined; sum rho_i^2 has a positive lower bound. This also holds for an external compact t interval by including t among the finite coordinates.

The construction initially concerns K. It extends legitimately to a strong neighborhood: shrink to smaller strong charts U_i' with closure in U_i and K intersect supp rho_i contained in U_i'. The strong-closed set supp rho_i minus U_i' is disjoint from K. Exclude these finitely many closed sets and shrink further so sum rho_i^2>=c>0. Whenever rho_i is active in this neighborhood its objects are defined in U_i'. Multiplication by rho_i and extension by zero is therefore legitimate. Derivatives of rho_i are finite-coordinate functionals bounded in the weak norm. All local C32 continuity, weak operator derivative bounds and quadratic Taylor bounds remain uniform after a finite cover. No weak-open geometry certificate is assumed.

## 3. A global flux completion built from actual normals

For a physical center x_i choose a fixed g_i=i gamma_i in the common target Y_h. Its actual functional ell_i satisfies ell_i(g_i)=integral |gamma_i|^2>0. Membership and bounds at the common width follow from the supplied physical certificate and its spare margins. Shrink the chart so ell_x(g_i)>0 there. Use section2 cutoffs and define

g(x) = [sum_i rho_i(x)^2 g_i / ell_x(g_i)] / sum_i rho_i(x)^2.       (G1)

Every active denominator is bounded away from zero. Consequently
ell_x(g(x))=1.
The vector g(x) lies in the fixed finite span of the g_i. Its scalar coefficients are finite-coordinate bumps and actual surface functionals. A1's full normal/area derivative calculation shows weak bounded first derivatives, strong C32 continuity and quadratic Taylor bounds for g. This does not use a pointwise division by gamma. Both poles and all critical normal zeros are retained.

Introduce ONE real variable r and the actual completed residual

Ftilde(x,r)=F(x)+r g(x).                                          (G2)

The exact physical flux identity gives ell_x(Ftilde)=r. Hence
Ftilde=0 iff F=0 and r=0.
The new scalar is a finite flux residual coordinate; it is not an incident field.

At a physical zero DF takes values in ker ell_x. Its projection there has index0 by hypothesis; as a map to the full target DF has index -1. Adding the column g gives D_(x,r)Ftilde index0. This is an exact decomposition of the actual derivative. Its nonlinear derivative includes r Dg. All estimates for this term were proved above. The existing actual inverse and iteration therefore apply to its finite borders: at a center, solve the scalar flux row and then the projected physical border; nearby the complete operator is a small perturbation in the same weak norm. The full tangential residual terms of DF are unchanged.

## 4. A single finite target frame and its actual augmented manifold

At each point of K the completed derivative is Fredholm. Finitely many target polynomials complete its range: coefficient polynomials are dense in Y_h, and their images span the finite-dimensional cokernel. Choose such a list H_i at each of finitely many centers, then choose smaller neighborhoods on which the corresponding full bordered inverse persists. Use section2 again and form the DIRECT SUM E=direct_sum_i R^(m_i), with

G(x)e=sum_i rho_i(x) H_i e_i.                                    (G3)

At every physical point at least one active list completes the range; redundant columns are harmless. All columns are fixed target polynomials times finite-coordinate scalars. Their weak derivatives and strong quadratic bounds are explicit. Add finite coefficient gauges separating the finite kernel locally. Such gauges exist because coefficient functionals separate vectors and hence separate any finite-dimensional subspace. The resulting border is an isomorphism. The finite cover makes its local bounds uniform after restricting neighborhoods. For small augmented variables the extra terms rDg and -DG[.]e are bounded small perturbations.

Use the EXACT actual augmented equation

M = { (x,r,e): F(x)+r g(x)-G(x)e=0 }.                            (G4)

A1 section3, including its shrinking-width iteration and averaged-derivative uniqueness, applies without alteration of its physical principal part. The only new terms are the finite-span terms just estimated. Locally M at fixed t has dimension m=dim E; with t external it has dimension m+1. Its local coordinates are the finite gauges (and t), and the charts are C1 in finite coordinates by A1's difference-quotient proof. Strong C32 continuity is retained. Completeness and uniqueness of that iteration make the changes of coordinates C1 diffeomorphisms. A finite union of these charts around the compact zero set gives a Hausdorff, second-countable finite-dimensional C1 manifold. No Banach inverse theorem on an unproved weak-open physical domain has been invoked.

On this manifold the GLOBAL finite residual is the E-coordinate e. Its zero set is EXACTLY K with r=e=0, by (G2). Thus no artificial finite load is asserted to be a physical solution. Compactness and isolation yield a relatively compact manifold neighborhood W of K without zero on its boundary: take a finite union of sufficiently small coordinate neighborhoods with compact closures inside M and containing K. All full physical zeros in the chosen underlying neighborhood are K by hypothesis. In the interval case take the corresponding manifold with the two external boundary slices; t is a submersion, since the fixed-t augmented operator is onto and can solve the derivative produced by an arbitrary dt.

## 5. Finite-dimensional parity on a C1 manifold: full argument used here

We provide the elementary differentiable-topological facts needed for (G4). In particular, C2 regularity of the physical finite-parameter maps is NOT assumed.

First, the Euclidean regular-value facts needed in local smoothing have direct proofs in the dimensions used. For a C1 map R^n->R^n, decompose its critical set by exact rank r<n and a nonzero r-minor. Local inverse coordinates write the map as (y,z)->(y,h(y,z)), where z and h both have dimension c=n-r and D_z h=0 on the rank-r set. At fixed y and on compact subsets, cubes of side epsilon meeting that set have images, from that subset, of diameter o(epsilon), by uniform continuity of the derivative. There are O(epsilon^-c) cubes, so the c-dimensional image measure tends to zero. Fubini and a countable compact exhaustion give measure zero for all critical values. For r=0 the same cube argument applies directly. Measurability is obtained by exhausting each rank stratum with compact sets where a chosen nonzero minor is bounded below and every (r+1)-minor vanishes.

For a C2 map R^(n+1)->R^n use the same rank decomposition. The reduced z dimension is c+1 and the target dimension c. If c>=2, at D_z h=0 Taylor's estimate gives image diameters O(epsilon^2), so total c-measure is O(epsilon^(2c-(c+1))) and tends to zero. If c=1, the reduced map is a C2 scalar function on R^2. Where its gradient is zero but some Hessian entry is nonzero, the zero set of one gradient component is a C1 curve by the inverse function theorem; the critical subset lies on that curve. The restriction of h is C1 and has derivative zero on this subset, so the preceding one-dimensional C1 result gives a null image. On the subset where gradient and Hessian both vanish, uniform Taylor remainder is o(epsilon^2); O(epsilon^-2) squares then give image length o(1). Countable exhaustion and Fubini complete the proof. These arguments show density of regular values in precisely the local dimensions n->n and n+1->n used below. Smooth Euclidean maps satisfy these hypotheses.

Second, a C1 map from a C1 manifold of dimension n or n+1 to R^n can be approximated, on any relevant compact set, by a C1 map transverse to zero. This does not incorrectly apply C1 Sard in unequal dimensions. Cover the compact region by finitely many compact coordinate boxes with slightly larger chart boxes. In one chart, approximate the current coordinate expression in C1 by convolution with a smooth Euclidean mollifier on the larger box. Subtract an arbitrarily small regular value, available by the preceding smooth result. Blend this smooth map into the current map with a cutoff equal to one on the smaller box and supported in the larger box. The global result is C1, and is transverse on that smaller compact box. Proceed through the finite cover. Transversality to zero on each previously treated compact box is open in the C1 topology: near its zeros the derivative has a positive surjectivity margin, and away from those zeros the value has a positive norm margin. Thus successive changes can preserve all earlier boxes. This proves the approximation assertion. If a compact collar or other closed region is already transverse, all changes can avoid a smaller such collar. The same procedure supplies a transverse homotopy relative to regular endpoint slices.

Let f:M^n->R^n be C1 with compact isolated zeros. Choose relatively compact W around all of them, no boundary zeros. A sufficiently small transverse C1 perturbation has a finite zero set in W; define deg_2(f,W) as that number modulo two. Independence follows by the straight homotopy of two sufficiently close perturbations, which has no lateral zeros, and by the relative transverse approximation on M times[0,1] just proved. Its zero set is a compact C1 one-dimensional manifold, with boundary consisting only of the endpoint zeros. A compact one-dimensional manifold has an even number of boundary points: each component is a circle or an interval, as follows by continuing a coordinate interval until it closes or reaches an endpoint and using a finite compact chart cover. There are finitely many components. The two endpoint counts therefore agree. Excision, additivity for genuinely disjoint isolating neighborhoods, and invariance under C1 changes of coordinates follow from the same definition and the bijection of regular zeros. Constant regular values can be used when f itself has them, by the equal-dimensional C1 critical-value argument.

For a compact isolated homotopy on a C1 manifold of dimension n+1 whose external parameter is a submersion, the same proof works between its two caps. Perturb the map transversely, with regular cap maps, and count the boundary points of the compact one-dimensional zero manifold. Thus the two cap degrees agree. This proof does not split a connected zero set into pieces. For n=0 the assertion is simply the same boundary parity for a one-dimensional manifold. No orientation is required anywhere.

These are topological perturbations of a finite residual on the ACTUAL augmented manifold. A perturbed zero is not declared a physical pair. Only the unperturbed equation e=0 is used for that claim.

## 6. Independence of the global frame, cover and local flux charts

Keep g fixed first. Suppose G0 and G1 are any two complete finite frames constructed near the SAME compact K. Form the actual double augmentation

Md={Ftilde-G0 e0-G1 e1=0}.

Its local manifold structure follows from the same full physical iteration; direct-sum redundancy is retained. Along its submanifold e1=0 the projection to e1 is a submersion. Indeed an arbitrary increment of e1 produces a target load which the old surjective augmented derivative in (x,r,e0) can solve; that derivative includes -DG0[.]e0. It stays onto in the chosen small neighborhood. The submanifold e1=0 is exactly the old M0.

Choose a sufficiently small regular value eta of e0:M0->E0 on an isolating neighborhood. The equal-dimensional C1 result in section5 gives such values. Then (eta,0) is a regular value of (e0,e1) on Md: the e1 derivative is onto and, on its kernel, e0 is onto by regularity on M0. The two preimage sets are EXACTLY the same finite set. Relatively compact neighborhoods can be shrunk around K so these preimages have no lateral escape; excision makes their particular shapes irrelevant. Hence
deg_2(e0 on M0)=deg_2((e0,e1) on Md).
Interchanging 0 and1 proves frame independence. This argument is GLOBAL near the compact K and does not require a product trivialization or a disjoint excision of K. Different finite covers and polynomial lists are particular cases. Finite gauges merely give different C1 coordinate charts on the same actual augmented manifold.

If g and g' are two flux completions with ell_x(g)=ell_x(g')=1, the interpolation g_s=(1-s)g+s g' has that same identity. The exact zero set of F+r g_s is K times[0,1] with r=0. It is compact and isolated in a common neighborhood; all finite-span derivative estimates are uniform. Construct a finite frame over this compact product by sections2--4. The cap parity argument in section5 and frame independence prove independence of g.

Finally this agrees with the projected local chart degree in A1. On a chart with fixed pi_i and inverse R_i, decompose the full target by v->(pi_i v,ell_x v). It is an isomorphism. The actual augmented equation in (G4) becomes
r=ell_x(G e),
f_i-[pi_i G-pi_i g ell_x G]e=0.                                 (G5)
This is an EXACT identity also at nonzero e. Alternatively lift a projected frame G_i by R_i(x)G_i; it has zero ell_x, so its full augmentation forces r=0 and is exactly the projected one. These moving lifted frames have precisely the surface-integral estimates of A1 section2. The direct-sum comparison above permits them as well as fixed polynomial frames, because their complete weak derivative and strong quadratic estimates are already proved. Therefore the constructed degree is the previously computed local degree wherever a single complete projected chart exists.

## 7. Actual application and continuation consequence

Apply the construction to either ENTIRE positive-t block of A1 section7 on any sufficiently small 0<a0<b0. Its complete physical zero set is compact and isolated by that proof, all actual certificates hold uniformly at one smaller retained width, and the index is0. The normalized control chart covers the block and has exact reduced mismatch c=tH. Its integer degree is -1 and hence its mod-two degree is one. Equation (G5) and section6 show that ANY finite admitted chart cover of this complete block, including charts with different finite cokernels, gives that same count. This is now an atlas-wide assertion obtained from (G4), not the invalid finite-cover excision discarded before req1.

More generally, whenever an ACTUAL compact isolated coefficient-free physical relation over [a,b] has the stated uniform common-width certificate and index component, its cap parities are equal. If one cap has odd count then the other cap contains a physical pair. In particular such an odd relation cannot end at an interior failure of a selected finite border while all these actual compactness, isolation and physical-certificate conditions persist: replacement finite borders and the full transverse maps are supplied above. This allows failure of an unaugmented inverse and does not assume a simple root or continuous zero selection. The argument does not create compactness or isolation outside the known local block.

This is the concrete downstream use: chart replacement, even by a finite cover rather than a single overlap, no longer discards the known physical block's parity. Global continuation can fail this particular argument only through an unproved physical hypothesis (for example loss of compact isolation or the actual certificate), rather than merely through choice of a finite chart.

It remains possible for the two blocks to meet after their currently proved isolating domains cease to apply; their combined mod-two count is even. Nothing here excludes that meeting or constructs it. No assertion about the sign of a remote determinant or a nonzero terminal winding has been added.

## 8. Limit, dependencies and reproducibility

The only analytic premises are the complete C,F,A1 supplied with this text. Every new term in the actual nonlinear equation was estimated above. The finite-dimensional topological proof is supplied in section5; the Benevieri--Furi primary paper motivated common finite frames but is not imported as a theorem about an unproved global Banach Fredholm map. No C2 upgrade of the physical parameter maps was used. An early exploratory possibility of such an upgrade was unnecessary and is not a premise.

The first open original physical arrow is unchanged: construct actual coefficient-free distinct whole-wall pairs approaching t=1 with the uniform meridian holomorphic width, first/second derivative bounds and positive physical difference-quotient lower bound sufficient for phase021. Its endpoint theorem is not newly applied. Auxiliary local incidence is still exactly (1-t)q0+t p.

All new reasoning is symbolic and reproducible from the complete supplied texts. No unchanged numerical certificate was rerun by the author. No formalization or original-goal completion is claimed. Fresh verification must cover this complete extension separately from req1.
