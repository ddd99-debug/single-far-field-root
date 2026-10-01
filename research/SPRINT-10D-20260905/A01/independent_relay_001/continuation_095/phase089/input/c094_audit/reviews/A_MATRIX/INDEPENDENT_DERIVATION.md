# A_MATRIX: boundary-first reconstruction, frozen before implementation comparison

Exposure: the reviewer read the submitted physical trace setup, displayed matrix, and accidentally the source through `A` and `rhs` before writing this reconstruction. Consequently this is a separately derived and separately implemented reconstruction, **not** an assembly-first blind reconstruction. No code execution, previous review, external response, or certificate comparison preceded this file. Mandatory ERRATA metadata was seen and is not evidence. Backend identity UNKNOWN; requested role gpt-6-astra/ultra; RH_MODE=AUDIT_RH.

## Physical trace algebra

Let `M` be multiplication by the real polynomial P3. Let `E=er+i ei` be actual outgoing Dirichlet propagation from radius a to b; it is diagonal in spherical harmonic degree. Let zeta=u+i v, v=1/10, `Z=I+zeta M`, `B=alpha+beta zeta P3`, and gamma=-a^(-2). The phase-normalized inner trace of W is `-gamma Z h`, with h real. The exact mismatch of the given plane is `f_l=(2l+1)i^l(j_l(b)-E_l j_l(a))`. The auxiliary finite incidence has zero mismatch. Thus the phase-normalized outer trace is `F=g-gamma E Z h`, with `g=e^(-i chi)f`.

A real outer velocity exists precisely when Im(B# F)=0 on [-1,1]. Since B has no real zero, then h_b=-F/B is real. Therefore the matrix in the original Legendre coefficients is the imaginary part of the **composed** complex operator `(alpha I+beta conjugate(zeta)M) E (I+zeta M)`:

`A=alpha ei+alpha u ei M+alpha v er M+beta u M ei-beta v M er+beta(u^2+v^2) M ei M`.

This yields the two real right-hand sides, for columns j=0,1,

`g0=f`, `g1=-i f`, `rj=Im[(alpha I+beta conjugate(zeta)M)gj]/gamma`.

Hence `r0=(alpha Im f+beta u M Im f-beta v M Re f)/gamma`, and `r1=(-alpha Re f-beta u M Re f-beta v M Im f)/gamma`. Both columns are essential; a phase selects cos(chi) times the first plus sin(chi) times the second. No coefficient may be replaced by an arbitrary load.

## Independent all-mode multiplication construction

The review code obtains each column of M by applying three times the exact recurrence `mu P_l=((l+1)P_(l+1)+l P_(l-1))/(2l+1)` and forming `(5 mu^3-3 mu)/2`. It does not use the author's closed coefficient formula. It forms A by composing the complex trace operators above, rather than entering the displayed expanded A formula. Every column has support l+-3,l+-1, and the two-M term uses each actual intermediate degree. Original row r has support r-6 through r+6; shifted row r=n+3 consequently has support n-3 through n+9. Negative degrees are omitted.

Column sums of M are one because P3(1)P_l(1)=1. Orthogonality gives `(2r+1)^(-1) M_(r,l)=(2l+1)^(-1) M_(l,r)`. At row zero, only degree3 enters M. Here Im E0=Im E3=0 and alpha E0=beta E3=-b^(-2). These identities annihilate all one-M row-zero terms, and the only possible two-M intermediate degree is3, whose imaginary propagator is zero. Thus row0 of A vanishes identically. Because f0=f3=0, both loads also have zero row0. This redundancy is exact algebra, not a numerically small row.

## Real controls and angular normalization

For j=1,2, set `F_j=gamma zeta/(alpha v) P_j`. Then `Im(B# F_j)/gamma=P_j`: indeed `B# zeta=alpha zeta+beta |zeta|^2 P3`, whose second term is real. The corresponding regular incidence is `Q_j=e^(i chi) gamma zeta/[alpha v (j_j(b)-E_j j_j(a))] j_j(r)P_j`. Only its coefficient d_j is a real control. The denominators must be shown nonzero. They are checked by the radial interval computation. The shifted rows of these control loads vanish, so their compatibility columns are exactly -e1,-e2.

For orthonormal zonal harmonics `Y_l0=sqrt((2l+1)/(4pi))P_l`, coefficients transform by `hhat_l=sqrt(4pi/(2l+1))h_l`. Every matrix transforms by left and right diagonal conjugation, and a load only by the left diagonal. Consequently A_sigma^p corresponds to the Legendre sequence norm `sum exp(2sigma l)(l+1)^(2p-1)|h_l|^2`, up to two fixed positive constants; for p=1/4 the polynomial exponent is -1/2. This is not the original unweighted supremum norm. The shifted row index introduces only a fixed exponential and a uniformly bounded polynomial factor after dividing by D_n comparable to q^(n+1).

All l>=0 are retained. This construction is axisymmetric, with m=0, which is sufficient for the proposed existential counterpair. It does not claim to invert arbitrary m. The stated u=0 obstruction against arbitrary real velocities follows separately by SO(2) averaging of the physical trace problem, since the given plane and base are axisymmetric.

## Infinite inverse boundary to be certified

Use rows r=n+3 and fixed D_n=A_(n+3,n)(0) for n<32, actual D_n=A_(n+3,n)(u) for n>=32. In the first32 rows retain **every** column through40. A finite rational matrix R will be a preconditioner only. The finite block of I-diag(R,I) B must include the core-to-tail columns32..40. The infinitely many tail rows include backward columns n-3,n-1; they are not triangular. A single norm bound below one for this complete infinite operator proves the bounded inverse. A finite approximate solution is certified only after checking its true residual through row N+3 and bounding the forcing beyond this with its analytic double-factorial tail.

The interval program and analytic tail audit following this derivation carry those obligations. No conclusion about SECTION or the original physical counterpair follows from this reconstruction alone.
