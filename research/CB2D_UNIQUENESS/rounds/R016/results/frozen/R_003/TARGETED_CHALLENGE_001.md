# R016 R001: exact prototype screen and actual-source phase obstruction

Verdict: CHECKPOINT. RH_MODE=RETHLAS_ONLY. TERMINAL_DUAL_TRACK.
Requested gpt-6-astra/ultra; backend weights UNKNOWN. Fresh nonleading R.
This is a scoped reconstruction plus REVIEWER-AUTHORED additions, not their
independent acceptance. FIRST_REPORT_001.md was frozen before any current
P/C/coordinator feedback; no such feedback was used in this report.
No whole-problem blueprint, verifier acceptance, Lean build or round closure.

## 1. Statement, hypotheses, dependencies and source versions

Fix the ORIGINAL k>0,d and coefficient-one p(x)=exp(ik d.x). Every material
has one embedded C-infinity Jordan wall, nonempty bounded connected interior
and connected exterior. This report studies only positively separated strict
nesting D compactly contained in Omega. It makes no reduction of general X2
or its hidden fluid to this geometry, and imposes no multiplicity bound on
GENERAL N2. The complete shell kernel is always retained.

Choose O e1=d and y=k O^T x. Then p=exp(iy1) exactly; this is a coordinate
normalization of the already fixed incidence. Below k=1 and the prototype
is D0=B_a, Omega0=B_b, a=j_(1,1), b=j_(1,2). Restoring x divides lengths
by k, multiplies normal derivatives by k, and multiplies squared L2(ds)
normal-source norms by k. Far-field norms in the given 2D convention are
unchanged under this scaling and angular rotation. No amplitude or extra
physical incident field is introduced.

Carrying fixed local sources, whose actual hashes are in READ_LEDGER_001.json:

- Original data/cb2d/CB2D-R001-20261016.md and input task/binding/clock files.
- R015 REPORT, PROOF_INVENTORY and REVIEW_SCOPE for evidence boundaries.
- R015_R001 sections 2--8,10 for complete source/spectrum and exterior maps;
  the needed identities are reconstructed below, not accepted by its label.
- R015_MAIN003 sections 3--5 for retained inner-wall compensation and the
  full-mode disk diagnostic; no nonnested assembly is imported.
- R015_MAIN004 sections 2--6 for body/surface/off-root identities, rebuilt
  in section 9. Historical MAIN004 remains AUTHOR_ONLY.
- R015_C003 for scope, rationalized versus exact radii, and its symmetry
  observation; no C003 code or numerical certificate is accepted or rerun.
- R015_RADIAL_BARRIER and R015_R003 for the old excluded band only.

Primary formula sources inspected: NIST DLMF 10.2.1--2 (Bessel ODE and
power series), 10.5.2--3 (Wronskians), and 10.17.2,5 (outgoing convention).
paper_id=NIST-DLMF; arXiv_id=not applicable. URLs:
https://dlmf.nist.gov/10.2, https://dlmf.nist.gov/10.5,
https://dlmf.nist.gov/10.17. No Suzuki--Tsuchiya theorem is imported: the
needed multiple-mode first variation is derived in section 3. The exact
Bessel assumptions and special-case derivations appear below.

## 2. A1: complete annular spectrum, with an exact cheap certificate

For integer m>=0 and real r>0, J_m solves

    r^2 f''+r f'+(r^2-m^2)f=0,
    J_m(r)=sum_(j>=0) (-1)^j (r/2)^(m+2j)/(j!(m+j)!).       (2.1)

The series converges absolutely on compact sets, can be differentiated
termwise, and substitution verifies the ODE and its regular normalization.
These are precisely the needed special cases of DLMF 10.2.1--2.

For J1(x)/(x/2), set t=x^2/4. On 0<x<=3, the alternating tail beyond j=3
is decreasing, so

    J1(x)/(x/2) >= P(t)=1-t/2+t^2/12-t^3/144 >=223/1024>0.

