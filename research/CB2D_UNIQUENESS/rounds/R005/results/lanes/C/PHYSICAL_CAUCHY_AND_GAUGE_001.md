# C / R005 / exact two-wall Cauchy, conformal gauge and time reversal

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH. This is a calculation on the original strictly nested hypothetical pair, not an independent audit or an N2 exclusion. The full source and all resonant kernels remain present.

## Hypotheses and dependencies

Use the complete original problem in data/cb2d/CB2D-R001-20261016.md. Suppose cl(D_-) is contained in D_+ and the original fixed coefficient-one plane p=exp(ik d·x) gives equal complete far fields. Let A=D_+\cl(D_-), U=U_- and q_±=partial_nu± U on the respective walls. The outer trace and derivative agree with U_+ by exterior unique continuation. No hidden-fluid identification is needed in this strict-nesting calculation. R002 I/INTERFACE_CHECK and M004 were read in full; their source signs and full kernel are retained. No new imported external theorem is used below.

## 1. Full source identity and Green tests

The actual zero extensions satisfy W_j=p-S_j q_j. Their difference is w=W_--W_+=1_A U, and distributionally

    (Delta+k²)w=q_- delta_GammaMinus-q_+ delta_GammaPlus.       (1)

The annular outward normal is nu_+ at the outer wall and -nu_- at the inner wall. Since U=0 on both, the second Green formula for any Helmholtz v smooth on cl(A) yields

    integral_GammaPlus v q_+ ds-integral_GammaMinus v q_- ds=0. (2)

This retains both source layers. For entire plane tests, it recovers the common complete F. It does not imply q_-=q_+ or remove the full annular Dirichlet kernel. The interior original relation is S_-q_-=p throughout D_-; the same relation for S_+ holds throughout D_+. These are actual physical-source conditions, not freely assigned densities.

## 2. Conformal stress identity and the missing dilation datum

Define

    T_ij=2 Re(U_i conjugate(U_j))
         -delta_ij (|grad U|²-k²|U|²).

Differentiate and use Delta U=-k²U to obtain div T=0. On a zero wall grad U=q nu, so T n_A=|q|² n_A. For any C1 vector field X,

    integral_GammaPlus X·nu_+ |q_+|²
      -integral_GammaMinus X·nu_- |q_-|²=integral_A T:DX.       (3)

If X is conformal in the plane, sym DX=(div X)I/2 and tr T=2k²|U|². Hence

    signed wall pressure=k² integral_A div X |U|².             (4)

Translations and rotations give zero. These are reused conservation identities, not claimed as new discoveries. Dilation X=x gives 2k² integral_A |U|²>0. A nonzero annular U follows from exterior continuation and p+O(r^-1/2) at infinity. Equality of F at one frequency supplies no identity that deletes this positive volume term. A frequency derivative of scattering data has not been given. Thus the tempting stress closure fails at precisely that missing implication.

## 3. The nowhere-zero incident gauge retains an indefinite cross term

Already in physical coordinates, put psi=U/p. Since p is nowhere zero and solves Helmholtz,

    Delta psi+2ik d·grad psi=0,  psi=0 on both walls.           (5)

The full energy identity is

    integral_A |grad psi|²
      +2k integral_A d·Im(conjugate(psi) grad psi)=0.           (6)

Indeed grad(p psi)=p(grad psi+ik d psi), and expanding the original Dirichlet energy cancels k² integral |psi|². The remaining current term has no prescribed sign. The first-order equation is only a unitary gauge of the complete resonant Helmholtz kernel; it is not a coercive zero-frequency equation.

For any locally univalent holomorphic coordinate f, let v=U o f, P=p o f and phi=d·f in real notation. Then

    Delta v+k² |f'|²v=0,
    Delta(v/P)+2ik grad phi·grad(v/P)=0,
    |grad phi|²=|f'|²,  Delta phi=0.                         (7)

The identical current term survives. Therefore flattening the annulus does not supply positivity. No assumption that the original inner wall is analytic is made.

## 4. Exact time reversal gives two phase directions, not infinitely many inputs

The same original scattered field satisfies, on the physical exterior,

    bar(s)+(i/2)H# is outgoing.                              (8)

This follows directly from Phi-Phi#=(i/2)J0 and H#=-integral J0 bar(q): the left side is -S bar(q). Hence the incident part of the mathematically conjugated total field is

    p#-(i/2)H#,                                             (9)

and the outgoing part is -S bar(q). The correction H# is the complete smooth Herglotz source transform; it is not removed. This is a mathematical decomposition of the same conjugated field and no auxiliary physical experiment is run.

For a real annular eigenfunction a with real conormal q_a, write S_+q_a=A_a+i B_a, where B_a=(1/4)integral J0 q_a is entire. If the actual U=a+i b, the original interior identity S_+(q_a+i q_b)=p gives

    A_a=Re p+B_b,     A_b=Im p-B_a.                          (10)

Both real annular components therefore have incident continuations containing the appropriate fixed standing plane and the full regular Herglotz correction. Iterating the conjugation operation returns the original total field: it is an involution, so it does not generate an infinite set of independent original incidences. Deleting B_a,B_b would change the problem.

The real and imaginary parts of U are independent over R: otherwise U has constant phase on A, and continuation would give the same phase throughout G_-, contradicting the two distinct undamped plane frequencies p and p# at infinity. This merely forces multiplicity at least two in the full annular kernel. It does not exclude the permitted higher multiplicities and is not a replacement target.

## First unproved arrow and scope

The unpaid arrow is that the original plane identity S_-q_-=p excludes the full two-wall Cauchy-compatible annular field. Equations (1)--(10) expose exactly what the Green, conformal-gauge and time-reversal attacks retain; they do not pay that arrow. M, C, N2, X2 and CB2D remain unresolved.

Reproduce by differentiating T, applying the two signed annular normals, expanding grad(p psi), and substituting Phi-Phi# before time reversal. No numerical claim, altered density, nonresonance, finite-mode truncation or single-phase simplification is used.
