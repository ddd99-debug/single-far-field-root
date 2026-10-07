# A005 — global focal-support test and a concrete all-order Gram obstruction

AUTHOR_RESEARCH. This continues the SAME complex continuous-density mechanism after A004's complete one-wall realization. It is an exact global calculation, not finite cap calibration. Correctness and nearest-prior novelty remain for lead assessment; no independent acceptance is claimed.

## Scoped proposition under test

For original p=exp(iz), two different bounded prolate spheroids whose symmetry axes are the SAME z-axis cannot have the same complete complex sound-soft far field. Their axial centers, focal lengths and sizes may all differ. No common equatorial reflection, smallness, low-mode assumption, nonresonance or selected shell multiplicity is imposed. The assertion covers a selected analytic axial subclass, NOT all radial SC/CB materials.

The proof uses A004's complete L2 line-source realization, the analytic support argument below, and the OLD confocal high-order obstruction, reconstructed here. It makes no assertion that a general radial material has this representation or that every second zero wall of a spheroid must itself be spheroidal.

## 1. The realized density has the FULL focal interval as its support

A004 gives coefficients d_n decaying faster than every fixed exponential. This improves its smooth-density conclusion to real analyticity on the OPEN focal interval.

Here are details, so analyticity is not silently assumed. On any compact complex neighborhood avoiding eta=+/-1, the angular ODE has analytic coefficients. At a fixed interior real point, S_n and S_n' have polynomial bounds in n by the normalized elliptic eigenfunction equation. Scale the first-order system as Y=(S_n,S_n'/(1+n)). Its coefficient matrix is bounded by C_K(1+n) on a compact complex path system avoiding the two singular points. Integration along those paths bounds

    sup_K |S_n| <= C_K(1+n)^p exp(C_K n).

The arbitrary-exponential decay of d_n therefore gives normally convergent holomorphic sums on a neighborhood of each compact real subinterval of (-1,1). Thus h(f eta) is real analytic there. Endpoint analyticity is unnecessary for the following support conclusion.

The density is not identically zero, since otherwise w=0 and the nonzero plane could not vanish on the entire spheroid. A nonzero analytic function cannot vanish on an open subinterval. Its zero extension to the real line therefore has distributional/essential support EXACTLY [-f,f], not an unknown smaller subset. This argument works for a complex analytic density as well as a real one.

For a spheroid centered at z=z0, the physical source remains exp(iz). Translation of the centered formula gives the explicitly correlated density

    h_(z0,f,a)(t)=exp(iz0) h_(0,f,a)(t-z0)

on [z0-f,z0+f], and zero elsewhere. The phase exp(iz0) is fixed by the original plane, not a source control. Its exact support is that whole interval.

## 2. Equal complete far fields force equal focal intervals

For each spheroid, its full far field is the Fourier transform

    F_j(s)=int_R h_j(t)exp(-ist)dt, -1<=s<=1.

The compact L2 densities are L1. Their transforms are entire in s. Equal physical far fields on the sphere imply F_1=F_2 on this entire real interval, hence everywhere by analytic continuation. Fourier injectivity gives equality of the two zero-extended densities almost everywhere. It can also be proved directly from equality of all polynomial moments and polynomial density on a common compact support interval.

Consequently their essential supports coincide:

    [z1-f1,z1+f1]=[z2-f2,z2+f2].

Thus z1=z2 and f1=f2. This is the additional GLOBAL consequence supplied by the complete source realization. It is not obtained by matching a finite number of moments, inspecting a finite angular field, or claiming an arbitrary physical q_B. No analytic continuation of a physical opponent through solid is used: the Fourier transforms are those of the explicit interior source representations, already identified on each own exterior.

## 3. Remaining common-focal case is OLD, not a new claim of this stage

