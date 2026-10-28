# Actual forcing, full matching data and receiver bookkeeping

Author calculation for W8; unreviewed. Read with PROOF.md §§2–7.
All coordinates, norms and signs below refer to the same frozen instance.
This file lists the quantities actually calculated, including the remaining
prices; it is not a response certificate.

## 1. The actual derivative as a volume-plus-surface functional

On the fixed reference fluid write
P_lambda=-C'_lambda grad s_lambda and
f_lambda=k² j'_lambda s_lambda. Use beta_lambda from PROOF (2.2)-(2.3).
Then

hcal_lambda(t)=integral_Omega[P_lambda·grad t+f_lambda t]
                 +integral_A0 beta_lambda t.                    (F1)

This is valid on the whole zero-material H¹ space. The vector P contains
the entire resonant solution. It is not assigned zero in any channel or
on any collar subregion. The second term contains the actual material
derivative of the housing conormal, not the transport of a prescribed
surface density. The area is the exact pulled area.

For a smooth partition of unity eta_p, constant as appropriate near the
outer sphere and subordinate to actual patches, the source tested on
eta_p t is

hcal(eta_p t)=
 integral eta_p P·grad t
 +integral(P·grad eta_p+eta_p f)t
 +integral_A0 beta eta_p t.                                     (F2)

The P·grad eta_p term is a real localization contribution.
Summing over a partition restores (F1), since sum eta_p=1 and
sum grad eta_p=0. Dropping individual commutators before summing would
destroy this cancellation.

If v=dot s solves Bcal v=hcal and a localized field eta_p v is used,
its exact weak equation is

Bcal(eta_p v,t)=hcal(eta_p t)
 +integral[v C grad eta_p·grad t-t C grad v·grad eta_p]
 +sphere commutator.                                            (F3)

The sphere commutator is
<Lambda45 Tr v,eta_p Tr t>-<Lambda45(eta_p Tr v),Tr t>.
It vanishes when eta_p is constant on the sphere, as in our construction.
The local interior equation for eta_p v consequently has strong
commutator -2C grad eta_p·grad v-v div(C grad eta_p),
in addition to the localized original distributional source.
There is no permission to neglect (F3) because eta_p is smooth.

On a cut with outward normal n_K the generalized derivative flux is
(C grad v-P)·n_K. Green's identity pairs it with the whole trace.
Across a cap the sum of the two such fluxes equals beta; across an
ordinary artificial cut it is zero for the exact global v.
Cutting the coefficient source without the P·n_K term changes the
problem. These statements are weak conormal statements and remain valid
when P is only L² and a normal trace is defined by the PDE.

## 2. Physical scaling and actual E-dual input

Let rho_p be the physical reference scale of a local mouth or cut.
For an original round tube rho_p=ell_p h(1+h beta_p(1))/k.
Use x=x_p+rho_p t and field s=A_p S; A_p is any fixed nonzero
normalization, not a new physical amplitude. A test's value is unscaled.
Then

integral grad_x s·grad_x test dx
   =A_p rho_p integral grad_t S·grad_t test dt,
integral k² s test dx
   =A_p rho_p (k rho_p)² integral S test dt,
integral_cap density test dS_x
   =rho_p² integral_scaled_cap density test dS_t.                 (F4)

Thus the normalized forcing is divided by A_p rho_p, and a physical
surface density enters with rho_p/A_p. For a nonflat chart x=X_p(t),
replace the displayed constant metric and area by the exact
det DX_p DX_p^-1 DX_p^-T and |cof DX_p n|. For Xi-transformed reference
charts these are exactly the already retained C,j,J_S factors.
Neither the curved cap nor its rounded fringe is replaced by a disk.

The limiting trace norm is

||phi||E² = sum_(j>=1) sqrt(lambda_j)|phi_j|²
 + integral_R² |xi| |Fourier(E0 phi)(xi)|² dxi,                    (F5)

with all Dirichlet disk eigenpairs and unitary Fourier transform.
Let mu=sqrt(lambda_1)>0. The decaying tube extension has modes
phi_j exp(-sqrt(lambda_j)s), and the half-space extension has transform
Fourier(E0 phi)exp(-|xi|s). Direct integration of both gradient
energies gives (F5). In particular
||phi||L2(disk)<=mu^-1/2||phi||E.

This also gives a concrete extension on any retained straight cut
strip: multiply the full decaying modal extension by a smooth cutoff
in s that is one at the cut and zero before the strip ends.
Its gradient cost is bounded by the energy in (F5) plus the cutoff
derivative squared times the tube L² integral
sum_j |phi_j|²/(2sqrt(lambda_j)).
Pulling by the actual smooth Xi gives explicit additional derivative
and Jacobian factors bounded by exp(C K). No single-mode truncation
is involved. More general finite cut charts use the positive-energy
trace lifting from PROOF §4, with its actual chart constants.

For such a specified lifting E_p and a localizer eta_p, (F1)-(F4) give

