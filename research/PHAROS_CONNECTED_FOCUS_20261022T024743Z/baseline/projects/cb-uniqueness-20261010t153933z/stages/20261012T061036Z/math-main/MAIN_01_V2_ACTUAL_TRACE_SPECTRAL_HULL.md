# Actual Helmholtz trace hull: spectral blocks and the precise short-arc consumer

Main derivation, stage05, 2026-10-12. **UNVERIFIED; no fact_id, novelty or general-X claim.** This is a proposed input to the actual-kernel probe, not an assumption that formal columns converge. The complete original physical field and coordinates are retained.

## 1. An actual-fluid hypothesis, independent of formal seed synthesis

Fix a straight axis and physical cylindrical coordinates (rho,theta,z), rho>0. Let V be a nonempty open meridian rectangle whose FULL circular product V times T is contained in the genuine fluid under discussion. Consider any family F of actual complex real-analytic Helmholtz solutions on this product, all at the same fixed k>0. The family may be just the one hypothetical physical total field, or all genuinely convergent two-wall solutions on this product. No formal series is admitted solely because its recurrence is compatible.

Use the complex pairing <f,psi>=integral f(theta) conjugate(psi(theta)) dtheta, linear in its first argument. In H=L2(T), define

    M = closure span { u(b,.) : b in V, u in F }.

The following arguments concern the closed LINEAR span, not merely the separate traces. Constants in a restriction estimate, if any, must apply to this same span and its arbitrary finite sums. Defining M proves neither properness nor observability.

Let Pi_0 project onto constants and Pi_m (m>=1) project onto span{exp(im theta),exp(-im theta)}. These are physical angular blocks. A joint analytic theta/transverse shear is not this rotation coordinate.

## 2. Meridian differentiation puts every even angular derivative in M

For every fixed u in F, b -> u(b,.) is C-infinity as an H-valued function. On a compact neighborhood of b this follows directly by uniform smoothness on its full circle and differentiation under the L2 integral. Difference quotients use other points in V, so their limits belong to closed M. Iterating gives every meridian derivative of u(b,.) in M. Multiplication by a scalar depending on b and finite linear combinations preserve this conclusion.

The exact physical equation is

    (partial_rho^2 + rho^-1 partial_rho + partial_z^2 + k^2)u
        + rho^-2 partial_theta^2 u = 0.

Put B=-rho^2(partial_rho^2+rho^-1 partial_rho+partial_z^2+k^2). Then partial_theta^2 u=B u. B has theta-independent coefficients, so it commutes with partial_theta and

    partial_theta^(2j) u = B^j u, j>=0.

The right side is a finite meridian differential expression at b. Therefore every partial_theta^(2j)u(b,.) belongs to M. This does NOT assert an unbounded operator is everywhere defined on M, and does not replace the physical PDE by the normalized-axis equation.

## 3. Angular analyticity recovers each |m| block

Fix f=u(b,.) and psi in M-perp. The trace f is real analytic on the compact circle and hence holomorphic in some positive uniform complex strip. The radius can depend on f and b; no all-seed uniform radius is used. Define the scalar analytic function

    A(t)= < (f(.+t)+f(.-t))/2, psi >_H.

Complex shifts here apply only to an already analytic angular function, not to a physical value inside a solid. A is analytic in a strip about real t, and even. Every even derivative at zero is <partial_theta^(2j)f,psi>=0 by section2; odd derivatives vanish by evenness. Thus its Taylor series is zero near0 and analytic continuation makes A(t)=0 for every real t.

The Fourier series of f is absolutely convergent; pairing it with psi and integrating in t is justified by Cauchy-Schwarz, or by uniform convergence in H. The constant cosine coefficient of A is <Pi_0 f,psi>, and the cosine coefficient of order m is <Pi_m f,psi>. Hence all vanish. Since this holds for every psi in M-perp, Pi_m f belongs to M.

