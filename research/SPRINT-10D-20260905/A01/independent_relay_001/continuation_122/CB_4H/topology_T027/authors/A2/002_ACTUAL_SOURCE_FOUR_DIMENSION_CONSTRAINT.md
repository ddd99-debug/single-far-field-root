# A2 finite nested compensation: actual-source spectral constraint

CLAIM_ID=A2-NESTED-SOURCE-RANK-001, version 001. Author proof candidate, not independently reviewed, NOT_SUBMITTED to the known-denied verifier. This is a necessary constraint on the SAME torus family, not a CB terminal theorem or an existence result.

## Statement and exact hypotheses

Fix the original k>0, d=e3 and p=exp(ikz), coefficient one; L=4/k. Let

    D_j={(rho,phi,z):(rho-L)^2
           +(z-z0-b_j cos(3(phi-tau_j)))^2<a_j^2},

with REAL b_j,tau_j, a_j>0, a_j<L, the SAME z0, and

    a2-a1>A_delta,
    A_delta^2=b1^2+b2^2-2b1 b2 cos(3(tau2-tau1)).

These are finite strictly nested full materials, D1 compactly contained in D2. The comparison shell Omega=D2\closure(D1) is connected and smooth. Each actual U_j=p+s_j lives only on its own exterior, has zero values on its whole wall, and has outgoing s_j. Suppose their complete complex far fields agree.

Define the Euclidean isometries

    C(rho,phi,z)=(rho,phi+2pi/3,z),
    S(rho,phi,z)=(rho,phi+pi/3,2z0-z).

On C-invariant functions S acts as an involution, since S^2=C. Let E_+ and E_- be the REAL spaces of Dirichlet eigenfunctions at k^2 of the actual Euclidean shell Laplacian, with v composed with C=v and v composed with S=+v or -v respectively. Then

    dim_R E_+ >= 2,       dim_R E_- >= 2.                 (A2.1)

In particular k^2 must have multiplicity at least FOUR even within the C3-invariant shell spectrum. All angular orders in that symmetry sector remain. Simple shell resonance, a two-dimensional total shell eigenspace, or one real eigenfunction in either of these two sectors cannot realize this finite compensation mechanism.

There is also a sharper SOURCE condition: the two complex normal data zeta_c,zeta_s obtained below from the ACTUAL exterior response must belong to the complexified outer conormal images of E_+,E_- respectively, and their real and imaginary parts must be independent in each image. The dimension count alone is not sufficient.

## Geometry and the same mixed operator

At every phi the two meridian disks are strictly nested exactly under the displayed radius-gap condition. A_delta is max|c2-c1|, since the difference is a single zero-mean harmonic. The formula for R in 001 gives Omega as a smooth positive-width annulus bundle, so it is connected and bounded, and no wall is shared.

