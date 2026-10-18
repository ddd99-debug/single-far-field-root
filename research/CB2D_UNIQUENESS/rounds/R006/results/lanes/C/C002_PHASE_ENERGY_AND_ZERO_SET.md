# R006/C 002 — Annular phase energy with every zero-set boundary retained

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH. This is the second, distinct physical calculation after C001. It works directly in the actual annular fluid and does not replace the old scalar transfer by a positive Helmholtz form. It gives a positive phase energy and identifies its exact topological carriers. It does not prove M or general N2.

## 1. Objects, statement and actual-source use

Assume the original strict nested equal-data pair. Put A=D_+ minus cl(D_-), and use the SAME U=p+s on the connected exterior G_- and its restriction to A. All boundaries and allowed eigenmodes are unchanged. Set

 Z={x in A: U(x)=0}, rho=|U|,
 j=Im(conjugate(U) grad U),
 E_phase=integral_(A minus Z) |j|^2/|U|^2 dx.             (1)

Then

 0<E_phase<=integral_A |grad U|^2 dx<infinity.             (2)

There is a single real stream function psi on G_- with j=J grad psi. It is constant on each complete zero wall, with values psi_- and psi_+. No equality of these constants is asserted.

For each positive regular value epsilon^2 of |U|^2, put Omega_epsilon={x in A: |U(x)|>epsilon}. This is a compactly contained smooth domain with finitely many boundary components. On it a=Im(dU/U) is a well-defined CLOSED real one-form, even when a has nonzero periods. The exact identity is

 integral_Omega_epsilon |j|^2/|U|^2 dx
                  = integral_boundaryOmega_epsilon psi a.           (3)

As regular epsilon tends to zero, the left side tends to the strictly positive E_phase. All right-side contours around internal zeros, common-zero curves, boundary zero-derivative points and annular topology are retained. No claimed cancellation of those terms is part of (3).

The original single plane enters the strict positivity in (2): a constant-phase U on any open physical fluid region would extend by unique continuation to all G_-, contradicting U=exp(ik d.x)+O(r^-1/2). The PDE and the stream identity by themselves are valid for arbitrary complex Helmholtz fields. The coefficient one fixes U; nonzero scalar multiples would retain the phase obstruction, so this is not a replacement for the complete unit-source normalization.

Dependencies: original problem and its exact radiation; fully read restored R002 I/INTERFACE_CHECK for actual annulus and smoothness; elementary differentiation, Green/Stokes, compact regular level sets and unique continuation proved by harmonic lifting in that read source. No external theorem from native search_003 is imported. It returned no applicable result.

## 2. Stream function with the actual topology

The real potential k^2 gives div j=Im(conjugate(U) Delta U)=0. On either zero wall j=0. With J(x,y)=(-y,x), the one-form j_y dx-j_x dy is closed because its exterior derivative is -div j dx wedge dy.

A large physical circle generates the first homology of the Jordan exterior G_-. Its period is minus the outward flux of j. The divergence theorem in the region between the original inner wall and that circle makes this flux equal to the inner-wall flux, which is zero. Therefore the closed form has zero period on every loop and has a global real primitive psi. Directly, grad psi=(j_y,-j_x), so j=J grad psi. Smoothness of U up to the original wall gives smooth psi there. Since j=0 on each complete wall, psi is constant on each connected wall. This argument does not identify the two constants.

Outside a sufficiently large circle U/p=1+s/p lies in the disk |z-1|<1/2. Hence U has no zeros there and its phase has zero winding on every sufficiently large circle. Its actual phase one-form there is k d.dx+d Im log(1+s/p). This statement uses the same original p and no new input. It does NOT imply zero winding around an inner zero wall: zeros or common-zero components between the walls and infinity must be counted.

## 3. Finiteness and strict positivity

Pointwise |j|<=|U||grad U| wherever U is nonzero, proving the upper bound in (2). Suppose E_phase=0. Then j=0 on every open set where U is nonzero, by continuity. Pick such a disk; U is not identically zero because of its asymptotic. A local logarithm gives j=|U|^2 grad arg U, hence arg U is constant there. Thus Im(exp(-i beta)U)=0 on that disk for one fixed beta. This real Helmholtz solution vanishes throughout connected G_- by analytic continuation.

Along x=t d for large t this would require sin(kt-beta)=O(t^-1/2), impossible along the sequence kt-beta=pi/2+2pi n. This proves strict positivity. No simplicity or multiplicity hypothesis on the annular eigenspace was used. In particular this is different from the indefinite form integral(|grad U|^2-k^2|U|^2)=0, which continues to hold for the SAME annular U.

## 4. Exact level-set identity

Because U=0 on both walls, Omega_epsilon stays a positive distance from them. At a regular value its boundary is a compact smooth embedded one-manifold and thus has finitely many components. Multiple components and holes are allowed. On Omega_epsilon,

 a=(j_x dx+j_y dy)/|U|^2,
 da=0,
 dpsi=(j_y dx-j_x dy).

Therefore

 d(psi a)=dpsi wedge a
          =(|j|^2/|U|^2) dx wedge dy.