Each Pi_m is bounded on H. Applying it to finite linear combinations of generating traces and passing to their H limits proves Pi_m M subset M. Thus

    M = orthogonal Hilbert sum over m>=0 of M_m,
    M_m = M intersect range(Pi_m), dim M_0<=1, dim M_m<=2.

Indeed Parseval gives f=sum Pi_m f for each f in M, and any square-summable family of vectors in M_m sums in closed M. The decomposition pays exactly the scalar-eigenvalue blocks of -partial_theta^2; it does not separate the two signs within a block. M can have one-dimensional cosine/sine-type blocks and need not be invariant under ALL rotations.

No selfadjoint invariant-domain theorem or spectral moment-determinacy assertion is imported. Analyticity of each generator is essential in the cosine generating-function argument. This conclusion is available for actual physical traces without assuming an analytic extension through either wall; the additional map from an actual boundary germ into the full E kernel is a separate question.

## 4. In this hull, a genuine short-arc lower bound already gives analytic recovery

Suppose that for every nonempty open arc I there is C_I<infinity such that

    ||f||_H <= C_I ||f||_L2(I), f in M.                 (Obs)

It suffices to prove this with one constant on ALL finite sums of the original traces: density extends it to M. Single-generator estimates do not suffice.

By section3, every bounded scalar multiplier constant on the blocks Pi_m preserves M. In particular the CENTRAL difference

    D_h=2I-T_h-T_-h,  T_h f(theta)=f(theta+h),

preserves M, since its multiplier is 2-2cos(mh). Individual T_h need not preserve M.

Assume f in M agrees on an open arc I with an analytic function q. Choose closed subarcs I0 inside I1 inside I, with nonempty interiors, and constants A,R>0 such that sup_I1 |q^(j)|<=A j! R^-j for all j. For fixed j choose |h| so small that all shifts of I0 by integers of size <=j stay in I1. Repeated integral formulas for central second differences give

    ||D_h^j q||_L2(I0)
        <= |I0|^(1/2) |h|^(2j) A (2j)! R^(-2j).

Since D_h^j f is in M and equals that expression on I0, (Obs) bounds its full H norm by the same right side times C_I0. Divide by |h|^(2j), use Parseval and Fatou as h->0, and obtain

    ||partial_theta^(2j) f||_H
        <= C_I0 |I0|^(1/2) A (2j)! R^(-2j).            (AR-even)

Odd derivative bounds follow from the Fourier Cauchy-Schwarz inequality

    ||partial_theta^(2j+1)f||_H^2
      <= ||partial_theta^(2j)f||_H ||partial_theta^(2j+2)f||_H.

The factorial ratio is bounded by sqrt(2) times (2j+1)!, after taking square roots. Thus all derivatives satisfy a common factorial H bound. The elementary one-dimensional Sobolev estimate controls the sup norm by adjacent H derivatives; absorbing the factor j+1 into one fixed radius loss gives uniform sup bounds A' j! (R/2)^-j. Taylor's remainder proves f has an analytic representative on the FULL circle.

This pays analytic recovery CONDITIONAL on (Obs). It does not prove (Obs) or any uniform bound over a variable M. It slightly sharpens the checklist: for an actual Helmholtz trace hull, separate analytic recovery follows from the finite-sum lower bound because the physical PDE supplied block invariance. Arbitrary proper closed subspaces do not have this property.

## 5. Exact physical propagation and original-source consumer, conditional on Obs and mean exclusion

Assume one original physical total field U=p+s on its actual connected exterior G has every trace on a nonempty full-circle product in M. Assume (Obs) and Pi_0 M=0. The argument below adapts the fully read C076 sections2-3 and6; it is reproduced to expose every input. C076 remains historical literature here, not a new native predecessor.

On a safe product W times I choose the lifted angular closure compactly inside a slightly larger actual-fluid box (and restrict to compact meridian neighborhoods when estimating). Such smaller boxes exist at every interior point. On that safe product contained in G, the map b -> U(b,.)|I is real analytic into L2(I). Joint real analyticity and a finite cover of a compact product give uniform factorial bounds and norm-convergent meridian Taylor series. The restriction image R_I M is closed by (Obs). If actual slices lie in R_I M on an open set of b, they do so throughout connected W: pair with every element of its orthogonal complement and apply the scalar real-analytic identity theorem.

