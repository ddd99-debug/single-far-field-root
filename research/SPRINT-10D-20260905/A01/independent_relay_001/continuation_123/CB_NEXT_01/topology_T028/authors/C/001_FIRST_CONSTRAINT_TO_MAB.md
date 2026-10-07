# C001 — actual zero-wall return and a necessary phase defect

Author C (Plato), CB-NEXT-01 / c018_topology/T028. AUTHOR_RESEARCH only. Requested gpt-6-astra/max, fork_context=false; actual backend UNKNOWN. No descendants. This is an early comparison note, not a carrying terminal result.

## Explicit object

Write B=boundary(D_B), A=boundary(D_A), with closure(D_A) strictly inside D_B. Both complete materials, boundaries and own exteriors must be connected. The selected ball-like subclass gives a simply connected shell S=D_B\closure(D_A). Keep the original fixed k,d and coefficient-one p=exp(ik d.x). The actual outer-obstacle field is U_B=p+s_B on G_B, with zero trace on all B and only s_B outgoing. Its outward-material normal derivative is q_B.

An auxiliary single-valued Helmholtz solution v on the WHOLE shell must have (v,partial_nuB v)=(0,q_B) on B and v=0 on all A. It is not presumed physical inside D_B. Complete Cauchy gluing across B then produces a field on G_A; the two terms of the distributional interface source vanish separately because both the value and same-oriented derivative agree. At A, the shell outward normal is -nu_A. There is no hidden common-fluid component in this strictly nested object: the common fluid is G_B. This does not extend to nonnested pairs.

## First nonautomatic deduction

If S is simply connected, a carrying return v must have an INTERIOR complex zero. In fact, any nonvanishing complex Dirichlet Helmholtz eigenfunction on a bounded simply connected Lipschitz domain has constant phase. Here constant phase is impossible for the actual plane-driven Cauchy data.

Proof of the eigenfunction assertion: if v has no interior zero, write v=rho exp(i theta) with a globally defined smooth real theta. Set j=Im(conj(v) grad v)=rho^2 grad theta; div j=0. Use the bounded truncation T_L(theta) times a cutoff chi_epsilon which vanishes in an epsilon wall collar as a compactly supported weak test. Its main term is

    integral chi_epsilon rho^2 |grad theta|^2 1_{|theta|<L}.

The remaining term is bounded by

    C L (integral_collar |v|^2/epsilon^2)^(1/2)
          (integral_collar |grad v|^2)^(1/2),

which tends to zero by the Dirichlet Hardy inequality and absolute continuity of the finite H1 energy. Also rho^2|grad theta|^2 <= |grad v|^2. Let epsilon decrease to zero, then L increase to infinity. This gives grad theta=0.

If v has constant phase, some real linear combination of Re(v),Im(v) vanishes throughout S and therefore has both zero Cauchy data on B. Zero-extension through a local smooth patch followed by interior unique continuation forces the corresponding real linear combination of U_B to vanish throughout G_B. This contradicts U_B(x)=exp(ik d.x)+O(1/|x|): along a sequence of rays/points with k d.x-alpha=pi/2 modulo 2pi the imaginary part of exp(-i alpha)U_B tends to one, not zero.

Thus a vortex-free, nowhere-zero annular return is impossible in the ball-like shell. A construction must pay an actual interior nodal defect (or, outside this simply connected subclass, nontrivial phase periods). This is stronger than merely listing two shell eigenfunctions but does NOT exclude shells containing such defects.

## First open physical arrow

Determine whether the actual Cauchy continuation of U_B can acquire the required interior zero structure AND return to a second complete real zero wall before losing regularity, with the whole original-p response retained. The phase-defect condition alone does not answer this.

## Continuation warning

If that continuation were regular throughout all D_B, then the glued field would solve Helmholtz globally and its difference from p would be an entire outgoing solution, hence zero. It could not vanish on B. A legitimate return must therefore enclose a continuation obstruction inside D_A; it cannot remove the source/singularity cost by asserting global physical solid continuation.

## Evidence and scope

This note is a direct author derivation, using standard Hardy and unique continuation facts; no external theorem search, new scattering computation, memory-service call or verification-service call was performed. Exact predecessor comparison is still in progress. No novelty or full CB/SC conclusion is claimed. It is intended for M/A/B through the shared assigned author directory; no message-sending tool is exposed to this author.