Indeed P'(t)=-1/2+t/6-t^2/48<0 (multiply by 48 to obtain
-(t-4)^2-8). The last value is P(9/4). The exact BigInt program
exact_bessel_screen_001.js sums (2.1) through j=40 and encloses its
alternating remainder by the first omitted term. It verifies

    -67/1000<J1(4)<-65/1000,
    -5/1000<J1(7)<-4/1000,
     234/1000<J1(8)<236/1000.                              (2.2)

These rational statements, not floating eigenvalues, are carrying. The
full rational bounds and raw successful execution are in the adjacent log.

Every positive zero is simple by ODE initial-value uniqueness. If s<t
are any consecutive positive zeros, v=sqrt(r)J1(r) satisfies

    -v''+3/(4r^2)v=v,
    int_s^t |v'|^2 < int_s^t |v|^2.

The Dirichlet interval inequality gives t-s>pi>3. For completeness that
inequality follows by writing f=sin(pi(r-s)/(t-s))g for compactly supported
f and integrating: int|f'|^2-pi^2/(t-s)^2 int|f|^2=int sin^2|g'|^2>=0;
density extends it to H1_0. Positivity up to 3, the signs (2.2), simplicity,
and spacing >3 imply that the first zero a lies in (3,4), no second zero
lies at or before 7, and the second zero b lies in (7,8). A third zero
before 8 is impossible because its position would exceed 9. In particular

    3<a<4, 7<b<8, 3<b-a<5.                               (2.3)