Stokes proves (3), with every component given its domain-boundary orientation. Let epsilon decrease through regular values; the domains increase to A minus Z and monotone convergence proves the stated limit. This proof never writes a global phase function unless all its periods have independently been shown zero. It also never discards small contours merely because U vanishes inside them.

If a global single-valued phase alpha is available on a particular Omega_epsilon, (3) can equivalently be integrated by parts as integral_boundary alpha j.nu. Such a rewriting still retains every artificial boundary term; alpha can grow or jump as epsilon tends to zero. Zero Dirichlet data for U do not by themselves justify setting all these terms to zero.

## 5. A paid subcase and its exact boundary

The following is a CONDITIONAL diagnostic of which geometric/topological case this mechanism would close. It is not an added hypothesis in the original target.

Suppose U has no zeros in A and q_-,q_+ are nowhere zero on the two walls. Then U/r extends as a nonzero smooth function in each signed normal collar; at the outer wall the inward collar contributes an additional constant sign, which does not change a winding number. Thus sufficiently small positive level sets form an annulus with boundary curves smoothly approaching Gamma_- and Gamma_+.

Let m be the integer (1/(2pi)) integral a on a counterclockwise generator. It is the same on both such level curves, since da=0 in A. The nonzero q assumption bounds a on the approaching tangent curves, while psi tends uniformly to its constant wall value. Passing to the limit in (3) gives

 E_phase=2pi m(psi_+-psi_-)>0.                            (4)

In particular this actual hypothetical pair cannot have all three properties: no interior zero of U in A, nowhere-zero wall q's, and m=0. Formula (4) supplies an exclusion of that diagnostic branch. It does not establish that a general original hypothetical pair satisfies those properties. Boundary q zeros, arbitrary interior zero sets and nonzero annular circulation remain allowed and are represented by (3).

The zero winding on a large exterior circle does not pay m=0: the intervening zero set of the actual U may change the degree. For isolated nondegenerate zeros, the ordinary degree identity says outer winding minus inner winding equals the sum of their signed indices; nothing proved here gives those indices a common sign.

## 6. Exact toy that tests the remaining circulation branch

This is an abstract annular Helmholtz test, not a physical obstacle-pair construction or substitute source. Fix the same k>0 and an integer m!=0. Choose R1 large enough that k^2-(m^2-1/4)/r^2>=k^2/2 for r>=R1. Solve the real radial ODE

 f''+r^(-1) f'+(k^2-m^2/r^2)f=0,
 f(R1)=0, f'(R1)=1.

It has a next zero R2>R1. A short oscillation proof avoids a borrowed spectral assertion: g=sqrt(r)f solves g''+V(r)g=0 with V>=k^2/2; for omega=k/sqrt(2), the continuous polar angle of (g',omega g) has derivative omega(g'^2+Vg^2)/(g'^2+omega^2g^2)>=omega. The vector never vanishes by ODE uniqueness, so the angle reaches its next multiple of pi in finite distance. Consecutive zeros are simple and f is nonzero between them.

Then u=f(r)exp(im theta) is an exact complex Dirichlet Helmholtz field on R1<r<R2, with nonzero normal derivative at each wall and no interior zeros. Its winding is m and

 j=(m f^2/r)e_theta,
 psi'(r)=m f^2/r,
 E_phase=2pi m^2 integral_R1^R2 f^2/r dr
        =2pi m(psi_+-psi_-)>0.

Thus the positive phase-energy identity is perfectly compatible with the retained resonant annular direction when circulation is nonzero. The field is not the original plane plus an outgoing scatter, so it neither proves nor refutes original N2; it pinpoints why a positivity claim alone cannot delete circulation.

A separate exact local test rejects a proposed same-sign vortex shortcut: u(x,y)=cos(kx)+i sin(ky) solves Helmholtz, and at its simple common zeros the Jacobian determinant is -k^2 sin(kx)cos(ky), alternating sign. This only refutes an inference from local real Helmholtz equations to one sign of vortex index. It is not claimed to have the original incoming condition or closed source walls.

## 7. First unpaid arrow and next genuine input

The remaining main arrow is still full original fixed source -> exclusion of the actual mixed witness or the actual nested pair. This second attack localizes its own missing premise more precisely: one would have to control the circulation and all zero-set contour contributions in (3) from the SAME original source. The original p supplies zero winding at infinity and strict E_phase>0, but not the required topology between a physical zero wall and infinity.

It is invalid to discard the zero-set contours, to call psi_+=psi_- automatic, or to impose zero winding on the annular generator by treating the plane exterior as simply connected. Each would erase a retained possibility. The next useful cross-author input would be a proved continuation/topology statement on the SAME component that controls one of these terms; another formal current or an independent chosen branch would not suffice.

Reproduction: verify div j=0, its single actual period, d(psi a), the actual-plane strictness, the two-wall orientation in (4), and the ODE polar-angle argument. No floating-point evidence, finite-mode truncation, auxiliary physical experiment, whole-problem verifier or nonauthor audit is claimed.

Terminal verdict: CHECKPOINT.

