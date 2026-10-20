# Actual physical trace interface and current block

Status: the reconstructed interface and the restricted physical certificates
are in accepted frozen review001. This working file records their exact
scope and the still undecided complete survivor. Its closeout additions
do not acquire a separate review by association.

## Statement, hypotheses and old/new distinction

For the frozen K, D=rho K, kappa and delta, let U_K=p+u_K^s be the
unique exterior sound-soft total field and g_K=partial_nuK U_K.
Let E=H^2(Omega) intersect H_0^1(Omega) solutions of
(-Delta-kappa^2)w=0; T w=partial_nuK w on the OUTER wall.
Then

    g_K in TE iff A_D(omega;kappa,delta)=A_K(omega;kappa,delta) for all omega.

This is the old correct q_plus interface (SRC_008 and SRC_010), reconstructed
here for arbitrary multiplicity without consuming their Schur operator.
It is not a C152 novelty claim.

## Complete gluing proof and normal signs

Equal far fields imply U_D=U_K on the connected K exterior by outgoing
Rellich uniqueness. U_D is smooth across partial K, since that wall is
strictly separated from D. Therefore w=U_D|Omega has zero values on both
walls and T w=g_K. It is an element of the COMPLETE E.

Conversely suppose T w=g_K. On Omega use w and on the K exterior use U_K.
Their value traces both vanish. They glue into H^1_loc in the full D
exterior. For a test function supported there, integrate grad U.grad test
-kappa^2 U test on each side. The shell normal on partial K is nu_K;
the exterior-region normal there is -nu_K. The sum of interface terms is
(T w-g_K)test=0. The glued field is a weak Helmholtz solution across
the artificial wall; interior elliptic regularity makes it smooth there.
It is zero on partial D and equals p+outgoing outside K. Exterior
Dirichlet uniqueness identifies it with the original coefficient-one U_D.
All observation directions then have the identical complex far field.

The trace map T:E->H^{1/2}(partial K) is injective: zero value and
normal traces allow local zero extension across partial K as a weak
Helmholtz solution. Analytic UCP on the connected shell makes w=0.
The smooth traces also belong to L^2(partial K).
No inverse of a resonant interior Dirichlet operator is used.

## Complete finite-dimensional trace distance

At the exact rho_* in RESONANCE_LEDGER, take ANY complete basis phi_1,...,phi_m
of E_*. Write h_j=T phi_j, inner product <f,g>=integral conjugate(f)g.
Set G_ij=<h_i,h_j>, b_i=<h_i,g_K>. Injectivity makes G positive definite.
Orthogonal projection gives the identity

    Delta_*=||g_K||^2-b^*G^-1 b
           =dist(g_K,T_*E_*)^2 >=0.

The inequality Delta_*>0 is NOT derived from G>0. The physical task is
to prove it, or prove an exact matching including all coefficients.
No residual is defined to be its own supposedly nonzero annihilator.

## Concrete proposition frozen before the three-hour gate

For each fixed symbolic (kappa,delta) for which the fully stated survivor
set is nonempty, use its least rho_* and COMPLETE I_* and E_*.
Proposition PT*: the actual outer-obstacle datum g_K is outside T_*E_*.
An acceptable proof must construct a continuous annihilator of the ENTIRE
space with actual nonzero g_K pairing, give a rigorous positive complete
distance bound, or use an independently established equivalent physical
noncollision. A zero-distance claim must instead provide complete gluing.

This symbolic selection does not assume that an event of any prescribed
large multiplicity exists. Its existence and nonexistence cases remain
separate, and every multiplicity is retained.

## Actual annihilator and its strictness boundary

For the actual physical inner-obstacle field let f_rho=U_Drho|partial K,
R_rho=A_Drho-A_K, and ell_rho(h)=int_partialK conjugate(f_rho)h.
Green's identity in the shell, using zero values of each z in the complete
E on both walls and U_Drho=0 on the inner wall, gives ell_rho(Tz)=0.
Exterior Green flux for U_Drho-U_K, with the normal directed out of K,
gives the exact physical identity

    Im ell_rho(g_K)=-kappa ||R_rho||_L2(S2)^2.

The full derivation and normalization are supplied in the frozen
PHYSICAL_EXCLUSION_SMALL_RHO dependency. For 0<rho<=rho_0 the paid source
tube and explicit quartic path independently prove R_rho!=0. Consequently
f_rho!=0 and

    dist_L2(g_K,T E) >= kappa ||R_rho||^2 / ||f_rho|| > 0.

This is a genuine all-mode physical certificate on that stated subfamily.
For larger rho the identity by itself is not strict. Taking the residual
as a definition does not establish its nonzero value.

The final rho_*, I_*, E_* are those in the FINAL survivor section of
RESONANCE_LEDGER.md, after the doubled representation and small-radius
filters. At this complete block the same identity still holds, but its
strictness is precisely the single first unpaid proposition. The
post-freeze tests in ISOLATED_SURVIVOR_ATTACK.md and ACTUAL_OPERATOR_TEST.md
retain the actual datum and give no accepted decision of that value.