l_p(phi)=-(integral C' grad_t S·grad_t(eta_p E_p phi))
 +(k rho_p)² integral j' S eta_p E_p phi
 +(rho_p/A_p) integral_scaled_cap beta eta_p E_p phi.              (F6)

The cap term includes its full area/chart factor. Set c_grad,p,
c_0,p and c_A,p to the gradient, volume L² and entire-cap L² norms of
this explicit extension from E. They depend on the chart, strip,
cutoff and transported metric; they are not observation-induced norms.
Cauchy-Schwarz proves the actual estimate

||l_p||E' <=c_grad,p||C' grad S||2
 +(k rho_p)² c_0,p||j'S||2
 +(rho_p/|A_p|)c_A,p||beta||L2(scaled cap).                         (F7)

The same expression with grad(eta_p E_p phi) expanded explicitly
retains the P·grad eta_p term of (F2).
When localizing the SOLUTION rather than just its forcing, add (F3):
its additional dual price is bounded by
||v grad eta_p||2||C||infinity times the extension gradient norm,
plus ||grad v·C grad eta_p||2 times its volume L² norm.
These are actual derivative-field terms, not free constants.

For a planar cap tested by its own disk trace, the last constant can
be taken mu^-1/2. At a rounded cap a finite actual trace extension
must be used; no equality with that planar constant is asserted.

The limiting inverse satisfies
||(D0+Lambda_H)^-1 l_p||E<=||l_p||E'. This is a direct coercive energy
estimate, not a favorable bound on the right side of (F7).
The finite rounded-cell discrepancy includes:
the tensor and volume change, the mass (k rho_p)², rounded boundary
and cap chart change, finite two-sided cuts, incident/reflected
components and inter-mouth receiver data. None is zero merely because
rho_p is fixed or the limiting inverse exists.
The historical convergence argument gives no evaluated finite-h
remainder for this new family. Our exact finite-cell construction
avoids assuming that remainder, but pays all local and cut data.

On output, trace values are multiplied by A_p, volume gradients by
A_p/rho_p, and aperture integrals by A_p rho_p² with their chart
area factors. If a physical conormal is included it scales as
A_p/rho_p and its paired physical flux as A_p rho_p.
Consequently changing A_p to c A_p scales the normalized input by 1/c
and the reconstruction by c. It cannot improve a physical response
price. The analogous simultaneous real congruence change of physical
moment coordinates also leaves the full physical field unchanged.

## 3. Complete two-sided cut data

Use the entire trace space on each cut, with matching values from both
adjacent domains. Where a cut has an edge on a material wall, the
supported trace space is the appropriate H^(1/2)_00 space. For general
subdivision faces the natural definition is the quotient of H¹(K)
with its prescribed zero material trace. Globally the traces belong to
the compatible skeleton space, not to an unrestricted product of
independent face spaces.

The notation sum_c<J_c,Tr_c t> always means the assembled functional
on that compatible trace space. A conormal need not admit independent
restrictions to arbitrary nonsmooth face edges; equivalently sum the
whole-cell pairings (4.4) and the one receiver pairing. This convention
retains edge compatibility and all interface terms.

For a physical circular cut write g(y)=sum_j g_j psi_j(y/rho).
The value norm, in the homogeneous spectral convention, has square

rho sum_j sqrt(lambda_j)|g_j|².                                 (F8)

For a physical flux density q(y)=sum_j q_j psi_j(y/rho), the
corresponding dual norm has square

rho³ sum_j |q_j|²/sqrt(lambda_j).                               (F9)

Indeed the physical pairing is rho² sum_j q_j g_j, and weighted
Cauchy-Schwarz gives (F8)-(F9). Inhomogeneous H^(±1/2) norms add
their full low-frequency weights; these are equivalent at a specified
positive rho with the conversion factors retained. No radius-independent
equivalence is asserted.

For every straight tube mode, the two-end matrix and forced terms
are PROOF (6.1)-(6.2). Their signs use outward -partial_s at the inlet
and +partial_s at the outlet. Derivation: the homogeneous solution is
g_- sinh(kappa(L-s))/sinh(kappa L)+g_+ sinh(kappa s)/sinh(kappa L).
The zero-endpoint particular solution uses
sinh(kappa min(s,t))sinh(kappa(L-max(s,t)))/
[kappa sinh(kappa L)]. Differentiating at both endpoints gives the
two negative source terms. At kappa=0 take the continuous linear
limits. At other imaginary kappa the formula is used only away
from the corresponding Dirichlet pole; our small-cell construction
does not rely on such an exclusion for a large segment.

Actual deformed tube segments have the full C,j tensor and generally
couple transverse modes. Their two-sided map is defined by the full
weak problem, not by this diagonal block. The finite-cell coercive
solves in PROOF §4 include that tensor exactly. The circular block
serves both as a check and as the exact formula on unchanged straight
pieces. All incoming high modes and reflected modes are retained.

A cutoff comparison along a tube also produces the exact weak
commutator (F3). In a Wronskian computation the actual-force pairing
with the comparison solution remains, alongside its own residual
paired with the actual field. Neither endpoint value alone is a
one-way coefficient: full value and conormal data are needed to
separate growing/decaying or incoming/reflected pieces.

## 4. Residual inventory for the matched comparison

The input is the ACTUAL s0 and q_Hlambda, together with the actual
common-exterior d_lambda. No new density or independently selected
source amplitude is introduced. The complete comparison is (4.8).

| Region or interface | Exact load/residual retained | Physical price entering an estimate |
|---|---|---|
| Fixed deep cavity and every channel subcell | r_lambda,K in local equation; coefficient defect D_lambda s0 in correction equation | Entire endpoint energy, full C-I and j-1; zero where coefficients and cap load are unchanged |
| Entrance and exit cell, including rounded fringe | Entire cap integral where present, complete local tensor, all prescribed cut values | rho/A input scaling, complete E or actual finite-cell energy, exact chart factors |
| Virtual housing cap inside a cell | Actual source r_lambda,K is enforced, hence its conormal jump is included in the local solution | q_Hlambda times exact J_S; derivative beta if differentiating |
| Every artificial shared face | J_c=N_i+N_j with both outward normals | Full trace dual pairing, never a selected modal coefficient |
| Auxiliary common-exterior shell 41/k<r<43/k | -(Delta eta)d-2grad eta·grad d | Actual shell H¹ norm of d and all cutoff k factors |
| Sphere44 | N_inner-Lambda44^+Tr(s0+d) | Entire outgoing spherical operator and trace, all harmonics |
| Sphere45 | Zero defect for this comparison, because its exterior is exactly outgoing | No plane-load change; if another comparison violates this condition its defect must be added |
| Exterior observation | Full O Bcal^-1 ell | Same actual whole-fluid receiver and every Y-dual functional |

Each cell conormal is computed as
Lambda_(lambda,i) Tr(s0+e)-r_(lambda,i) H_(lambda,i), not by transporting
old normal data. Equation (4.12) is its correlated increment and gives
an explicit way to form the assembled J. At lambda=0 every jump sum
vanishes because the starting field is the actual s0.

For a general trial field with strong cell residual R_i, cap source
mismatch r_cap-J_cap, and sphere defect d45=partial_r v-Lambda45^+Tr v,
Green's formula is

rcal-Bcal v =
 -sum_i integral_Ki R_i t
 +sum_caps <r_cap-J_cap,Tr t>
 -sum_ordinary_cuts <J_c,Tr t>
 -<d45,Tr45 t>,                                                  (F10)

where R_i=(-div(C grad v)-k²jv)-r_volume inside the cell.
Our comparison has R_i=0 in this distributional sense, including
the entire local cap source, so only the artificial cut sum remains.
This explains exactly why there is no omitted volume or sphere term.
If a cap is not used as a separate cut, it is counted in R_i's source;
it is never counted twice.

## 5. One common receiver, not independent mouths

The exact global correction v=s_lambda-tilde s_lambda solves
Bcal v=-sum_c J_c Tr_c. It retains the original complete material
boundary, all resonant cavity components, channels, rounded cells,
and the full exterior. Its sphere trace is extended by the same full
outgoing map. The common spherical receiver in the comparison is the
single exterior of sphere44, not a collection of unrelated impedances.

For every unit zeta in Y*, reciprocity with the complete transpose gives

zeta(F_lambda-F0)=sum_c<J_c,Tr_c z_(lambda,zeta)>.

This is a calculation of propagation of the specified residual.
The input norms (F5),(F8),(F9) and the actual finite-cell quotient
norms were defined independently of observation. No norm was defined
to equal the desired response and then called bounded.

An absolute estimate of this sum uses simultaneous complete cut
norms of the actual transpose. The old homogeneous receiver theorem
does not supply those norms for this forced joined problem. Weighted
testing, with z_w=e^psi v and psi constant near the outer sphere, gives

Re Bcal(v,e^(2psi)bar v)
 =integral [C grad z_w·grad bar z_w
 -(k²j+grad psi·C grad psi)|z_w|²]
 -Re<Lambda45 Tr z_w,Tr bar z_w>
 =-sum_c<J_c,Tr_c(e^(2psi)bar v)>.

Every cut/receiver contribution survives on the right.
A physical adapted weight may reduce its penalty, but matching it
across cuts adds its own commutators as in (F3).
The derivative and comparison attempts therefore arrive at a precise
unpaid JOINT estimate, not at physical impossibility.

## 6. Actual finite research outcome

Calculated: material q and area variation; complete volume functional;
virtual-cap stress jump; localization and shell commutators; physical
A rho scaling; induced E-dual upper bound; full two-end modal block
with forced contribution; a globally admissible comparison from the
endpoint response and actual housing/outer fields; explicit local
conormal increments and the complete observed residual.

Not calculated to a certified useful size: the simultaneous residual
pairing in FIRST_UNPROVED_ARROW.md at frozen a.
The explicit local beta_i constants do not quantify a share of S/48.
This is classification D, with no assertion of a path obstruction.

