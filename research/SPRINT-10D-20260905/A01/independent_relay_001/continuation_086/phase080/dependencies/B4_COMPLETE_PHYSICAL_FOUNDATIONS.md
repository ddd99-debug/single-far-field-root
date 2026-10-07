# Exact complete B4 carrying foundations

# Carrying foundations for the B4 rough-defect theorem

This is the complete dependency boundary intended to accompany PROOF.md. No artificial defect or nonzero-component boundary is assumed regular anywhere. All up-to-boundary regularity below concerns an ORIGINAL physical C-infinity wall only. The predecessor argument actually read in full is `results/c018_original/C018_NATIVE_LEAD_001/phase_010/P.md`, Lemma 2; the old phase strategy is `results/c018_original/C018_NATIVE_LEAD_001/phase_013/P.md`, Section 6. Their verifier verdicts are not premises.

## F1. Smoothness on the original wall and a Lipschitz zero extension

**Statement.** Let D be a bounded open set with compact one-sided C-infinity boundary and let G=R^3 minus closure(D) be connected. Let U be its physical Dirichlet total field for a smooth entire incident Helmholtz wave. On every bounded exterior piece U belongs to H^1, its trace is zero on boundary(D), and U is C-infinity locally up to that boundary from G. On every fixed ball the function W equal to U in G and zero on closure(D) belongs to W^{1,infinity} and has a Lipschitz continuous representative. No claim that W solves the homogeneous Helmholtz equation across the wall is made.

**Argument.** The physical weak Dirichlet solution has the local H^1 regularity and the specified trace. In a boundary chart flatten the physical C-infinity wall to x_3=0 and its exterior to x_3>0. The pulled-back equation has smooth coefficients, real uniformly positive definite principal matrix (a_{ij}), bounded lower-order terms, and a_{33} uniformly separated from zero on a smaller chart. The Dirichlet trace on x_3=0 is zero. Tangential difference quotients preserve that trace. Testing the weak equation by the compactly supported function -delta_{-h}(chi^2 delta_h U), with the difference quotient in x_1 or x_2, gives a uniform L^2 bound for grad(delta_h U): principal ellipticity bounds its squared norm; derivatives of the smooth coefficients and cutoff produce terms bounded by a small multiple of that norm plus a constant times the local H^1 norm. Cauchy's inequality absorbs the small multiple. Letting h tend to zero supplies all second derivatives having at least one tangential differentiation. In nondivergence form the equation solves for a_{33} partial_3^2 U using these derivatives and bounded first-order terms, so the remaining second normal derivative is in L^2. Repeating the tangential quotient argument after differentiating, and then solving the differentiated equation for successive normal derivatives, yields H^m on smaller half-charts for every integer m. Sobolev embedding gives C^r for each fixed r. Away from the wall the same argument is ordinary interior regularity.

In particular U and grad U are bounded on each smaller compact half-chart and U=0 continuously on its flat boundary. Extend U by zero to the other half-chart. Integration by parts against a compactly supported test function produces no value jump, since its boundary trace is zero. Its weak first derivatives are therefore the exterior derivatives extended by zero, and are bounded. In the physical chart the same W^{1,infinity} statement follows by the smooth coordinate map. A finite cover of the compact physical wall and interior charts gives W in W^{1,infinity} on an enclosing ball. Mollify W on a slightly larger ball: the mollified functions have a common gradient bound and converge locally uniformly to its continuous representative, proving the Lipschitz bound by integration along segments. This argument remains valid for any number of original obstacle components; no connectedness of D or its boundary enters.

Only first derivatives of W have been used. Its second derivatives generally carry the genuine normal surface source. The proof never sets that source to zero or uses W as a homogeneous continuation through D.

## F2. Interior analyticity and continuation

**Statement.** A real or complex solution of (Delta+k^2)v=0 on a connected open subset O of R^3 is real analytic. If it vanishes on a nonempty open subset, it vanishes throughout O. A real linear combination of its real and imaginary parts obeys the same assertion. Products and derivatives, such as Im(conj(v) partial_d v), are real analytic as functions, so the ordinary identity theorem applies to them as well.

**Argument.** By interior regularity v is smooth. Around any point choose a ball whose closure lies in O and a smaller concentric ball. Green's formula expresses v at points of the smaller ball as a boundary integral of v and its normal derivative against Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|) and its source normal derivative. Evaluation and source points remain separated. These kernels are real analytic in x on a fixed neighborhood of the smaller ball, with uniformly convergent differentiated local power series there. The boundary data are smooth on a compact sphere, so integrating those series proves local real analyticity. A connected open set is path connected; a compact path is covered by finitely many overlapping interior balls. The identity of analytic expansions propagates a zero open set along that chain. The same identity theorem for arbitrary real-analytic functions gives the assertion about products.

