# A3: both-source phase transfer and a complete plane-trace wall test

AUTHOR_RESEARCH. This is a bounded calculation for J033-N, not a constructed
stationary pair, independent review, or original CB/SC conclusion. The first
checkpoint's outer phase reflection overlaps M_LOW_FREQUENCY_PHASE_TEST_002,
which was subsequently read in full. It is shared preparation, not a new
carrying result. The calculations below test the remaining cross-wall and
low-frequency terms. No source is a physical control.

## 1. Actual object and dependency boundary

Fix k>0, d in S2 and p(x)=exp(ik d.x), coefficient one. Closure(A) is strictly
inside B with positive gap and connected shell Omega=B minus closure(A).
Both lawful smooth materials, whole boundaries and own exteriors have the
connectedness required by J033-N. Each U_j=p+s_j is defined only in its own
exterior, is zero on its whole wall, and only s_j is outgoing. Set

    q_j=partial_nu U_j, F=F_A-F_B, J=||F||^2/2,
    c=k/(16pi^2), f=U_A|Gamma_B.

Normals point from material into fluid. All far fields use exp(ikr)/(4pi r).
E_j, Lambda_j=L_j+iK_j and T_j are the complete exterior outgoing Dirichlet,
normal and far-field maps. Pairings <u,v>=integral conjugate(u)v use true
area, or true spherical area for far fields. K_j is REAL symmetric and
<z,K_jz>=c||T_jz||^2; it has no asserted coercivity in a strong trace norm.

Let Pz=(E_Az)|Gamma_B, Q=P^t, where t is the bilinear transpose. Thus
P*=conjugate(Q), T_A=T_B P. Put a_j=partial_nu V_j, where V_j is the
actual zero-wall response to the single determined entire incident
H_F(x)=integral conjugate(F(theta))exp(-ik theta.x)dtheta. H_F is not an
additional freely chosen physical illumination. The read and reconstructed
actual-source identities are

    Qq_B=q_A,  Qa_B=a_A,
    Q conjugate(q_B)=conjugate(q_A)+2ic a_A,
    a_B=K_B conjugate(f)/c,
    P* K_B f=c conjugate(a_A).                         (1.1)

The last line follows by conjugating Qa_B=a_A. In addition, the complete
original-plane trace representation is

    p_j=p|Gamma_j,  U_j=p-E_jp_j,
    f=p_B-Pp_A,  T_jp_j=-F_j.                          (1.2)

Thus f is never replaced by a freely selected trace. No B physical field is
evaluated on A or elsewhere inside B. Q uses the explicit mathematical layer
with its retained jump at B, as in T032 B005. The shell is not inverted and
no shell spectral component or resonance is removed.

STATIONARITY, when invoked, means stationarity for every pair of independent
smooth REAL normal velocities. It is the additional hypothesis

    Re(q_j a_j)=0 on the entire Gamma_j.                (1.3)

A local minimum implies this and nonnegative complete real Hessian. No
nonzero stationary pair is asserted to exist. On q_j!=0 define the real
beta_j by a_j=i beta_j conjugate(q_j). At a normal zero (1.3) does not imply
a_j=0; no global beta is inferred there.

Dependencies actually used: T032 candidate002 PROOF sections 1-3 give the
fixed-pair complete forward Taylor theorem and exact zero-wall jets; B005
and M006 give (1.1); A001 gives actual adjoint transfer; A2 DERIVATION gives
the full Hessian, which is displayed again below for the new substitution.
Their prior verdicts are not premises. D012 and D2_007 are context only.

## 2. Both source identities in the full phase-transfer map

For this section ONLY suppose both normals are nowhere zero. This is a
subclass test of a surviving case, not a reduction of all lawful pairs.
Define m_j=q_j/conjugate(q_j) and the antilinear pointwise involutions
R_jz=m_j conjugate(z). Their unit modulus is in ordinary pointwise norm,
not in the radiation norm. Define the complete complex-linear cross map

    D=P M_mA-M_mB conjugate(P).                        (2.1)

Then D conjugate(z)=P R_Az-R_B Pz. The map compares the two actual phase
reflections after the full cross-wall continuation; it has the complete
smooth cross-wall kernel, not a selected matrix or finite angular model.

The source constraints imply TWO exact null vectors of its Hilbert adjoint:

    D* q_B=0,      D* K_B f=0.                         (2.2)

Here is the full substitution. From (1.1) and stationarity,

    Q conjugate(q_B)=(1-2c beta_A)conjugate(q_A),
    P*q_B=(1-2c beta_A)q_A,
    Q(beta_B conjugate(q_B))=beta_A conjugate(q_A),
    P*K_B f=-ic beta_A q_A,
    K_Bf=-ic beta_B q_B.

