# Complete proof of new extension (E)

The entire submitted proof of (A)-(D) is appended as an exact dependency below. The following proof adds a physical objective test; it does not use the first verifier verdict as a premise. All boundary normals, fields, shape charts and the full outgoing DtN block are those already defined. In particular B and N are fixed while C moves.

## E1. Exact complete objective Hessian

The actual normal trace G is smooth under every fixed smooth normal-graph direction. Since Q is fixed and orthogonal, stationarity and the C2 expansion give

    J'(0)=<z,J1(rho)>_R=0,
    J''(0)=||Q J1(rho)||^2 + <z,J2(rho)>_R,     z=QG(0).       (E1)

The adjoint statement (A), proved in dependency section4, gives Re(gq_z)=0 on Xi. On V choose a smooth phase of the nonzero g, and put b=-i q_z/conjugate(g), which is real by that condition. This division is local only; no conclusion is made at zeros of g. By dependency section5,

    H_z(rho):=<z,J2(rho)>_R
             =2 Re integral_C rho q_z Lambda_CC(rho g).      (E2)

The curvature term was canceled by actual stationarity, not omitted from the physical derivative. Every B and C interaction remains in Lambda_CC. A second normal acceleration would add a first derivative, also invisible at stationarity.

## E2. Full symmetric operator, including the diagonal

Let Rop and Iop be the real and imaginary kernel parts of Lambda_CC. Dependency section2 proves that Rop is a real, bilinearly symmetric classical pseudodifferential operator of order1 with principal symbol r_1=-|xi|, and Iop has a smooth symmetric real kernel. Localize inside V; kernels involving disjoint cutoffs are smooth. Write g=u+i v with real boundary functions u,v, and use M_f for multiplication. Expanding (E2) and symmetrizing gives H_z(rho)=integral rho A rho with

 A = M_v[M_b,Rop]M_u-M_u[M_b,Rop]M_v
     -M_(bu)Iop M_u-M_u Iop M_(bu)
     -M_(bv)Iop M_v-M_v Iop M_(bv).                         (E3)

To check the first line without losing a diagonal term, expand it as

 M_(bv) Rop M_u+M_u Rop M_(bv)
 -M_(bu) Rop M_v-M_v Rop M_(bu).

Its quadratic form is precisely twice integral rho b[v Rop(u rho)-u Rop(v rho)]. The four Iop terms similarly equal minus twice integral rho b[u Iop(u rho)+v Iop(v rho)]. Thus (E3) is an operator identity for the quadratic form, not just an off-diagonal kernel calculation. The radiation term is retained and is smoothing.

Set T=[M_b,Rop]. Because multiplication commutes,

    M_v T M_u-M_u T M_v = M_v[T,M_u]-M_u[T,M_v].              (E4)

Two commutators therefore lower the order from1 to-1. In particular any order0 or lower symbol of Rop contributes only order-2 or lower in (E4). There is no uncanceled order0 multiplication term.

Here are the leading-symbol calculations, with their convention explicit. In a local chart use left quantization with kernel exp(i(x-y) dot xi)/(2pi)^2. Taylor expansion of a multiplier a(y) about x in the oscillatory integral gives

    sigma([Op(t),M_a])_(m-1)=(1/i) partial_xi t_m dot da.

The remainder has order m-2 by the next Taylor term and integration by parts in xi. This establishes the commutator rule being used rather than requiring an extra inverse theorem. For T=[M_b,Rop],

    t_0=i db dot partial_xi r_1=-i db dot xihat.

Consequently the order-1 symbol of (E4) is

    [u db dot (I-xihat tensor xihat)dv
       -v db dot (I-xihat tensor xihat)du]/|xi|
      =R^2[db dot dtheta-(db dot xihat)(dtheta dot xihat)]/|xi|,
                                                                  (E5)

since u dv-v du=R^2 dtheta. Calculations at a geodesic frame prove the invariant surface-metric formula. The smoothing Iop terms do not change (E5). In tangent dimension2, with tau a unit vector perpendicular to xi, (E5) equals R^2 db(tau)dtheta(tau)/|xi|. This confirms both the sign and the coefficient.

