# Bounded physical focal-length follow-through

AUTHOR_RESEARCH in response to M's final focal-length test. The base pair is STILL J034/v1: c=2, t1=5/4, t2=3, physical k and d fixed. Only a real tangent deformation at that pair is considered. There is no numerical evaluation, new base geometry, adjustable incident coefficient or dropped angular tail.

## 1. Two explicit real wall directions

At fixed t, changing focal half-distance c changes the whole spheroid by dilation y->(1+dc/c)y. Its normalized normal speed per unit dc is

    v_c,t=(y/c).nu=t sqrt(t^2-1)/sqrt(t^2-mu^2)=c t/M_t.

Thus its multiplication weight in file001 is

    w_c,t=v_c,t/M_t=t(t^2-1)/[c(t^2-mu^2)].                (24)

This is a specific smooth REAL nonconstant wall control, not an independent spectral weight. To test a genuine change of spheroid shape, rather than dilation alone, simultaneously set dt/dc=-t/c, keeping the physical polar semiaxis c t fixed. Its normal speed is

    v_shape,t=v_c,t-(t/c)M_t
       =-c t(1-mu^2)/[(t^2-1)M_t].                       (25)

It fixes the poles and shrinks the equatorial semiaxis. At the base this is a legitimate nonconfocal departure. Both members may take their corresponding (25), or one may move while the other stays fixed. Normal ambient extensions are confined to the fixed enclosing region as in the task.

These directions have finite explicitly controlled strong cost on the fixed walls. For example with delta_t=(t-1)/2, the function in (24)'s numerator expression for v_c is holomorphic on every complex mu disk of radius delta_t centered on [-1,1], and |v_c|<=t sqrt(t^2-1)/delta_t there. Hence its r-th profile derivative is at most r! t sqrt(t^2-1) delta_t^(-r-1), 0<=r<=7. Composition with the fixed smooth sphere parametrization bounds its C^{6,1/2} norm by a fixed chart constant times the sum of these bounds. The analogous bound for M_t in (25) is obtained on the same disks. This pays strong smoothness and identifies the normalizing divisor; it does NOT give a useful positive gain or a nonlinear step.

## 2. Full angular and original-source variation

Write dot for d/dc at fixed t. Use the real orthonormal S_n(c,mu), S_n(c,1)=s_n(c)>0, and define

    V_mn=int_-1^1 mu^2 S_m S_n dmu,
    dot(lambda_n)=2c V_nn,
    K_mn=<S_m,dot(S_n)>=2c V_mn/(lambda_n-lambda_m), m!=n,
    K_nn=0, K_mn=-K_nm,
    dot(s_n)=sum_(m!=n) K_mn s_m.                         (26)

Angular eigenvalues are simple in the axial regular problem, as reconstructed in the full T025 source; no three-dimensional shell simplicity is assumed. K vanishes between opposite parities but includes ALL same-parity couplings.

The original source is reprojected, not held artificially fixed:

    dot(I_n)(xi)=int [i xi mu exp(i c xi mu)S_n(mu)
                              +exp(i c xi mu)dot(S_n)(mu)]dmu. (27)

The first term in (27) is the fixed physical plane evaluated on the moving coordinate surface; it is not a new physical illumination. Differentiating the exact I_n=s_n(H_n-epsilon_n conjugate(H_n))/(i c) gives the same source variation, including dot(s_n) and the c-dependent outgoing radial solution. Replacing (27) by a frozen incident modal vector would change the problem.

Let f_jn=4 pi i s_n(1-epsilon_n r_jn), r_jn=exp(-2i delta_jn). The full derivative for motion of member j is

    dot(f_jn)=4 pi i dot(s_n)(1-epsilon_n r_jn)
                      -8 pi s_n epsilon_n r_jn dot(delta_jn),
    dot(F_j)=sum_n [dot(f_jn)+sum_m K_nm f_jm]S_n.          (28)

For one-wall motion, the second term in (28) contributes to the paired derivative and CANNOT be omitted. For common focal variation of both walls only, it is K R and its real inner product with R is zero, by real skew symmetry. This cancellation does not remove the source endpoint derivative dot(s_n).

## 3. Actual complete paired energy, including the source term

For common c variation at fixed t1,t2 the exact full derivative is

    dot(E_y)=64 pi^3 sum_n [2 s_n dot(s_n) sin^2(Delta_n)
                  +s_n^2 sin(2Delta_n)(dot(delta_2n)-dot(delta_1n))]. (29)