Since D*=M_conjugate(m_A)P*-Q M_conjugate(m_B), its first value in (2.2)
is the difference of two copies of (1-2c beta_A)conjugate(q_A). Its second
value is the difference of two copies of -ic beta_A conjugate(q_A).
Both source phases, the same residual source, and the full return are used.

When F!=0 these null vectors are linearly independent. If K_Bf=lambda q_B,
then a_B=conjugate(lambda)conjugate(q_B)/c. V_B and
conjugate(lambda)conjugate(U_B)/c have identical zero values and identical
normal data on the whole B wall. Local distributional Cauchy-zero extension
and continuation in the connected OWN exterior identify them there. V_B is
O(1/r), since F is smooth and its Herglotz wave and outgoing response have
that decay. The other field retains the plane exp(-ik d.x) unless lambda=0.
Hence lambda=0; then <f,K_Bf>=c||F||^2 gives F=0, a contradiction. This
proves independence using the actual source type, not a generic-rank claim.

Consequently a hypothetical nonzero stationary pair requires

    dim ker(D*)>=2, including the distinct actual directions q_B and K_Bf.
                                                               (2.3)

This is a useful way to locate the unpaid rigidity, NOT an exclusion. The
first failed implication in this attack would be

    D*q_B=D*K_Bf=0  ==>  K_Bf=0.                     (UNPROVED)

It would require a full phase-transfer kernel rigidity theorem, for example
that its kernel under these hypotheses is at most one-dimensional. Neither
outgoing uniqueness, Qq_B=q_A, radiation positivity, nor the old phase polar
proves that theorem. D is a difference of two different continuations with
variable phase multipliers; outgoing uniqueness for P does not prove
injectivity or kernel dimension for D*. No arbitrary kernel with this defect
is presented as a physical counterexample.

Equivalently, the A-stationary real controls and B-stationary real controls
give, for EVERY smooth complex z on A,

    <f,K_B P R_A z>=-conjugate(<f,K_B Pz>),
    <f,K_B R_B Pz>=-conjugate(<f,K_B Pz>).

Their difference is <f,K_B D conjugate(z)>=0. Thus inserting both sources
in the outer phase cancellation produces an exact orthogonality, not a
positive remainder. This reformulates the actual real phase-map problem;
it is not a new surjectivity or controllability result.

## 3. A different concrete motion: both original-plane trace quadratures

Continue the nowhere-zero-normal subclass for now. Unlike Re(f/q_B), the
following two velocity pairs cannot BOTH vanish, since p never vanishes:

    h_j(alpha)=Re(exp(i alpha)p_j/q_j),  alpha real,
    r_j=R_jp_j=m_j conjugate(p_j),
    z_j(alpha)=q_j h_j(alpha)
              =[exp(i alpha)p_j+exp(-i alpha)r_j]/2.   (3.1)

These are actual real velocities of the existing walls. Alpha indexes real
geometry directions at this fixed pair; the incident remains exactly p.
Each chosen direction is smooth with finite seminorms on the fixed compact
walls. Disjoint collars and the fixed forward Taylor theorem pay a sufficiently
small finite deformation in it. There is no uniform assertion as min|q|
decreases or the pair varies.

Define the complete output of the reflected plane traces by

    G=-T_A r_A+T_B r_B.

Using (1.2), the exact first derivative is

    F'[h(alpha)]=[exp(i alpha)F+exp(-i alpha)G]/2.       (3.2)

Both real quadratures of stationarity, alpha=0 and alpha=pi/2, therefore
give the FULL complex identity

    <F,G>=-||F||^2.                                   (3.3)

For example G=T_B(R_Bf-D conjugate(p_A)); the D-term is orthogonal to F
by section 2. This explicitly checks (3.3) against BOTH source returns,
rather than imposing it on an independently chosen reflected output.

The radiation part of the Hessian is consequently EXACTLY

    ||F'[h(alpha)]||^2
       =||F||^2 sin^2(alpha)+(||G||^2-||F||^2)/4,       (3.4)

with ||G||>=||F||. The cancellation required by stationarity again does not
give a negative radiation term. The residual-curvature terms must decide it.

## 4. Complete low-frequency Hessian on those actual motions

For arbitrary real h_A,h_B, let z_j=q_jh_j. The exact zero-wall jets are

    W_j=-E_jz_j,
    Z_j|Gamma_j=2h_j Lambda_jz_j+H_jh_j^2q_j.

The curvature/second-acceleration contributions disappear AFTER pairing
with the stationary residual, not from the forward equation. The full
quadratic form is

    H(h_A,h_B)=||T_Az_A-T_Bz_B||^2
      +2Re integral_A a_Ah_A Lambda_Az_A
      -2Re integral_B a_Bh_B Lambda_Bz_B.              (4.1)

