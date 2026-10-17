# R005 B M009: complete exterior continuation and the renormalized physical flux

Status: AUTHOR_RESEARCH. This is a further actual-source calculation after M007-M008, not an angular regularity claim or a uniqueness proof.

## 1. Scope and dependencies

Keep M007's actual strictly nested two-wall geometry, every annular resonant mode, source normal and single-layer sign, and the exact distributional incident definition. No new wall, physical illumination, density optimization, or matching problem is introduced. The standard Fourier transform on tempered distributions is used below with its local support argument supplied explicitly. The complete fixed I/ATOMIC_SOURCE_EXTENSION and A/PHYSICAL_REGULARITY_BOUNDARY bodies bound the possible conclusions: even bounded global physical extensions can have nonsmooth incoming measures.

## 2. Finite-dimensional continuation eventually stabilizes, without a radius estimate

Choose increasing circles C_(R_j) exhausting the plane and enclosing D_+. Let E_(R_j) be exactly the continuation subspaces defined in M007: phi in the full E whose same germ extends as a Helmholtz H1 solution to B_(R_j) minus cl(D_-), with zero inner wall trace. They form a decreasing sequence of vector subspaces of the finite-dimensional E. Hence there is j0 such that

    E_(R_j)=E_(R_j0) for every j>=j0.                      (2.1)

This is equality of subspaces, not only of their dimensions: inclusion and equal finite dimension imply equality. For a member phi of this stable subspace, the extensions to all these disks agree on overlaps by unique continuation from A. They therefore glue to a unique smooth Helmholtz solution U_phi on all G_-, zero on Gamma_-. Conversely any such global solution gives a member of every E_(R_j). Thus the stable space is exactly E_ext, the space of globally extendable annular eigenfunctions.

No effective j0, distance-to-singularity estimate, or assertion that E_ext=E is obtained. In particular the stabilization cannot be used to silently continue an arbitrary eigenfunction across a merely smooth outer wall.

For N>=0 let E_poly,N consist of phi in E_ext satisfying |U_phi(x)|<=C_phi(1+|x|)^N. These spaces are increasing. Their union E_poly has a finite basis, so all its basis elements belong to one E_poly,N0. Therefore E_poly=E_poly,N0 for some finite N0. This is only a uniform polynomial order for a finite space already known to have polynomial growth; it supplies no angular smoothness.

## 3. Exact correspondence between polynomial exterior extensions and incident distributions

Every g in the actual relative kernel K gives U_g=P_g-S q_g with polynomial growth: a distribution of angular order N acts on exp(ik omega dot x) with a bound C(1+|x|)^N, and the compact-wall outgoing layer is O(|x|^(-1/2)). Hence its restriction phi lies in E_poly.

Conversely let phi in E_poly, let U=U_phi, and let q=partial_nu- U on the inner wall. Define on the whole plane, distributionally,

    P=1_(G_-) U+S_-q.                                   (3.1)

The zero trace of U gives L(1_(G_-)U)=q delta_Gamma-, while L(S_-q)=-q delta_Gamma-. Thus LP=0. Interior elliptic regularity makes P smooth across the original wall. In the inner material P equals the original interior layer; outside it equals U+S_-q. The polynomial bound on U and the outgoing decay of the layer make P tempered.

Take its tempered Fourier transform. The equation gives (k^2-|xi|^2) P_hat=0, so P_hat is supported on the circle |xi|=k: away from that circle divide a compactly supported test function by the nonvanishing multiplier. Near the circle use coordinates t=|xi|^2-k^2 and theta. The equation t P_hat=0 rules out every normal derivative of delta(t). To verify this directly, choose a cutoff chi(t)=1 near t=0; subtract chi(t)psi(0,theta) from any test function psi. The difference is t times a smooth test function near the support and is killed by P_hat. Hence P_hat depends only on the trace psi(0,theta), which defines a distribution on the angular circle. Fourier inversion, absorbing its fixed radial Jacobian and transform constant into g, yields exactly

    P(x)=<g(omega),exp(ik omega dot x)>,  g in D'(S1).      (3.2)

Uniqueness follows either from the Fourier support representation or M007's every-index regular Bessel expansion. Now U=P_g-S_-q is the actual outgoing scattering solution, with its actual normal source. Its restriction to A is phi and it vanishes on both walls. Thus g belongs to K.

Consequently

    K is isomorphic to E_poly,                           (3.3)

with the full two-wall Cauchy relation retained. This gives an exact global meaning of the range intersection, beyond smoothness on a single finite circle. It does not identify polynomially bounded Herglotz distributions with smooth densities or with L2. The previously read actual finite-atomic example already lies in the bounded subspace E_poly,0.

## 4. The complete flux identity does not use divergent incoming norms

Fix a physical circle of radius R enclosing the inner material. Use every signed integer m. Write the convergent exterior expansion

    U(o+r e_theta)=sum_m [a_m J_m(kr)+c_m H_m^(1)(kr)]e^(im theta),
    a_m=i^m <exp(ik omega dot o)g,exp(-im beta_angle)>.