Both C and S preserve each material, each own exterior, and Omega. Indeed c_j(phi+pi/3)-z0=-(c_j(phi)-z0). In the c1 coordinates of 001, S sends (r,chi,phi) to (r,-chi,phi+pi/3); the exact R graph has the same symmetry. The operator and measure are precisely

    H=partial_r^2+r^-1 partial_r+r^-2 partial_chi^2+rho^-1 Y
          +rho^-2(partial_phi-c1' Z)^2,
    dx=r rho dr dchi dphi.

The c1'' and (c1')^2 terms, both zero walls, and the actual outer response are retained. Since S,C are actual Euclidean isometries, their pullbacks commute with the actual Laplacian and preserve H_0^1(Omega); this is not an assertion that individual Fourier blocks decouple.

## Derivation of two fields from the one fixed incident plane

All-mode Rellich and continuation imply U1=U2 throughout G2. This is legal here because of strict nesting and connected G2. No field is evaluated through its own solid.

On its OWN exterior set W_j=e^(-ikz0) U_j, and define

    V_c,j(x)=[W_j(x)+W_j(Sx)]/2,
    V_s,j(x)=[W_j(x)-W_j(Sx)]/(2i).                       (A2.2)

Sx is in the same own exterior whenever x is. These are determined linear combinations of the actual original-p response, not independent physical loads or new adjustable illumination. Their incident parts are exactly

    h_c(x)=cos(k(z-z0)),       h_s(x)=sin(k(z-z0)).

Their scattered remainders are outgoing, because rigid isometries preserve outgoingness. Each vanishes on its own ENTIRE wall. Forward uniqueness gives C-invariance of U_j and hence of both fields in (A2.2); therefore V_c,j composed with S=V_c,j, V_s,j composed with S=-V_s,j. The assumed original-plane equality, transported by S on G2, gives V_c,1=V_c,2 and V_s,1=V_s,2 on all G2.

Consequently v_c=V_c,1|Omega and v_s=V_s,1|Omega are complex Dirichlet eigenfunctions at k^2 of the full shell, of the indicated opposite parities. They vanish on Gamma1 by the inner physical boundary and on Gamma2 by the actual outer equality. They lie in H_0^1(Omega) by smoothness and these full zero traces.

## Nonautomatic source step: two REAL dimensions in EACH sector

We prove that Re v_c and Im v_c are real-linearly independent. Suppose not. Then for some real theta, e^(-i theta)v_c is real-valued (this includes a zero real or imaginary part and also the identically zero case). The imaginary part of e^(-i theta)V_c,1 solves the real Helmholtz equation on connected G1 and vanishes on the open shell. Interior continuation makes it zero on all G1.

At infinity V_c,1=h_c+O(1/|x|). Along x_t=(t,0,z0), where t tends to positive infinity, h_c=1. Reality of e^(-i theta)V_c,1 thus forces sin(theta)=0. Hence V_c,1 itself is real on G1. The scattered remainder V_c,1-h_c is then both real-valued and outgoing.

A real-valued outgoing Helmholtz solution on an exterior has zero far field: on any enclosing sphere its imaginary flux Im integral(conj(s) partial_r s) is zero, whereas its complete outgoing expansion gives k||f_s||_L2(S2)^2. Therefore f_s=0; all-mode Rellich and connected continuation give s=0. It follows that V_c,1=h_c. But h_c cannot vanish on the whole torus wall: at any fixed phi, z-z0=b1 cos(3(phi-tau1))+a1 sin chi ranges over a nondegenerate interval as chi varies, and a cosine has isolated zeros. This contradicts the full physical Dirichlet wall.

Thus Re v_c and Im v_c are independent. For v_s the same proof uses x_t=(t,0,z0+pi/(2k)), where h_s=1. A sine likewise cannot vanish on the entire meridian circle. This proves independence of Re v_s and Im v_s.

The four real eigenfunctions are jointly independent: the first two have S parity +, the second two parity -, and the two eigenspaces intersect only at zero. This proves (A2.1). No assumption about a simple eigenvalue, small dimensions, a nonzero normal derivative everywhere, or spectral genericity has been used.

## The actual source-generated conormal condition

Let nu2 be the material-outward normal on Gamma2 and let

    zeta_p=partial_nu2 U2[p]|Gamma2

be the normal datum of the ACTUAL outer-obstacle coefficient-one plane response, defined by A1/006 or the equivalent exact-DtN variational problem. Normalize zeta=e^(-ikz0)zeta_p. The pullback of a scalar normal datum by S is simply zeta(Sx), because S carries nu2(x) to nu2(Sx). Define

    zeta_c=(zeta+zeta composed with S)/2,
    zeta_s=(zeta-zeta composed with S)/(2i).              (A2.3)

These are precisely partial_nu2 V_c,2 and partial_nu2 V_s,2. Equality on G2 and smoothness from the inner-obstacle fluid imply

    T_+ v_c=zeta_c,      T_- v_s=zeta_s,                 (A2.4)

where T_+/-:E_+/- -> C-infinity(Gamma2;R) is the outer normal trace, extended complex-linearly. Each T is injective: zero outer normal data plus zero Dirichlet data permit weak zero extension across any open outer patch, followed by interior continuation on connected Omega. Thus Re/Im of each zeta_c and zeta_s are independent as real functions.

Equations (A2.3)-(A2.4) retain the ACTUAL exterior source and BOTH wall data. A shell eigenvalue, even one with the four-dimensional multiplicity in (A2.1), does not establish (A2.4). The inner shell normal is simultaneously fixed by V_c,1,V_s,1; the outward shell convention there is -nu1. No free conormal has been substituted at either wall.

## Dependencies and exact scope

Own derivation: the Euclidean symmetry S, the two determined parity fields, and the four-dimensional source count. Read local proofs: C096 Component 1 Lemma 4.1 supplies the fully reconstructed all-mode equality/continuation argument; the elementary real-outgoing flux statement follows from that same full outgoing expansion in the current f normalization s=e^(ikr)f/r. C033 is not needed for this nested theorem, although it was fully read for the initial required screen. Standard smooth elliptic regularity on these explicit smooth boundaries is used in the precise local sense spelled out in C033. There is no imported external paper theorem or acceptance label.

Scope includes finite different b and tau, provided z0 is common and the strict disk-nesting condition holds. It includes arbitrary common-centerline radii. It does not cover unequal z0, nonnested pairs, arbitrary CB, or any geometry lacking the common S symmetry. It does not exclude all multiple eigenvalues and does not compute a response gain or a useful inverse bound. No non-diagonal pair has been produced.

## First unpaid arrow and reproduction

The first unpaid arrow is whether any finite parameters in this SAME nested family can satisfy the actual outer-response range conditions (A2.4), with dim E_+ and dim E_- both at least two. The source is not freely choosable; all polar orders and m in 3Z remain inside those conditions. No nonlinear or solution-tail estimate needed to solve this arrow has been supplied.

Reproduce by checking S^2=C and preservation of the two disk equations; substituting (A2.2); applying the actual far-field equality only in G2; checking the two horizontal rays in the phase argument; and using the full outgoing flux. No floating solve, optimization, interval sweep, shell truncation or formalization was used.