For the new motions (3.1), set epsilon_A=+1, epsilon_B=-1 and define actual
full-operator scalar quantities

    C0=sum_j epsilon_j integral_j beta_j
                    [conjugate(p_j)Lambda_jp_j+conjugate(r_j)Lambda_jr_j],
    Cplus=sum_j epsilon_j integral_j beta_j conjugate(r_j)Lambda_jp_j,
    Cminus=sum_j epsilon_j integral_j beta_j conjugate(p_j)Lambda_jr_j.
                                                               (4.2)

All are determined by this same geometry, original plane, and residual.
They are not free entries of a signed matrix. Direct multiplication gives

    H(h(alpha))=H0+Hc cos(2alpha)+Hs sin(2alpha),        (4.3)
    H0=(||F||^2+||G||^2)/4-Im(C0)/2,
    Hc=-||F||^2/2-Im(Cplus+Cminus)/2,
    Hs=-Re(Cplus-Cminus)/2.

To check every factor, for one wall

    2Re integral a h Lambda(qh)
      =-(1/2)Im integral beta [conjugate(p)Lambda p
         +conjugate(r)Lambda r
         +exp(2i alpha)conjugate(r)Lambda p
         +exp(-2i alpha)conjugate(p)Lambda r].          (4.4)

The first norm in (4.1) includes the complete cross-wall return and ALL
angular modes. No mixed source term is added: A2 reconstructs that its
mixed source derivative is precisely the radiation covariance already here.

This gives a specific executable analytic test without a numerical scan:
the least Hessian value in this actual two-dimensional direction family is

    H0-sqrt(Hc^2+Hs^2).                               (4.5)

Strict negativity supplies a finite smooth direction and hence, by the
fixed-pair Taylor theorem, an actual small lawful descent. No inequality
forcing strict negativity in (4.5) has been derived from the actual source
identities. This is not presented as an arbitrary Schur condition: (3.1)
fixes the source-dependent velocities and (4.2)-(4.4) retain their entire
physical response.

## 5. Where the hoped-for sign is lost, including outgoing radiation

The original-plane part of (4.2) can be evaluated further, not left as an
unknown load. Since Lambda_jp_j=ik(d.nu_j)p_j-q_j and
beta_jq_j=i conjugate(a_j), reciprocity gives

    Im sum_j epsilon_j integral_j beta_j conjugate(p_j)Lambda_jp_j
       =k sum_j epsilon_j integral_j beta_j(d.nu_j)+||F||^2.       (5.1)

Indeed integral_j a_jp_j=-<F,F_j>, so
Im integral beta_j conjugate(p_j)q_j=-Re<F,F_j>. Taking the A-minus-B
difference gives the final ||F||^2 in (5.1). Consequently

    H0=(||G||^2-||F||^2)/4
       -(k/2)sum_j epsilon_j integral_j beta_j(d.nu_j)
       -(1/2)Im sum_j epsilon_j integral_j beta_j conjugate(r_j)Lambda_jr_j.
                                                               (5.2)

There is no divergence theorem cancelling the beta-weighted normal integral;
beta is a variable actual source ratio. The remaining r_j solve their
complete outgoing exterior problems. They are not p_j or an incoming field.

The exact cross term, with all outgoing imaginary parts retained, is

    E:=Cminus-conjugate(Cplus)
      =sum_j epsilon_j <p_j,
          ([M_beta_j,L_j]+i(M_beta_j K_j+K_j M_beta_j))r_j>.        (5.3)

This follows from Lambda_j*=L_j-iK_j, not by treating Lambda_j as real.
It yields Hc=-||F||^2/2-Im(E)/2 and Hs=Re(E)/2.
Neither the commutator with L_j nor the variable anticommutator with K_j
has a sign supplied by positivity of K_j. Their sum is exactly the weighted
imaginary part of the full outgoing response, not a discarded small tail.

Equations (5.1)-(5.3) are the nonautomatic same-source substitution for the
new wall family. They leave the reflected-trace weighted DtN terms unpaid.
The old high-frequency polars constrain local phase derivatives; they do
not determine these global low-frequency quantities. No phase critical-point
assumption was made in this calculation, so zero-free critical-phase normals
are genuinely included, rather than removed by a phase-coordinate argument.

## 6. Test of the vanishing-speed outer exception using the actual shell

The special outer case Re(f/q_B)=0 is not excluded merely by section 2.
Write f=i t q_B with t smooth real when q_B is nowhere zero. Do NOT divide
by t at its zeros. Define the actual piecewise difference

    W=U_A in Omega, W=U_A-U_B=E_Bf in G_B.