## F3. Outgoing far-field expansion, Rellich uniqueness and legal comparison domain

**Statement.** Let s solve Helmholtz outside a ball and satisfy the outgoing Sommerfeld radiation condition. In the standard normalization its expansion and first derivative are

    s(r theta)=exp(ikr) f(theta)/r + O(r^-2),
    grad s(r theta)=ik theta exp(ikr) f(theta)/r + O(r^-2),

uniformly in theta, with a smooth f. If f=0, then s=0 outside that ball. If s solves Helmholtz on a connected larger domain, it vanishes on that domain. Therefore equal far fields of two original obstacles imply equality of the scattered fields on the UNBOUNDED connected common exterior and nothing here asserts equality in other common-exterior components.

**Argument.** On a sphere enclosing all singularities, expand s into the complete orthonormal spherical harmonics Y_lm. Each radial coefficient satisfies

    a''+(2/r)a'+[k^2-l(l+1)/r^2]a=0.

Its two independent solutions are h_l^(1)(kr) and h_l^(2)(kr). The outgoing radiation condition excludes the second, so the coefficient is c_lm h_l^(1)(kr). For each fixed degree,

    h_l^(1)(kr)=(-i)^(l+1)exp(ikr)/(kr)+O(r^-2).

Equivalently, outgoing Green representation on a fixed enclosing sphere S_R, with radial outward normal nu, is

    s(x)=integral_{S_R}[s(y) partial_nu_y Phi_k(x-y)
                       -Phi_k(x-y) partial_nu s(y)] dS_y,
    |x|>R.

This formula follows by Green's identity in the exterior annulus; the outer contribution vanishes on taking the radiation limit, or mode by mode from the preceding outgoing radial solution and its Wronskian. The fixed sphere carries smooth data. Expanding the separated kernel for x=r theta gives

    Phi_k(r theta-y)=exp(ikr)exp(-ik theta dot y)/(4pi r)+O(r^-2),

with uniform differentiated remainders for y in S_R. Applying it to the fixed-sphere integral proves the displayed uniform far-field and first-derivative formulas. It also identifies the l,m coefficient of f with c_lm(-i)^(l+1)/k. If f=0, every c_lm is zero, so harmonic completeness makes s zero outside S_R. This uses each fixed degree, with no exchange of a large-degree and large-radius limit. F2 then continues equality only in a connected domain on which the compared fields are both actually defined.

For two obstacles choose S_R around both. Their scattered difference is outgoing outside it and its far field is zero. The difference is zero outside S_R and solves Helmholtz on G_infinity, so F2 gives zero throughout G_infinity. Bounded overlap pockets are not included in this step. Any other fixed common far-field normalization differs by a fixed known nonzero convention factor and gives the same equality conclusion.

For completeness the standard direct uniqueness needed to identify an explicit outgoing Dirichlet field is as follows: for an outgoing homogeneous solution with zero whole physical Dirichlet trace, integrate its equation against its complex conjugate in the exterior truncated at S_R. The imaginary boundary identity has zero inner-wall term, and its outer limit equals k integral_{S^2}|f|^2. Thus f=0; the argument above and F2 give zero field. With no inner wall the same argument proves that an entire outgoing Helmholtz solution is zero.

## F4. Why the original plane forbids constant phase and gives a forward current at infinity

For the original coefficient-one plane, p_d=exp(ik x dot d), grad p_d=ik d p_d. F3 gives s=O(1/r), grad s=O(1/r), hence

    Im(conj(p_d+s) grad(p_d+s)) dot d = k+O(1/r).

Also if Im(exp(-i alpha)U)=0 on an open subset of connected G_D, F2 gives that identity everywhere. For any e perpendicular to d, x=c d+R e remains in G_D for all large R, and F3 gives

    0=lim_{R->infinity} Im(exp(-i alpha)U(c d+R e))=sin(kc-alpha).

This cannot hold for every real c because k>0. Thus no nonempty exterior open set has a constant complex phase. This is precisely where the traveling coefficient-one plane, rather than a real standing wave or arbitrary entire incidence, enters the rough-defect proof.

## F5. Artificial-boundary assumptions explicitly absent

F1 is applied only to boundary(D_j). Once W is Lipschitz, any bounded open V on whose WHOLE boundary W=0 satisfies |W(x)|<=C dist(x,boundary(V)). All cutoff, H_0^1 and phase conclusions are then proved in PROOF.md without a trace theorem on boundary(V), integration over boundary(V), a tubular neighborhood, finite perimeter, analyticity of boundary(V), or a regular-vortex decomposition. No source on an original wall is discarded.


---