With the same center and focal length, distinct size parameters a<b give confocal strictly nested spheroids. Angular eigenvalues lambda_n tend to infinity. For any n with lambda_n>f^2 b^2, a hypothetical common field's nth radial projection v would satisfy v(a)=v(b)=0 and

    int_a^b [(xi^2-1)|v'|^2+(lambda_n-f^2xi^2)|v|^2]dxi=0.

It follows that v=0. But the exact unit plane projection has incoming coefficient -S_n(-1)/(if), which is nonzero (up to the fixed translated-source phase), whereas its scattered contribution is outgoing. This contradicts v=0. The old proof of endpoint nonvanishing and the complete radial equation was read in C097 sections1–5. All modes and possible low resonances remain; choosing any sufficiently high n merely exhibits a contradiction of the full equations.

Thus equality of far fields forces all prolate parameters to agree. The support argument covers different centers/focal lengths; the last same-focal step is explicitly reuse. This is an author-level scoped conclusion, not general radial uniqueness or a world-first assertion.

## 4. A coherent full-wall replacement for A003's freely selected cap polynomials

Keep the SAME source interval [-1,1], four poles from A003, original p, and vortex target (rho,z)=(3,0). Select the complete walls

    A: center z_A=-1/4, semimajor c_A=9/4, focal f_A=1/2,
       transverse radius b_A=sqrt(77)/4;
    B: center z_B=-1/2, semimajor c_B=9/2, focal f_B=1/3,
       transverse radius b_B=sqrt(725)/6.

Their north/south poles are exactly 2,-5/2 and 4,-5. Both contain the origin and have positive real-analytic radial graphs. They have no common equatorial reflection plane. The source segment [-1,1] lies strictly in A: A contains the ball of radius b_A centered at -e3/4, and 5/4<b_A. Moreover all of A lies in the ball of radius 9/4+1/4=5/2 centered at -e3/2, which is strictly within B because 5/2<b_B. Thus the walls are strictly nested with positive gap and connected own exteriors; these are actual full SC/CB geometries. Their focal intervals are [-3/4,1/4] and [-5/6,-1/6], respectively.

The vortex design point lies outside A since its distance to A's center exceeds 9/4, and inside B since its distance to B's center is sqrt(37)/2<b_B. This is a genuine point of the shell, though A003's prescribed field is NOT the physical solution there unless complete walls close.

Use, at each pole, the Taylor coefficients of these SAME complete spheroidal graphs

    z=z_j +/- c_j sqrt(1-rho^2/b_j^2)

in A003's triangular interpolation for every N. Choose any fixed nonzero eta_j and any fixed rules for the remaining odd jets. The resulting Gram density h_N exists at each finite N, retains the exact vortex, and has complex wall residual order at least M_N=2N+2 in a regular meridian parameter. No inconsistent changing cap polynomial is used in this version.

The geometries have one common positive holomorphic strip and fixed source clearance. Thus they meet C004's common-domain premises. However their actual original-plane mismatch F=U_A[p]|boundary B is NONZERO by sections1–3, since the focal intervals differ. This is a global all-field conclusion about this coherent pair, not a numerical residual.

Applying C004 with its exact geometry-dependent constants C'>0,0<q<1 gives for EVERY member of this actual finite Gram sequence

    ||h_N||2 >= (||F||/C')q^(-2N-2)-1.                  (5.1)

Consequently

    (1+sqrt(b_N*G_N^-1 b_N))q^(2N+2) >= ||F||/C'>0.   (5.2)

It cannot satisfy the proposed full-wall source-growth threshold. This is the requested concrete ALL-ORDER failure for a coherent global choice of the cap data. A common analytic domain alone is paid, but the actual source cost cannot be subcritical. Neither a true vortex nor exact finite poles/curvatures nor the optical identity changes this lower bound.

No numerical value of ||F||, C' or q is claimed. Their strict positivity/existence suffices for failure of the limit. Arbitrary choices of A003's free odd derivatives may create additional failures; (5.1) already applies regardless of them.

## 5. Boundary reached and what remains open

The continuous-source mechanism does realize one genuine entire closed wall with a complete source norm/tail. It does not close two walls in the full axial prolate generator family; changing focal length or center cannot evade the old confocal result, because full source support already fixes both. This is a global mechanism test, not a finite-source, finite-mode or prescribed-sphere fallback.

For general non-spheroidal radial walls, A004's analytic focal-support property has NOT been proved, and it must not be assumed. The SINGLE first open arrow of the remaining construction is: obtain one coherent nonspheroidal real two-wall hierarchy whose complete source cost is subcritical in the common analytic domain (or realize both exact walls directly). No such pair or estimate has been produced. The original SC/CB targets remain unresolved.

Read in full before this calculation: lead003, B003 and C004 (actual inventory filenames); C002's finite jets plus optical result. B003's signed phase sectors are compatible with general complex density and are not promoted to an exclusion. C004 is used only for its explicit full-wall norm implication. A003 is not being frozen for independent review.

Reproduce sections1–3 by the complete series, analytic support and Fourier injectivity; verify the rational geometry inequalities in section4; then apply C004 to the SAME walls and exact Gram norm. No model/service request, scattering solve, optimization, truncation or numerical continuation occurred.
