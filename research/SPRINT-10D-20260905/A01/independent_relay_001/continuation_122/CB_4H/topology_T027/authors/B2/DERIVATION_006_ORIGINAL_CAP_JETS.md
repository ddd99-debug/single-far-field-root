# Exact original-cap jet test, bounded author calculation

This concerns the ORIGINAL B1-SHELL/v1 circular mouth collar only. It is not a CB theorem, not an exclusion of the new v2 ellipses, and not a novelty claim. M/E is checking the nearest C074-C077/C075 rational-normal-recursion predecessors. B2 has seen the lead's warning about that prior, but has NOT read its full original and does not infer either coverage or novelty. No review or verifier is requested for this alternate check.

## Lemma: the two-line three-order compatibility

Let V be complex-valued, smooth up to the two rays arg zeta=+/-pi/3 from their intervening sector. Suppose its Taylor jets satisfy (Delta+Q)V=0, its trace is zero on both rays, Q is real smooth, and its first nonzero Taylor term has finite degree N. Then Q_x(0)=0.

Proof. The first term P_N is a nonzero homogeneous harmonic polynomial zero on both lines. In polar coordinates it is c r^N sin(N theta), with c!=0 and N a positive multiple of 3. Indeed the determinant of the two zero-ray conditions is sin(2Npi/3), and cos(Npi/3) is nonzero when N is a multiple of 3. The degree N+1 term is harmonic and zero on both rays, hence zero, because N+1 is not a multiple of 3. At degree N+3 the equation is

    Delta P_(N+3)=-Q_1 P_N,
    Q_1=a x+b y, a=Q_x(0).

There is no contribution Q_0 P_(N+1), since the latter vanishes. A particular homogeneous polynomial for the x part is

    -ca/2 * r^(N+3) [sin((N+1)theta)/D_+ + sin((N-1)theta)/D_-],
    D_+=(N+3)^2-(N+1)^2=4(N+2),
    D_-=(N+3)^2-(N-1)^2=8(N+1).

For the y part it is a linear combination of cos((N-1)theta) and cos((N+1)theta), hence EVEN in theta. The most general homogeneous solution adds r^(N+3)[c_1 cos((N+3)theta)+c_2 sin((N+3)theta)]. At +/-pi/3 its sine term is zero and its cosine term has equal values. Thus neither the y-part nor the added harmonic polynomial can cancel unequal odd boundary values of the displayed x-part. Their difference is a nonzero multiple of

    ca sin(pi/3) [1/D_+-1/D_-],
    1/D_+-1/D_-=N/[8(N+1)(N+2)]>0.

Both boundary values can vanish only if a=0. This is a jet necessity for EVERY possible finite first degree N, not a computation only through one fixed low order. It uses no analytic continuation through a physical solid. Jets of smooth true-side extensions suffice.

## Original circular cap geometry and the actual common fluid

Use normalized rho,z and the upper cap of B1-SHELL/v1. Its two circles have centers (3/4,5) and (5/4,5), common radius 1/2, upper intersection

    q=(1,5+a),  a=sqrt(3)/4.

The complete rings in a sufficiently small neighborhood are actual whole walls of their respective materials. The common exterior sector contains the path rho=1, z>5+a to z>11/2 and then infinity. Thus it is the ACTUAL accessible common fluid E. Under equality of complete far fields, U1=U2 there. Near q each field is smooth to its own wall; the two smooth jets agree as limits from E. Consequently one common jet solves the Helmholtz equation and vanishes on both actual cap arcs. No own-domain extension as a Helmholtz solution through material is used.

The following argument does not assume that a reprofile elsewhere preserves axisymmetry. It only requires that the complete rotational collar of both original caps and this access to infinity remain intact.

## All azimuthal modes, with the exact gauged potential