Separation in the complete angular Fourier basis reduces the annular
Dirichlet Laplacian to the real radial forms

    Q_m(f)=int_a^b (r|f'|^2+m^2 |f|^2/r),
    ||f||^2=int_a^b r|f|^2, f in H1_0(a,b).               (2.4)

There are no angular modes outside this decomposition: Fourier projecting
a weak eigenfunction gives the radial equation for each coefficient, and
Parseval reconstructs the full function and energy. J1 has no zero between
a,b. Its ground-state transform, or the preceding sine-identity argument
with J1 in place of sine and weight r, gives Q1(f)>=||f||^2, equality
only for multiples of J1. Thus lambda_(1,1)=1 is radially simple.

For m>=2, Q_m-Q1=(m^2-1)int|f|^2/r, giving
lambda_(m,1)>=1+(m^2-1)/b^2. Using J1 as trial in Q0 gives
lambda_(0,1)<=1-1/b^2. Under v=sqrt(r)f, (2.4) becomes
int(|v'|^2+(m^2-1/4)|v|^2/r^2), with mass int|v|^2.
The min-max principle and interval sine eigenfunctions yield, for every
m>=0 and every radial index j>=2,

    lambda_(m,j)>=4pi^2/(b-a)^2-1/(4a^2)
                  >36/25-1/36=1271/900>1.                (2.5)

The min-max comparison follows by bounding the potential below by
-1/(4a^2) and using the full sine basis of the Dirichlet interval.
Existence/completeness of the radial and shell spectra follows by the
compact inverse of the coercive Dirichlet form; extension to a containing
box and Fourier cutoff proves the needed H1_0-to-L2 compactness.

Therefore the ENTIRE real kernel at 1 is exactly

    span_R{C J1(r)cos(theta), C J1(r)sin(theta)},
    C=[pi int_a^b r J1(r)^2 dr]^(-1/2).                  (2.6)

The complete complementary spectrum has distance strictly greater than
1/64 from 1: the lower radial ground state is at most 1-1/b^2, m>=2
starts at least 1+3/b^2, and (2.5) handles every higher radial mode.
This is an exact isolated cluster. The coarser old narrow-band obstruction
cannot exclude this annulus: it actually has eigenvalue 1. The geometry
has positive separation >3, reach >3 and a protected core B_2, with support
inside B_8. These facts are calibration, not a near-root certificate.

## 3. A2: real shape controls, complete complement and Hadamard signs

Let Theta=id+V be a real smooth compactly supported diffeomorphism,
J=det DTheta>0 and A=J DTheta^(-1)DTheta^(-T). Pulling the physical
Dirichlet energy and mass to the fixed annulus gives

    a_V(w,z)=int A grad(w).grad(z), m_V(w,z)=int J w z.    (3.1)

The linearized a_V-m_V on two real kernel functions phi_i,phi_j is
the integral of [(div V)I-DV-DV^T]grad phi_i.grad phi_j
minus (div V)phi_i phi_j. It is the divergence of

    V(grad phi_i.grad phi_j-phi_i phi_j)
      -(V.grad phi_i)grad phi_j-(V.grad phi_j)grad phi_i.

The PDE cancels the remaining interior terms. On a zero Dirichlet wall,
gradients are normal, leaving -(V.n_A)partial_n_A phi_i partial_n_A phi_j.
For h=V.nu_D at the inner material and g=V.nu_Omega at the outer one,

    H_ij=int_Gamma h partial_nuD(phi_i)partial_nuD(phi_j)
           -int_Sigma g partial_nuOmega(phi_i)partial_nuOmega(phi_j). (3.2)

The plus inner sign is essential since n_A=-nu_D there. With c=C J1'(b)
nonzero and ds=b dtheta, direct full-circle integration gives

    H(1)=-pi b c^2 I,
    H(cos 2theta)=-(pi b c^2/2)diag(1,-1),
    H(sin 2theta)=-(pi b c^2/2)[[0,1],[1,0]].             (3.3)

All three velocities are REAL physical wall controls. They span Sym(2,R),
not just its determinant. A fixed V supported near either wall realizes
these normal velocities while preserving the core and the other wall.

Here is the precise standard local consequence, without a long IFT campaign.
In a finite smooth parameter chart, the pullback (3.1), including its mass,
has a smoothly varying complete isolated spectral projection around 1.
One obtains it by integrating the resolvent on a circle inside the gap of
section 2. For small coefficient changes the resolvent exists by the
operator Neumann series after coercive shifting and pulling to the fixed
space. Smooth boundary elliptic estimates give smooth boundary conormals.
Project the two reference eigenvectors and orthonormalize with their exact
mass matrix. Compression of the operator minus 1 in this real frame is a
real symmetric matrix S(V); DS(0)=H because the frame/mass derivative terms
cancel at the scalar base eigenvalue. S=0 locks the entire doublet and the
complement stays away from 1 by continuity of the full resolvent.

By (3.3), three compensating outer-wall coefficients solve S=0 for any
other sufficiently small finite set of real controls. Explicitly, if L is
the invertible derivative in those coefficients, solve
alpha=-L^(-1)[S(t,alpha)-L alpha] by contraction in a small ball; its
alpha derivative is small. This proves the required local assertion and
explains its limited content. No numerical radius, long continuation,
source contraction or C-infinity limit is asserted. Every finite endpoint
in this smooth finite-parameter chart is C-infinity. The same argument
works with the three inner-wall controls because their common factor is
+pi a(C J1'(a))^2, again nonzero.

## 4. A3: actual full-wall projection, Jacobian and exact zero

For any smooth strictly nested pair, K is the COMPLETE real Dirichlet
kernel of -Delta-1 on A=Omega minus closure(D), of arbitrary finite
dimension. Let N=span_C{partial_nuOmega phi:phi in K}. The trace map
from K to N is injective: zero value and normal data on an outer patch
permit weak extension by zero through that patch, followed by interior
regularity and unique continuation. Helmholtz unique continuation here
can be reduced to harmonic analyticity of exp(z)u(x) in (x,z).
No normal source is divided by its pointwise value. The complete Gram
matrix is positive definite, including all resonant functions.

Let q=q_Omega be the ORIGINAL actual source, and e=q-P_N q in L2(Sigma,ds).
The exact criterion is

    e=0  iff  F_D=F_Omega.                               (4.1)

If e=0, choose phi in K_C with normal q. Glue phi on A to U_Omega outside
Omega. The zero values and equal normal derivatives eliminate both jump
distributions. The result is homogeneous in G_D, zero on the complete
inner wall, and has the same p plus an outgoing field at infinity.
Exterior uniqueness identifies it with U_D. Conversely equal complete
far fields imply U_D=U_Omega outside Omega by outgoing Fourier-Hankel
uniqueness and continuation; restricting U_D to A gives the required
complete kernel element. Neither argument omits a complementary mode.
If K=0, (4.1) simply cannot hold because q is nonzero.

For a reference outer wall Sigma0, the surface Jacobian is
J_s=J|DTheta^(-T)nu0|. If w=phi composed with Theta, its conormal DENSITY
is b=nu0.A grad w=J_s(partial_nu phi) composed with Theta. The actual
density is Q=J_s q composed with Theta. Thus the exact physical Gram and
right-hand side in these variables are

    G_ij=int_Sigma0 b_i b_j/J_s,  beta_i=int_Sigma0 b_i Q/J_s. (4.2)

A convenient fixed full-wall Hilbert space is L2(Sigma0,ds0), using the
unitary pullback T_V f=sqrt(J_s) f composed with Theta. Hence
qtilde=Q/sqrt(J_s), psitilde_i=b_i/sqrt(J_s), and etilde=qtilde-P_V qtilde.
Its norm is exactly the physical L2 norm. A density pullback without the
weight in (4.2) is a different norm and must not be silently substituted.
At exact locking and with the complete Gram coefficients, e_aug=-e_red.

## 5. Complete original-plane obstruction at the exact prototype

With d=e1, the exact Fourier expansion of the unit plane is
p=sum_n c_n J_|n|(r) exp(in theta), c_n=i^|n|. This follows by expanding
exp[(ir/2)(exp(i theta)+exp(-i theta))] and collecting powers; its compact
convergence follows from the exponential series. Each coefficient is
fixed, with modulus one. Put H_m=J_m+iY_m. For real r>0,

    J_m H_m'-J_m'H_m=2i/(pi r), H_m(r)!=0.                (5.1)

For the special case used, Abel's identity gives W'= -W/r. The regular
J_m normalization and the usual real singular solution normalization
Y0~(2/pi)log r, Y_m~-(m-1)!(2/r)^m/pi for m>=1 give W(J,Y)=2/(pi r).
These leading normalizations follow by the power/log Frobenius solution
of (2.1). Thus (5.1) is derived, in agreement with DLMF 10.5.2--3.
H_m cannot vanish on the positive real axis since real J_m,Y_m would
then vanish together and contradict their Wronskian. The outgoing radial
solution is H_m. This can be checked from the original outgoing H0
fundamental solution by differentiation: the raising recurrence
H_(m+1)=m H_m/r-H_m' follows from the ODE and the same regular/singular
normalizations, and spatial derivatives preserve outgoingness. Thus no
unread asymptotic theorem is a carrying premise. Its conventional check is
H_m(r)~sqrt(2/(pi r))exp(i(r-m pi/2-pi/4)) for fixed integer m,
the positive-real special case of DLMF 10.17.2,5. No uniform-order
asymptotic is used as a truncated physical field.

Solving the actual exterior disk problem mode by mode gives

    U_b=sum_n c_n[J_m(r)-J_m(b)H_m(r)/H_m(b)]exp(in theta),
    q_n=-2i c_n/(pi b H_m(b)), m=|n|.                   (5.2)

The derivative formula follows immediately from (5.1), so its sign and
coefficient belong to the original source. All q_n are nonzero. The actual
smooth full-wall q has these Fourier coefficients; Parseval therefore
retains every tail, without numerical truncation or a sampled output.
Section 2 identifies N0 precisely as span_C{cos theta,sin theta}. Hence

    e0=sum_(n not in {-1,1})[-2i i^|n|/(pi b H_|n|(b))]exp(in theta),
    ||e0||^2=8/(pi b) sum_(n not in {-1,1}) |H_|n|(b)|^(-2)
              >=8/(pi b |H0(b)|^2)>0.                  (5.3)

This is a complete exact obstruction for the actual unit-plane source,
not a new circle-uniqueness theorem. It disproves the shortcut from
double resonance to source matching. The norm is full L2(ds), not a
shrinking probe, finite Fourier distance or free-load fit.

There is more source-specific information. Since J1(b)=0, H1(b)=iY1(b),

    P0 q = Q cos(theta), Q=4/(pi b H1(b)) in i R\{0},
    P0 q_R=0, q_R=Re q, Q_R=||q_R||>0.                 (5.4)

The real phase q_R is nonzero: if its complete normal vanished, Re U_b
would have zero value and normal on the circle, hence vanish in the
connected exterior. Along x=t e1 this contradicts cos t+O(t^(-1/2)).
This uses both actual phases, not an auxiliary cosine illumination.

## 6. Reviewer-authored nonlinear normal-space test

**Statement.** Keep the outer disk Omega0 fixed. For any legal inner D
and its complete normal-space projection P in the same real L2 wall
space, set eta=||P-P0||_op. If eta<1, then

    ||Re e|| >= sqrt(1-eta^2) Q_R >0.                   (6.1)

**Proof.** Real kernel functions make P commute with complex conjugation.
By (5.4), P q_R=(P-P0)q_R, so ||P q_R||<=eta Q_R. Orthogonality gives
||(I-P)q_R||^2=Q_R^2-||P q_R||^2, which proves (6.1).
If e=0 then Pq_R=q_R, so eta>=1; orthogonal projections have norm
difference <=1, hence eta=1. If rank P=2, P0 restricted to ran P must
then have nontrivial kernel (it contains q_R). Equivalently a full
principal-angle loss of transversality is necessary. This is not merely
the statement that a small neighborhood misses a nonzero residual.
An exact root cannot lie anywhere in the normal-space graph chart
over N0 with the outer source fixed. If rank changes, it must be handled
as a full-kernel change; this test does not license deleting the new modes.

**Moving-outer-wall form.** Use section 4's unitary pullback and put
eta(V)=||P_V-P0||, delta_R(V)=||Re qtilde_V-q_R||. For eta(V)<1,

    ||Re etilde_V|| >= sqrt(1-eta(V)^2) Q_R-delta_R(V).   (6.2)

Apply (6.1)'s orthogonality estimate to the fixed vector q_R and subtract
||(I-P_V)(Re qtilde_V-q_R)||. Thus an exact source zero requires

    delta_R(V)>=sqrt(1-eta(V)^2) Q_R                    (6.3)

unless the normal-space angle already reaches one. This is a concrete
same-source budget, not a sufficient criterion for a root. Q_R, eta and
delta_R all involve complete wall functions. If estimates are numerical,
their tails and true field errors must be enclosed in these very norms.

The new statements (6.1)--(6.3) are REVIEWER-AUTHORED and require another
reviewer before promotion. They do not prove general N2 or a uniform
geometric radius: no bound on eta in terms of a large wall displacement
is claimed. Large, symmetry-breaking or rank-changing motions are not
excluded. Fixed original p and a real pullback are essential to the phase
comparison; no arbitrary complex rephasing of the incidence is permitted.

## 7. Actual shape sensitivity, including mass and source transport

Let a smooth real locked path have velocities h,g. Write P_t for the
unitarily pulled normal projection and qtilde_t for the actual source.
No derivative of a freely chosen loading occurs. The actual exterior
Euler derivative Z solves LZ=0, is outgoing, and has boundary -gq.
At a zero Dirichlet wall, the tangential gradient is zero and the PDE
gives partial_nu^2 U=-kappa q. Differentiating the moving normal source
and sqrt(J_s), whose derivatives are respectively -kappa g q and
+kappa g/2, gives at the circular prototype

    qtilde'=-Lambda_b(gq)-gq/(2b),
    (qtilde')_n=-[H_|n|'(b)/H_|n|(b)+1/(2b)](gq)_n.      (7.1)

This is the full outgoing DtN and full product convolution. It does not
invert an interior resonance or divide by any zero of q. Normal variation
contributes no extra term because the boundary tangential gradient is zero.
Differentiability follows by pulling the exterior problem to a fixed
bounded exterior collar with the exact outgoing DtN on a surrounding
circle, and using its invertible resolvent. Uniqueness is the positive
outgoing flux plus continuation; a coercive shift and compact embedding
give the Fredholm inverse. Smooth real perturbations then use the same
Neumann/resolvent argument as section 3. This is not an assertion for an
L2 shape chart or for a changing-rank kernel.

For a real smooth kernel frame phi_j, its Euler derivative satisfies

    L phi_j'=0 in A0,
    phi_j'|r=a=-h C J1'(a) t_j,
    phi_j'|r=b=-g C J1'(b) t_j, t_1=cos theta,t_2=sin theta. (7.2)

The necessary complete-kernel compatibility is exactly H(h,g)=0. A
complement solution plus a frame choice retains all modes. Its unitary
normal derivative is psitilde_j'=partial_r phi_j'|b-g psi_j/(2b).
Thus both the moving geometry and the actual source in (7.1) are paid.

Differentiating P_t^2=P_t shows (I-P0)P'_0(I-P0)=0. By (5.4),

    (I-P0) Re(etilde'_0)=(I-P0) Re(qtilde'_0),            (7.3)
    d/dt ||Re etilde_t||^2|0=2<q_R,Re qtilde'_0>.        (7.4)

In particular inner-only motions have zero FIRST derivative of this
entire real-phase error. Their apparent spectral freedom cannot correct
the complementary real phase at first order. This does not assert that
the second derivative vanishes. For fixed outer q,

    ||Re e_t||^2=Q_R^2-||P_t q_R||^2,
    second derivative at 0 = -2||P'_0 q_R||^2.           (7.5)

Possible quadratic decrease is fully consistent with the nonlinear
obstruction (6.1); it is not a near-root mechanism.

**An explicit real tangent check.** Take h=cos theta,g=0. Every integral
in (3.2) vanishes by Fourier orthogonality. Three inner 0/2 controls of
order t^2 lock an actual local family while the outer circle stays fixed,
by section 3; hence this tangent is realizable, not a free complex control.
Let

    w0(r)=[J0(r)Y0(b)-Y0(r)J0(b)]/
           [J0(a)Y0(b)-Y0(a)J0(b)], w0(a)=1,w0(b)=0.     (7.6)

Its denominator is nonzero by the complete m=0 exclusion in section 2,
and w0'(b)=-2/[pi b (J0(a)Y0(b)-Y0(a)J0(b))]!=0.
The angular mean of phi_1' is -C J1'(a)w0/2, and that of phi_2' is zero.
The derivative of the Gram coefficient multiplying the original normal
frame has zero mean, so the ACTUAL residual's angular mean obeys

    mean(e'_0)= Q J1'(a) w0'(b)/(2 J1'(b)) in i R\{0}.  (7.7)

This explicitly computes source sensitivity, with the coefficient Q fixed
by the original q and full Gram. It changes only the imaginary mean at
first order; (7.3) applies to the complete real complementary component.
Equation (7.7) is not a residual-decrease certificate or a derivative of
the physical far-field norm. In particular it cannot eliminate the
off-root output transport discussed next.

## 8. A different cheap attack: reflection-preserving locked charts are excluded

**Scoped statement.** Consider a connected path/family of strictly nested
legal geometries starting at A0. Both materials remain invariant under
(x1,x2)->(x1,-x2), and their COMPLETE shell kernel stays dimension two
with the isolated cluster locked at 1. Then no member is an original
equal-data distinct pair.

**Proof.** Reflection commutes with the real Dirichlet operator. On its
continuously varying rank-two kernel the dimensions of the +1 and -1
reflection eigenspaces are integer-valued and continuous (compute them
as traces of the commuting finite-rank projections). They are therefore
constant. At A0, (2.6) supplies one even and one odd vector, so the even
kernel dimension is one throughout this family.

The original p=exp(ix1) is reflection invariant. Exterior uniqueness
makes each actual total field reflection invariant. At a hypothetical
equal-data pair its shell restriction has two independent real phases:
if A Re U+B Im U=0 there, continuation in the connected original exterior
would give A cos t+B sin t+O(t^(-1/2))=0 on x=t e1; choosing large t at
its positive maxima forces A=B=0. Both phases are even shell eigenfunctions,
contradicting the one-dimensional even kernel. This proves the claim.

This closes the accidental-mode qualification in C003's prototype symmetry
observation ONLY for the fully identified and maintained doublet. It does
not retrospectively certify C003's rational/deformed un-locked geometry.
It does not exclude a symmetry-breaking motion or a larger complete
resonant cluster with two even eigenfunctions. It does not add exact
dimension two to general N2. This deduction is reviewer-authored.

## 9. MAIN004: independent body/surface/sign/transport reconstruction

For any smooth zero-Dirichlet shell field u_a, not necessarily homogeneous,
put f=Lu_a, e_aug=partial_nuOmega u_a-q_Omega. Glue u_a to the actual
U_Omega outside. Both values at Sigma are zero. Integrating by parts
against a compact test gives the normal jump q_Omega-partial_nuOmega u_a,
hence

    LW=1_A f-e_aug delta_Sigma.                          (9.1)

The difference U_D-W is outgoing, zero on Gamma, and solves L(U_D-W)
=-1_A f+e_aug delta_Sigma. With Rvol,Rsurf the complete forced outgoing
Dirichlet responses in G_D, the original complete far-field difference is

    R=F_D-F_Omega=-Rvol,infinity f+Rsurf,infinity e_aug.  (9.2)

Set the exterior field to zero instead. The compact shell extension obeys
L(1_A u_a)=1_A f-partial_nuOmega u_a delta_Sigma in G_D and has ZERO
far field. Thus the two coefficient contributions in (9.2) cancel
identically at fixed geometry. In MAIN004 notation K_V A_V=0. This is
a distributional computation, not an assumption based on its author text.
If Schur variables satisfy T_V w_a=r=M_Va in the reference energy metric,
integration by parts gives f composed with Theta=-J^(-1)(-Delta0+1)r.
It is zero at an exact spectral solution and not at a merely approximate
one. If P contains reference eigenfunctions up to lambda_max,
||f||^2<= (lambda_max+1)/inf J ||r||_H^2, with no deleted complement.

On the whole plane the inner wall also survives:

    L(1_A u_a)=1_A f+j_a delta_Gamma-(q_Omega+e_aug)delta_Sigma,
    j_a=partial_nuD u_a.                                (9.3)

Since L Phi=-delta, evaluating the potential representation on a fixed
core B compactly inside D gives

    S_Sigma e_aug=S_Gamma(j_a-q_D)+V_A f on B,            (9.4)

using BOTH actual identities S_Sigma q_Omega=S_Gamma q_D=p. Testing
(9.3) by every exp(-i theta.x) gives

    R(theta)=fhat(theta)-ehat_aug(theta)+(j_a-q_D)hat(theta), (9.5)

with complete area/arclength integrals in the original normalization.
No body or buried-wall term disappears from these source tests.

For completeness MAIN004's collar diagnostic also checks: with inward
depth t and a_c=1-kappa(s)t, set u_c=-t chi(t)q_Omega(s), supported in
an outer collar disjoint from Gamma. Its Laplacian is

    partial_t^2-(kappa/a_c)partial_t+a_c^(-2)partial_s^2
                          +(t kappa'/a_c^3)partial_s.

Thus f_c is minus [(2chi'+t chi'')q-(kappa/a_c)(chi+t chi')q
+(t chi/a_c^2)q''+(t^2 chi kappa'/a_c^3)q'+t chi q]. Its normals
are j_c=0 and partial_nuOmega u_c=q_Omega, so e_aug=0 but f_c!=0.
Otherwise continuation from the open set where u_c=0 would force q=0,
contradicting the actual incident wave. Equation (9.4) gives V_A f_c=p
on B. This is an off-shell mathematical diagnostic, not an extra physical
load or a counterpair. A complete Schur Q correction eta restores
e_aug=-partial_nuOmega eta and changes f by -L eta; (9.2) stays invariant.

Finally, in fixed spaces, K_V E_V(a)=R(V) gives the exact finite difference

    R(V')-R(V)=K_(V')[E_(V')(a')-E_V(a)]
                  +(K_(V')-K_V)E_V(a).                 (9.6)

This is obtained by adding and subtracting K_(V')E_V(a), with no Taylor
approximation. At exact locking e_aug=-e_red and f=0, but away from an
actual SOURCE zero the second term in (9.6) remains. A full-wall source
decrease or (7.7) alone cannot imply output decrease. MAIN004's displayed
identities survive this scoped reconstruction; it gains no independent
terminal acceptance or hidden-fluid scope from it.

## 10. Allocation challenge, failure position and reproduction

**NO-GO:** another substantial stage proving three-parameter rank, fitting
kernel amplitudes at fixed geometry, or certifying cosine-only locked
continuation of this isolated doublet as a terminal construction. The last
family is actually excluded by section 8, not merely unpromising. Inner-only
motion with a fixed outer source cannot produce a root before the normal
space loses the graph-chart transversality in section 6. Its real-phase
first variation is zero, even though its imaginary mean has (7.7).

**Conditional GO:** one source-focused symmetry-breaking calculation with
real geometry, computing the complete eta(V), delta_R(V), and full-source
residual on that SAME geometry. It must either pay (6.3) or show the chart
has genuinely reached eta=1, and must include (7.1) and (9.6) in any
claimed actual-output change. Those conditions remain necessary only;
passing them does not imply proximity to a root. If no controlled source
benefit emerges, move to a substantively different nonlinear mechanism.
Keep P's general U/N2/X2 research independent and allow arbitrary kernel
multiplicity and hidden fluid there.

Exactly ONE first open arrow for this selected attack: from the exact
spectral constraint and these source-specific necessary tests to a legal
real geometry realizing, or rigorously excluding, the complete original
source zero with all geometry/output/endpoint costs paid.

U: unresolved. B: not constructed. Certified near-root: none. General
N2/X2/X0/M: unresolved separately. Standard A1--A3 tools are not a new
terminal result. New reviewer-authored scoped tests have not received
independent acceptance. No limiting iteration is constructed; positive
separation, reach, support and a legal C-infinity endpoint remain mandatory
for any proposed terminal continuation.

Reproduce the exact arithmetic with
`node results/cb2d/CB2D-R001-20261016/exact_bessel_screen_001.js`.
Reproduce the analysis by (2.4)--(2.5), the divergence in section 3,
the jump calculation (9.1), the original disk Wronskian (5.2), projection
orthogonality (6.1), and differentiation of P^2=P in (7.3). No C003
decimal coordinates or code are inputs to these derivations. The source
versions, raw log, first freeze, failure ledger and SHA256 manifest are
supplied. No memory/search retry or direct-store workaround was performed;
prior refusal/missing-entry status is preserved. No service/Lean success
is claimed. This stage ending does not end R016 or reset its hard deadline
2026-10-21 07:27:25 UTC.
