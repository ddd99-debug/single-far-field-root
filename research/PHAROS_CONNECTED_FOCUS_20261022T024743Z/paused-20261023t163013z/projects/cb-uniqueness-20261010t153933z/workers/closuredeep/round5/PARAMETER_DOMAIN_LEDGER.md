# Source, cost, quantifier and domain ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED. All new estimates belong
to the whole proposition S/P; no gate or accepted result is reported.

## Selection order and exact costs

| Quantity | Definition and dependence | Established role in the candidate |
|---|---|---|
| k,d,p | Original prescribed data; p=exp(ik d·x), coefficient one | Fixed before the geometry; never differentiated as an extra incident datum |
| B,f | Reference 32/k–8/k torus and EXACT finite Fourier f from accepted ac6 | f is neither reselected nor replaced by a generic sequence |
| fbar | k f | Dimensionless actual graph height; r=8+a fbar |
| L,T,σ | log(7/4), log(400/237), (T+L)/2 | Requested σ is fixed, positive and strictly deeper than T |
| ε,σ0,σI | (L-σ)/8, σ+ε, σ+6ε | Positive retained angular margins; σI<L |
| T1,To | (T+σ)/2, log(5/4) | Inward depth exceeds T; outward endpoint reaches r=10; To<T1 |
| χ | P2 normalized smooth integral, χ=1 near 0, χ=0 after 1, abs(χ')≤4/3 | Entire poloidal distortion supported in r<8e<24 |
| dρ | 32-24 sqrt(cosh(2L))>0 | Actual toroidal coefficient separation and principal-sector margin |
| ellipticity | 1-(4L/3)²>0 and Re ρ_z^-2>0 | Uniform through abs(Im z)≤L, BEFORE any graph perturbation |
| C_E,C_B,R_B,C_X | Fixed-chart H² estimate, coefficient Cauchy bound and flow norm in P3–4 | Finite geometry/operator constants, independent of mode and Taylor order |
| A_X | K/(R_B A_X-1)≤1/2, K_X/A_X≤1/2, with K=C_EC_B, K_X=C_EC_X | Analytic kernel-vector radius; finite steps transport any kernel to the real inverse |
| K_I | Supremum of actual inverse norm on compact shifted-operator set around abs(Im z)≤σI | Its FINITENESS is proved in P4, not a missing hypothesis |
| Bphi | 128 T1+4 | Fixed azimuthal width chosen before the small graph radius; not a truncation |
| η | Fixed radial graph cutoff, one near abs(r-8)<1/8, zero for r≥9 | Actual boundary unchanged by cutoff choice; physical exterior G_(9/k) fixed |
| preliminary graph radius | Denominators/Jacobians nonzero and abs(a) C_pr less than half the base ellipticity constant on the full shift product | Depends on the actual finite strip norms of fbar and cutoff derivatives; retains complex elliptic regularity |
| C_f | Sup of the a derivative of the algebraic weak operator on that preliminary disk and full shift product | operator distance ≤ C_f abs(a), including all mixed coefficients |
| a_I | 2a_I K_I C_f≤1/2, within the preliminary radius | Full outgoing inverse analytic for abs(a)<2a_I; no derivative-order choice |
| r0 | ≤1/16 with all P7 denominators and A nonzero on abs(s)≤r0 | Local normal PDE is genuinely analytic; η is exactly one here |
| C_N | Actual matrix Fourier algebra operator bound in P7, at most C_N/(v-v') | Includes all normal/tangential mixed terms and zero-order coefficients |
| r_C | min(r0/2,2ε/(4e C_N)) | Positive normal Cauchy radius, obtained from a convergent ordered series |
| F_* | max(1,sup abs(fbar)) on θ width σ+2ε and φ width Bphi+2 | Pays the exact Eulerian evaluation s=-a fbar |
| a_C | 2a_C<a_I, 2a_C F_*<r_C/4 and all native real graph conditions | G,D bounded and holomorphic for abs(a)≤2a_C |
| C_G | Actual uniform bound of G=V(a,-a fbar,θ,φ) | Gives H_n≤C_G(1+2/(e-1))(2a_C)^-n |
| A | (2a_C)^-1 | A finite Taylor-growth constant, independent of n |
| Q_0 | Actual modal Cauchy norm of G,D after the recorded angular margins | Includes μF, F_t, F_θ and ALL azimuthal modes |
| modal price | exp(128(1+abs(m))abs(t)) | Paid once in P9; never in a recursive Taylor estimate |
| a_* | Any fixed positive number <a_C/2 within the native ac6 graph interval | Common real parameter interval; all fixed j,l follow afterwards |

The constants can be very large, and a_* correspondingly small. In
particular Bphi is sizable, so the finite Fourier polynomial f can
have a large norm there. This dependence is retained in C_f,F_*,C_N,
a_I and a_C. No uniform bound over a sequence of different profiles,
designs or Taylor-dependent domains is asserted.

## Width accounting

1. The base distorted inverse exists through the closed θ strip L.
   The graph perturbation uses θ width σI=σ+6ε and φ width Bphi+6.
2. Cauchy coefficient estimates give the actual radial Cauchy datum
   in the Fourier algebra at θ width σ+4ε and φ width Bphi+4.
3. The normal Cauchy solve spends a total width 2ε in both variables,
   from (σ+4ε,Bphi+2+2ε) to (σ+2ε,Bphi+2). The larger available
   φ width pays this input. This is a SINGLE short coordinate solve.
4. Evaluating at s=-a fbar leaves these angular strips intact because
   the normal disk condition in (7.5) is uniform on them.
5. One further θ margin ε and φ margin at least one give the exact
   gauged initial norm at (σ0,Bphi), including F_θ and μF.
6. Deep/outward modal propagation to |t|≤T1 retains θ width
   σ0-T1>0 and φ width Bphi-128T1=4. A smaller fixed margin pays
   convergence and derivatives. No second recursive continuation cost.

The requested H_n is estimated on θ width σ, BEFORE the deep
propagation, from the actual bounded holomorphic G. Its estimate
does not depend on an assumed finiteness of limsup H_n^(1/n).

## Complete domains and physical measures

The modal layer is 8e^-T1<r<10. The actual fixed exterior piece is
G_(9/k), with the unchanged full sphere inverse and original load.
Their overlap is 9<r<10. For real a the common physical layer outside
the graph is connected by radial paths to r=9. The union contains
all G_(237/(50k)), including the rotation axis through the exterior
piece. Both angular periods are enforced in the Fourier construction.

K_h has dimensionless minor radii [1899/400,3201/400]. It is strictly
inside the modal layer and contains the COMPLETE 1/(400k) neighborhood
of the minor-radius 19/(4k) housing. Its open enlargement is fixed
before j,l. Uniform bounds and a positive Cartesian complex margin
come from the original constant-coefficient PDE there.

Normals and areas are precisely (6.1). Scalar q_a=kN_a h_a and
q_a dS_a=k^-1R_aρ_aN_a²h_a dθdφ are distinguished. The full outgoing
Dirichlet-to-Neumann map is (6.3), not just a radial coordinate trace.

## Dependency/status boundary

Native ac6, 9c and b0 are the only accepted predecessors. The new
distorted inverse, actual geometric trace estimate and deep family
are INTERNAL AUTHOR conclusions of this whole packet. R4 and both
sub65 reports are method/context only. GN, NR and Autin are primary
method readings, with no imported theorem needed in P.

No actual target membership in an inner-source range, physical
route/Gram/passive cost, invariant renewal or original exact CB pair
is asserted. This analytic outer-field result alone does not supply
any of those conclusions.