On the local rotational collar form each azimuthal Fourier component U_m(rho,z). Each is smooth to its own wall and satisfies

    (partial_rho^2+rho^-1 partial_rho+partial_z^2+1-m^2/rho^2)U_m=0.

Set W_m=sqrt(rho) U_m. Its two-dimensional equation is

    (partial_rho^2+partial_z^2+V_m)W_m=0,
    V_m=1+(1/4-m^2)/rho^2.                          (C1)

Near q write w=(rho-1)+i(z-5), and introduce the exact conformal coordinate

    zeta=(w-i a)/(w+i a),
    w=i a(1+zeta)/(1-zeta).

The two circles pass through w=+/-i a, so they become the two straight lines arg zeta=+/-pi/3. This may also be checked directly from their tangent directions: the map's differential at q rotates by -pi/2, and both image curves are lines because a circle through the pole maps to a line. The common accessible sector maps to the sector between those rays containing positive real zeta.

The new potential is Q_m(zeta)=|dw/dzeta|^2 V_m(rho(zeta)). On the real zeta-axis rho=1 exactly. Since |dw/dzeta|^2=4a^2/|1-zeta|^4,

    Q_m(0)=4a^2(5/4-m^2),
    partial_x Q_m(0)=16a^2(5/4-m^2)
                     =3(5/4-m^2) !=0 for all m in Z. (C2)

This includes arbitrarily large positive and negative m. The value is never zero because no integer square is 5/4.

## Finite-order justification and physical conclusion

If a Fourier component were nonzero in the one-sided collar, reconstruct U_m(rho,z)exp(i m phi), a genuine smooth local three-dimensional Helmholtz solution zero on that cap wall. A nonzero real component after a fixed complex rotation has finite boundary vanishing order by the fully read finite-order lemma in inputs/c108/C033/EXPOSED_COMPONENT_COMPLETE.md. Its proof uses the harmonic lift and signed boundary frequency inequality, and does not assume analytic wall or nonzero first normal derivative. The azimuthal exponential is nonzero, so the same finite first order exists in the rho,z variables. Multiplication by sqrt(rho) and the regular conformal coordinate preserve finiteness. The common jets from E then satisfy the preceding two-line lemma, contradicting (C2).

Therefore every Fourier component is zero on a smaller common rotational collar. Fourier completeness on each actual circle makes U1 zero there. Interior unique continuation through its own connected exterior forces U1=0. The original field U1=exp(i z)+O(1/r) at infinity excludes this. Hence the exact original cap collar itself obstructs equal complete unit-plane responses, even for finite changes away from the collar that preserve its own-fluid neighborhoods and accessible common sector.

The actual full nonzero plane supplies the last contradiction; there is no freely selected standing-wave field. No assertion follows when the caps themselves change, when the full rotational collar is lost, or when the purported common sector is hidden. In particular v2 deliberately changes the caps to ellipses at a right angle and is not excluded by this calculation.

## Counterchecks and precise evidence status

For constant Q on a straight pi/3 sector, a regular separated solution J_N(sqrt(Q)r)sin(Ntheta) with N divisible by 3 satisfies both zero rays; Q_x=0 as required. For Q=0 the homogeneous r^3 sin(3theta) is another check. Thus the argument has not falsely ruled out all rational-angle nodal sectors. Conversely, C2's nonzero derivative is created by the ACTUAL circular collar and gauged Helmholtz potential; it is not a generic angle-only obstruction.

All-order here means that no finite vanishing order survives, using a separate finite-boundary-order theorem. It does not mean that a truncated Taylor polynomial has been identified with the whole field. This remains an AUTHOR calculation. The original v1 pair was already excluded by the old thin-pocket screen; broader finite fixed-collar coverage and its nearest-prior classification are for M/E to assess. No whole-CB or full matching claim is made.

Reproduction: independently compute the homogeneous polynomial boundary difference, the Mobius map and C2, then verify actual common-fluid access and the finite-order premise. There is no numerical script or finite modal cutoff.