## E3. A genuine real physical descent direction

If the two covectors are nonparallel, their product is negative in some direction tau. If they are negatively parallel and dtheta!=0, it is likewise negative in any direction not orthogonal to dtheta. Pick the perpendicular cotangent direction xi and shrink to a chart on which the symbol remains strictly negative at the nonzero differential of a smooth real coordinate phase psi. Choose a nonzero real smooth bump chi supported compactly in that chart and set rho_n=chi cos(n psi).

The B/C cross map J1 has a smooth kernel: multiply the fixed smooth g by rho, solve the full exterior Dirichlet problem, and restrict the normal derivative to separated B. This is exactly the separated smoothing assertion of dependency section1; it does not neglect multiple scattering. Repeated integration by parts against exp(plus or minus i n psi), whose phase has no critical point on the support, gives ||QJ1(rho_n)||=O(n^-L) for every L. Finite-rank Q changes neither smoothness nor this bound.

For the localized operator A of order-1, its full classical symbol and the same oscillatory Taylor expansion give

    A(chi exp(i n psi))
      =exp(i n psi)[n^-1 a_-1(x,dpsi)chi+O_L2(n^-2)].

This formula can be obtained by splitting its kernel into a diagonal chart and a smooth remainder, shifting the Fourier variable by n dpsi, and using the first symbol Taylor term. The compact support and |dpsi|>0 bound make the remainder uniform on this one chart. For a general coordinate phase the stationary-phase expansion gives the identical leading term; a linear coordinate phase suffices here. The symbol a_-1 in (E5) is real and even in xi. Pairing the two signs in cos, with cross terms removed by integration by parts, yields

    H_z(rho_n)=(1/(2n)) integral chi^2 a_-1(x,dpsi)dS+O(n^-2).

The leading integral is strictly negative. Equation(E1) is therefore negative for all sufficiently large integers n. Choose ONE such finite n, and fix rho=rho_n. C2 Taylor expansion of the ACTUAL physical objective, together with J'(0)=0, now gives

    J(C_(t,rho))=J(C)+(t^2/2)J''(0)+o(t^2)<J(C)

for every sufficiently small t!=0 of either sign. Since rho is a fixed smooth compactly supported real function, those graphs are embedded and arise from an ambient diffeomorphism fixing B and infinity, as in dependency section3. All original topology, components, radiation and unit-plane normalization remain intact. The required smallness of t may depend badly on n; no quantitative nonlinear inverse or iterative convergence is asserted.

## E4. Necessary phase-lock at a positive-residual local minimum

A C-infinity local minimum admits every sufficiently small t rho along each fixed smooth rho. It therefore cannot have a point with a negative direction in (E5). In a two-dimensional real tangent plane, the eigenvalues of sym(db tensor dtheta) are

    (db dot dtheta plus or minus |db||dtheta|)/2.

Nonnegativity in all directions, when dtheta!=0, is equivalent to db=lambda dtheta with lambda>=0 (including db=0). At a phase-regular point, use theta as one coordinate. The relation annihilates derivatives of b along the other coordinate, so locally b=beta(theta), beta'=lambda>=0. No assertion about a global single-valued phase or passage through zeros of g is made. This proves exactly(E).

## E5. Physical scope and first remaining implication

This is a test of the complete actual objective, not a scalar inclusion-order conjecture. In the shell setting J=0 has the exact interface proved in dependency section8, with every old A and C wall retained. Nevertheless (E) leaves the monotone variable phase-lock unresolved and supplies no compactness, uniform step size, common inverse or attained zero. A no-positive-local-minimum statement would itself still not guarantee existence of a minimizing admissible geometry. No original uniqueness/counterpair conclusion follows. The separately saved local Cauchy hostile example and global flux tests are AUTHOR_RESEARCH, not parts of this submitted assertion or proof.

The only pseudodifferential inputs are the full local DtN construction and shape regularity already proved in the appended dependency. The new commutator and oscillatory-test computations are supplied above. No numerical truncation, formalized opaque bridge, old verdict or private unavailable proof is used.