The a_m have polynomial growth, whereas the outgoing source coefficients c_m are rapidly decaying. On a circle strictly enclosing the source, the scattered-field series and its differentiated series converge. Write F_g^o(omega)=exp(ik omega dot o)F_g(omega) for the far field relative to center o, and g_o=exp(ik omega dot o)g for the incident distribution there. Its angular far field in the original normalization is

    (F_g^o)_m=-4i i^(-m)c_m,  c_m=(i/4)i^m(F_g^o)_m.      (4.1)

Indeed H_m^(1)(kr) has leading factor sqrt(2/(pi kr))exp(i(kr-pi/4-m pi/2)), while the original Green convention uses exp(i(kr+pi/4))/sqrt(8pi kr) times F. This fixes both the factor four and the phase.

For a single radial mode aJ+cH, the real Bessel Wronskian gives

    Im[overline(aJ+cH) partial_r(aJ+cH)]
       =2/(pi R) [|c|^2+Re(overline(a)c)].                (4.2)

The pure J term is real. The cross term is (J partial_r Y-Y partial_r J)Re(overline(a)c), which has the displayed sign. Integration around the full circle yields

    Im integral_(C_R) overline(U)partial_r U ds
       =4 sum_(m in Z) [|c_m|^2+Re(overline(a_m)c_m)].     (4.3)

The right side converges absolutely because c_m is rapidly decreasing and a_m grows at most polynomially. Green's identity in the region between the inner wall and C_R makes the left side zero. With (4.1), and the appropriate phase-shifted incident distribution for center o, this is precisely

    Im <F_g,overline(g)>=1/(8pi) integral_S1 |F_g|^2 dtheta.            (4.4)

Here the left pairing is the extension of integral F_g overline(g) by duality; at g=delta_d it is F_g(d). Equation (4.4) is the exact physical optical identity, not a new estimate.

For the single atom, a_m has constant modulus. The formal separate sums of squared incoming Hankel amplitudes and outgoing Hankel amplitudes are both infinite. Worse, replacing J_m by (H_m^(1)+H_m^(2))/2 and summing either incoming or outgoing piece separately at a fixed radius need not converge. Equations (4.2)-(4.3) avoid that operation: they retain J plus the actual outgoing source until the finite, absolutely convergent cross terms have been formed. A proof using a finite incoming angular L2 norm would delete the original delta.

## 5. What a second zero wall adds to this quadratic form

For a common-data input, U is zero on Gamma_+ as well. Green's identity across the annulus also gives zero imaginary flux, so (4.3) remains the same identity. It supplies no second strictly positive quantity: it was already forced by the original inner obstacle alone.

More generally, for any Helmholtz test solution V defined across the annulus, with no imposed zero trace, Green's second identity gives

    integral_(Gamma_+) V overline(q_+) ds
      -integral_(Gamma_-) V overline(q_-) ds=0.             (5.1)

The normals are the two material-to-fluid normals; their relative minus sign is the annular orientation. Translation and rotation probes specialize (5.1) to the already known pressure or torque equalities. Choosing V to be a plane tests the equality of the complete radiation transforms. None of these tests turns the source form into a positive zero norm on the annular eigenspace. M008 gives the exact nonzero boundary traces obstructing that attempted identification.

This calculation does not count old pressure, magnetic gauge, or unitarity as new exclusion progress. Its role is to locate the first invalid quadratic-form step while retaining the actual distributional input and every mode.

## 6. A compatible narrow formulation and its unresolved content

One may restrict attention to those members of K that are a finite atomic measure plus a smooth density. The original delta_d and its actual time reverse belong to this class if delta_d belongs to K. In a finite-dimensional subspace of this class, a finite basis has a finite union of atomic supports, so atom coefficients at each direction are well-defined linear functionals. No domination of a joint distribution by marginals is involved.

On the real physical subspace U=overline(U), M008 says Tg=g. Therefore its coefficients at opposite atomic directions are complex conjugates, since the correction in Tg is smooth. For the actual real phases of a hypothetical single-plane common field,

    g_u=(delta_d+T delta_d)/2,
    g_v=(delta_d-T delta_d)/(2i),

the coefficients at d are respectively 1/2 and -i/2, while those at -d are 1/2 and i/2. Thus the real atom-amplitude map at d has real rank two. A source-specific theorem bounding this rank by one on the actual two-wall polynomial-extension space would exclude the prescribed atom and would be compatible with the old one-dimensional finite-atomic physical example.

No such rank bound follows from (2.1), (3.3), or (4.4). It is a sharpened form of the unresolved source-phase/range constraint, not a proved new premise. Generic finite dimension, actual boundedness, the full optical identity and the actual antilinear involution allow real rank two at the level of the derived algebra. Claiming the rank bound here would simply rename the unpaid arrow.

## First unproved arrow and reproduction

The first unproved arrow is still the disjointness of the actual two-wall range C_R(E_R) from the COMPLETE unit single-atom source sequence in M007, equivalently p|D_+ notin Acal(E). No regularity conclusion or original-target exclusion is asserted.

Reproduce the descending-space stabilization, the compatible continuation gluing, the zero-extension distribution signs, the local tT=0 Fourier argument, the signed-mode Wronskians and the original far-field normalization. These are exact calculations; there is no numerical experiment or new physical counterexample. All author claims remain unverified by a nonauthor review.

Terminal verdict: CHECKPOINT.