Here Delta_n=delta_2n-delta_1n. For the concrete shape directions (25), the last factor is instead

    Z_n=dot(delta_2n)-dot(delta_1n)
            -(t2/c) partial_t delta_n(t2)+(t1/c) partial_t delta_n(t1). (30)

The full source term, after inserting all the off-diagonal basis derivatives, is

    T_source=2 sum_(n<m) s_n s_m K_mn
                       [sin^2(Delta_n)-sin^2(Delta_m)].    (31)

This is a concrete unpaid term, not a hidden unspecified constant. Positive dot(lambda_n) only controls V_nn. It determines neither the off-diagonal signs K_mn in (31) nor the differences of the actual sin-squared phases. No valid replacement of (31) by a diagonal positive average has been found. The complete series is retained: the differentiated actual smooth forward map and the fixed-c spectral projections justify (29); rapid actual residual coefficients and smooth bounded-potential perturbation justify the paired form (31). No finite head is being equated to this derivative.

## 4. The radial frequency-looking term is also a physical complex term

The frequency of the physical PDE remains one in y (and k in x). c changes geometry and the separation parameter. Put ell_n=H_n'/H_n, z_n=dot(ell_n). Differentiating the exact radial equation gives

    [P H_n^2 z_n]'=-(2c xi^2-dot(lambda_n))H_n^2.          (32)

On the actual finite interval [t1,t2], (32) reads

    P(t2)H_n(t2)^2 z_n(t2)-P(t1)H_n(t1)^2 z_n(t1)
          =-int_t1^t2 (2c xi^2-2c V_nn)H_n(xi)^2 dxi.

All z_n are fixed by the differentiated outgoing solution at infinity, with its e^(i c xi)/xi normalization. They are not selectable end data. Although 2c(xi^2-V_nn)>0 for xi>1, the integral contains H_n^2, NOT |H_n|^2. Replacing it by a positive modulus square is the exact false substitution that would manufacture a sign for (30). Equivalently,

    dot(Delta_n)=int_t1^t2 [1/(P|H_n|^2)
                  -2c Re(dot(H_n)/H_n)/(P|H_n|^2)] dxi.   (33)

The amplitude derivative in (33) has no proved favorable sign. A positive Hellmann-Feynman eigenvalue derivative cannot remove it.

## 5. Applying this specifically to the exceptional normal-product branch

For the single physical member t, let E_self=||F_t||^2/2 and eta_n=delta_n-n pi/2. Optical reciprocity, or substitution of g=conjugate(F_t), gives the exact full shape identity

    E_self'[v]=-8 pi^2 int_Gamma v Im(q_t q_t,-) dS.

Thus the dilation direction (24) is precisely

    partial_c E_self=-16 pi^3 c P(t)
          int_-1^1 w_c,t(mu) Im[Q_t(mu)Q_t(-mu)] dmu.     (34)

Its direct modal derivative is

    partial_c E_self=64 pi^3 sum_n
              [2s_n dot(s_n) sin^2(eta_n)
                          +s_n^2 sin(2eta_n)dot(delta_n)]. (35)

Equations (34) and (35) agree only with the original-source and basis terms retained. If the exceptional branch Q Q_- is real holds, both sides are zero, as are their fixed-polar-axis combinations. The focal derivative therefore supplies a new weighted test beyond the constant moment, but the exact attempted signed conversion still contains (31)'s analogue with eta_n and the complex radial term (32)/(33). Neither has been bounded with a strict sign. The identity alone does not contradict the exceptional branch.

## Final boundary of this bounded test

This follow-through tested specific real spheroidal and nonconfocal tangent velocities on the SAME pair, fully reprojected the original source and basis, and substituted the physical radial parameter equation. It did not produce a paid signed form. The first unpaid focal term is the off-diagonal source contribution (31), coupled to the complex radial response (32); discarding either would change the derivative. Even a nonzero derivative would still need its ratio to the displayed strong norm and the common nonlinear/geometry budget.

No type-only theorem, arbitrary testing source, new geometry, numerical evaluation or reviewer acceptance was substituted for that physical inequality. This concludes the requested bounded focal-length attempt at a concrete mathematical boundary; the overall first open arrow remains a useful complete real response estimate on J034/v1.