Call a point good if it has such a safe product. Good points are open and nonempty. At a limit point, intersect its safe product with a known good one. On the meridian overlap, the good representative in M is analytic on its full circle by section4. It agrees with U on a nonempty overlap arc, hence on the whole new safe arc by one-variable analyticity. The closed-image meridian argument extends membership across the new box. Thus good points are relatively closed in G minus the axis.

Removing a line from a connected open subset of R3 leaves it connected: a finite chain of overlapping interior balls can be joined inside their line-complements, with overlaps chosen off the line. Thus all such points are good. At every actual full circular orbit in G, patching around the orbit and angular analytic identity give U(b,.) in M. Auxiliary full-circle representatives on blocked orbits are never declared to be physical fields or to satisfy PDE inside a solid.

Far from the obstacles, Pi_0 M=0 therefore gives the actual rotational mean of U and its radial derivative equal to0. Take a physical sphere of radius L about an axis point o enclosing both obstacles. Since s=U-p is outgoing,

    (partial_L-Lambda_out)U=(partial_L-Lambda_out)p.

Lambda_out retains every spherical harmonic, with multiplier k h_l^(1)'(kL)/h_l^(1)(kL). It commutes with rotations about the axis. Positive real kL cannot be a Hankel zero, by the real j_l/y_l Wronskian. The degree-zero coefficient of the left side is zero, while that of the right side is

    sqrt(4pi) exp(ik o.d) k[j_0'(kL)-(h_0'/h_0)(kL)j_0(kL)]
      = sqrt(4pi) exp(ik o.d-ikL)/L != 0.

The equality follows directly from j_0(t)=sin(t)/t and h_0^(1)(t)=-i exp(it)/t. This uses the original unit plane, including axial incidence, and the COMPLETE outgoing response, not a homogeneous radiation condition on U. Contradiction follows only when the actual kernel producer supplied BOTH (Obs) and mean exclusion (or a different proved adequate source consumer).

## 6. What the nonrotating wall still owes

The physical Helmholtz equation itself supplies the spectral block hull and conditional analytic recovery. It does NOT imply sparse spectrum, missing zero block, a fixed subspace for general geometry, or a lower restriction bound. In particular a union of arithmetic residue classes can omit zero yet admit nonzero functions vanishing on a short arc. If full coupling forces such blocks into M, the proposed short-arc route fails; it does not disprove physical uniqueness. Conversely no formal nonconvergent seed may be inserted into this M to prove its size.

The author X24 question is to determine the ACTUAL nonrotating coupling/entrance consequences with all later kernels and sources retained. The main conclusion here is an explicit physical PDE reduction of the recovery requirement, not the desired producer. N26 separately tests original-pair phase-to-exterior transfer. Neither general N nor X is closed.

## Reading and provenance

Main freshly read the complete stage05 original task/addendum, new REVIEW/N_REVIEW/X_REVIEW and all required inherited final wrappers; unchanged accepted proof identities are checked separately, not credited as new cognitive rereads. C076 statement, new proof sections1-7 and COMPLETE AppendixII have been freshly read at fixed35219379611d7b9d278a77239e939e99072511fc. AppendixI is not claimed as a new full read here and is not needed by sections1-4, whose hypotheses already supply actual interior solutions. Any future physical boundary-entrance theorem must open its carrying regularity source. No mathematical computation, external search, submission or independent review was used for this main derivation. Standard functional-analytic/analytic steps are proved above at the used scope. No novelty claim is made.


V2 presentation clarification06:57UTC after exposed native sub16 advice: explicit complex pairing and compact safe-box margin only. The original MAIN01/hash and full advice remain preserved. No change of mathematical claim, no native acceptance.