W has zero A trace, continuous B trace f, and

    partial_nuB W|outside-partial_nuB W|inside=-q_B.    (6.1)

This is exactly the actual source-layer field of B005; it retains the B
jump. On t!=0 only, the jump is i f/t. Thus it is not a homogeneous
passive transmission problem to which one can apply zero-source radiation
uniqueness. The coherent original-plane B source supplies that jump.

With g=partial_nuB U_A=q_B+Lambda_Bf, the complete shell Green identity
(zero inner value, no shell inverse) gives

    0=Im integral_B conjugate(f)g,
    integral_B t|q_B|^2=c||F||^2.                      (6.2)

Outer stationarity K_Bf=-ic beta_Bq_B gives independently

    integral_B beta_B t|q_B|^2=-||F||^2.               (6.3)

These are actual-source equations with the outgoing imaginary term paid.
They are compatible as integrated signs because t and beta_B have no proved
pointwise ordering. No arbitrary t or beta is selected to claim a physical
example. Both inner identities still impose section 2's full phase-transfer
null conditions. Treating (6.1) as a source-free or passive jump would be a
concrete incorrect physical substitution. The exact exceptional trace's
existence or exclusion remains undetermined.

## 7. Degenerate normal zeros: finite undivided tests, no limiting shortcut

The original problem retains every zero of either normal. The undivided
stationary and Hessian formulas (1.1), (1.3), (4.1) remain the controlling
equations. For every FIXED eta>0 one has the lawful global real motions

    h_j^(eta,alpha)=Re[exp(i alpha)p_j conjugate(q_j)/(|q_j|^2+eta^2)],
    v_j^eta=p_j|q_j|^2/(|q_j|^2+eta^2),
    r_j^eta=q_j^2 conjugate(p_j)/(|q_j|^2+eta^2),
    q_jh_j^(eta,alpha)=[exp(i alpha)v_j^eta+exp(-i alpha)r_j^eta]/2. (7.1)

All functions here are smooth, including at arbitrary degenerate normal
zeros. Insert them directly into (4.1), WITHOUT global beta_j. Define
X_eta=-T_Av_A^eta+T_Bv_B^eta and Y_eta=-T_Ar_A^eta+T_Br_B^eta. The exact
two-quadrature stationarity identity is

    <F,Y_eta>=-conjugate(<F,X_eta>).                   (7.2)

There is no claim that X_eta approaches F in a norm adequate for the Hessian.
The zero sets have not been presumed to have measure zero; nor are the
derivatives of these quotient cutoffs uniform as eta goes to zero. Normal
zeros may carry nonzero a_j, and their terms are not deleted. Every fixed
eta test is actual and lawful; no sign for its complete Hessian has been
proved. Thus (7.1) records how to retain degenerate cases, not a claimed
extension of the zero-free exclusion (no such exclusion was proved).

For comparison the globally smooth phase-transfer kernel without division is

    D0=M_conjugate(q_B) P M_qA-M_qB conjugate(P)M_conjugate(q_A).

The actual inner source condition gives D0*1=0 everywhere, including zeros.
Inferring an additional beta_B null vector here requires a legitimate smooth
whole-wall beta_B; it must not be silently recovered by division at zeros.

## 8. Bounded research outcome and reproducibility

Reproduce (2.2) from the displayed actual-source equations and the true
adjoint of (2.1). Prove independence by the actual Herglotz/plane Cauchy
comparison. Insert the two original-plane quadratures into the full real
Hessian and expand to obtain (4.3)-(4.5); (5.1) follows from the same original
plane's DtN equation, while (5.3) uses the full outgoing adjoint. Finally use
the connected shell's Green identity and the retained B jump for (6.2).
Everything is exact symbolic analysis of complete physical operators; no
numerical scattering, finite modes, searches, services, descendants or
model tests were used.

The outer reflection calculation is shared/old preparation. The additions
here are an explicit two-source kernel test, the complete response of the
specific paired plane-trace real motions, and the retained-jump check of
their exceptional outer cancellation. They locate a researched failure of
the attempted sign closure; they establish no new physical bridge or state.

ONE FIRST OPEN ARROW: exclude a nonzero radiative null direction K_Bf of
the complete actual phase-transfer map under BOTH source identities, or
extract a negative complete real Hessian direction from those same data.
In the kernel attack the exact unpaid implication is the one marked
UNPROVED after (2.3). No kernel rigidity or required sign in (4.5) is proved.

CB and SC remain unresolved. Even exclusion of nonzero stationary local
minima would not itself prove uniqueness, compactness, or existence of a
distinct equal-data pair. Mathematical verification/service submission:
NOT_SUBMITTED. Native lifecycle belongs to M; no self-close is performed.

Terminal verdict for this bounded author report: CHECKPOINT.
