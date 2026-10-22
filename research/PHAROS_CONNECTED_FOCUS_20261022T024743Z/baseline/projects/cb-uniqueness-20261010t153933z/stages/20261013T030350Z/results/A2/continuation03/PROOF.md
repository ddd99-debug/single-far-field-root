# A2 continuation03 — joint signed actual-source covariance

AUTHOR-UNVERIFIED working mathematics. Same original helper home and Stage08.
No descendants, submission, replacement deadline, or physical source search.
All earlier versions are preserved. This continuation uses the strict nested
original-pair entrance only; it does not narrow the fixed general CB goal.

## First formula (saved before the main derivation)

Let the original inner and outer walls be Gamma_- and Gamma_+, let
p=exp(ik d.x), q=partial_nu- U_-, r=partial_nu+ U_+, and let
H(x,z)=Re G_-(x,z) be the complete reciprocal inner-exterior Dirichlet
Green kernel, normalized by (Delta+k^2)G_-=-Id. Put

    B(x,y)=conjugate(p(x)) partial_nu+(x) Phi_k(x-y),
    xi(x)=integral_Gamma- B(x,y)q(y), delta=d.nu_+,
    C(x,z)=H(x,z)cos(k d.(z-x)),
    S(x,z)=H(x,z)sin(k d.(z-x)).

Here C is real symmetric, S real skew-symmetric, and
alpha+i beta=ik delta-xi. With complex pairings conjugate-linear in the
first entry, the two correlated terms of the actual j combine to

    j=-k Re(Bq,S delta)+(1/2)Im(Bq,S Bq)
      =(q,[B* S B/(2i)]q)-k Re(q,B* S delta).        (3.1)

The complete two-point source kernel is

    K(y,y')=(1/(2i)) integral_Gamma+^2
                conjugate(B(x,y)) S(x,z) B(z,y') dS_x dS_z.

K(y',y)=conjugate(K(y,y')). The q q and conjugate(q) conjugate(q)
parts cancel by the skew reciprocity of S; the q conjugate(q) term
and the original linear plane term remain. All inner-wall response
corrections are retained in H.

The actual affine and matched-row restrictions to be used jointly are

    S_- q=p on the COMPLETE Gamma_-,
    S_- q=p on the COMPLETE Gamma_+,
    (C+iS)(ik delta-Bq)=0.                           (3.2)

No sign or norm bound follows by simply naming K Hermitian. The next
derivation will test what (3.2) actually pays on this same q, including
all source resonances. The former condenser-radius optimization is not
repeated.

## 1. Scope, analytic meaning, and the full affine equation

Throughout closure(D_-) is compactly contained in D_+, and both are the
original complete smooth obstacles with connected own exteriors and
equal complete FF4 far fields for the one fixed p. Set
Omega=D_+ minus closure(D_-). Equality in G_+ follows at the exact scope
of accepted 4cd51a75ed22d09d, proof 0--1. Consequently U=U_- agrees with
U_+ outside Gamma_+, is zero on both complete walls, and its normal
derivative on Gamma_+ is the actual physical source r. Its shell
restriction u is nonzero. No inverse of the shell Helmholtz operator
is used here.

The accepted original source representation is

    U=p-S_-q, S_-q(x)=integral_Gamma- Phi_k(x-y)q(y)dS_y,
    V_-q=p_- on Gamma_-, V_+q=p_+ on Gamma_+,
    r=ik delta p-Dq, Dq=partial_nu+ S_-q.             (3.3)

Here V_- is the full inner trace of the single layer, V_+ its separated
outer trace, and p_-/p_+ mean restrictions, not different incident waves.
The inner equation is imposed on the entire original inner wall. D is
smooth between the separated compact walls. Thus B=M_conjugate(p) D
and all its tangential derivatives are smooth integral operators.

The complete outgoing inverse and its reciprocity are those in accepted
ccec61f8b1a236b2, proof 0.5, 1, 2 and 6. Near Gamma_+ squared,

    H(x,z)=cos(k|x-z|)/(4pi|x-z|)+h(x,z),

where h is real smooth and symmetric. In particular H is positive in
a sufficiently small deleted neighborhood of the diagonal. Its 1/|x-z|
singularity is locally integrable for surface area, uniformly in x.
All the integrals below are absolutely convergent. Source zeros are
retained; conventions at their zeros will always be specified.

There is a useful exact consequence of the INNER affine equation that
does not invert V_- at an interior resonance. Let P_- be the unique
outgoing exterior Dirichlet solution operator for the complete inner
obstacle. For any smooth inner density eta, exterior uniqueness gives

    S_-eta=P_-(V_-eta) throughout G_-.

Its normal transfer to Gamma_+ therefore satisfies

    B=mathcal B V_-,
    mathcal B g=conjugate(p) partial_nu+ P_-g,
    mathcal B(x,y)=conjugate(p(x))
                    partial_nu+(x) partial_nu-(y)G_-(x,y).
                                                               (3.4)

The kernel in the last line is smooth because the two walls are
separated. The Poisson sign is the material-normal sign in ccec proof 2.
For the actual source,

    xi=Bq=mathcal B p_- .                               (3.5)

If eta lies in ker V_-, then S_-eta vanishes in the complete own
exterior, so B eta and every separated transfer derivative vanish.
Consequently K eta=0 and (eta,B* S delta)=0. The affine functional
(3.1), the source r, and every later bound are constant on
q+ker V_-. In particular all genuine interior resonances are retained;
no least-norm representative is substituted for the physical conormal.
This is invariance of this exterior functional, not uniqueness of the
inner density from V_- alone.

Equivalently, the joint two-point kernel and its linear plane load obey

    K=V_-* [mathcal B* S mathcal B/(2i)] V_-,
    B* S delta=V_-* mathcal B* S delta.                 (3.6)

These equalities may be read as integral bilinear equalities on smooth
sources, so no unmentioned inverse, closure, or Sobolev dual convention
is needed. They show precisely how the complete affine source condition
enters the joint quadratic; it does not license a sign for its middle
Hermitian kernel.

## 2. Joint q,qbar expansion and what the matched rows actually say

Write xi=a+ib, with real a,b. Since S is real skew-symmetric,

    (xi,S xi)=2i(a,S b),
    Re(xi,S delta)=(a,S delta).

This proves (3.1), including its original linear plane term. In full,

    j=integral_Gamma-^2 conjugate(q(y)) K(y,y')q(y')
                         -k Re integral_Gamma- conjugate(q(y)) L(y),
    L(y)=integral_Gamma+^2 conjugate(B(x,y))S(x,z)delta(z).
                                                               (3.7)

Interchanging x,z shows the un-conjugated quadratic
integral S(x,z)xi(x)xi(z) is zero. This proves the cancellation of
the pure qq and conjugate(q)conjugate(q) contributions, rather than
assuming that all sine terms are odd. Hermiticity of K follows from
S*=-S. The remaining sesquilinear kernel need not be positive.

Both complete trace equations in (3.3) are now used. Extend u by zero
from Omega into G_+. The extension has zero Dirichlet trace on Gamma_-
and solves

    L(1_Omega u)=-r delta_Gamma+ in G_-,
    L(1_Omega conjugate(u))=-conjugate(r) delta_Gamma+.

The fixed outgoing inverse gives
G_-(r delta_Gamma+)=1_Omega u and its conjugate-source analogue.
Their outer traces vanish. Combining these two exact equations with
reciprocity and conjugation gives, pointwise on Gamma_+,

    H r=0, H conjugate(r)=0.                            (3.8)

These are FULL rows, not merely the single scalar equality (r,Hr)=0.
They retain every shell resonance. Conjugation of a compact shell
extension is legitimate even though conjugation of an arbitrary outgoing
exterior field would not preserve radiation.

Put alpha+i beta=conjugate(p)r=ik delta-xi. Multiplication of (3.8)
by conjugate(p(x)) gives

    C alpha=S beta, C beta=-S alpha,
    (C alpha,alpha)=(C beta,beta)=(alpha,S beta)=j.       (3.9)

Thus (3.7) equals the true matched boundary quadratic, not its value
on an arbitrary unconstrained source. With kappa=r-p^2 conjugate(r),

    4j=(kappa,H kappa)=(p^2 conjugate(r),H p^2 conjugate(r)).

The mixed terms vanish only by (3.8). Taking the real part and using
H r=0 once more yields the exact expression

    4j=integral_Gamma+^2 H(x,z)
          { [cos(2kt)-1] Re R(x,z)-sin(2kt) Im R(x,z) },
    R(x,z)=r(x)conjugate(r(z)), t=d.(z-x).              (3.10)

For clarity, this is the complete affine original-q covariance:

    R(x,z)=k^2 delta(x)delta(z)p(x)conjugate(p(z))
       -ik delta(x)p(x)conjugate(Dq(z))
       +ik delta(z)conjugate(p(z))Dq(x)
       +Dq(x)conjugate(Dq(z)).                          (3.11)

The apparent plane-plane part of (3.11) and the terms in (3.7) reconcile
through (3.8)--(3.9); the plane-plane part is not separately declared
zero. Equations (3.7) and (3.10) are equal ON the actual matched source.
Every inner response in H and every original linear cross term remains.

## 3. Exact row cancellation removes the linear sine contribution

Define the actual real symmetric and real antisymmetric covariances

    A(x,z)=H(x,z) Re R(x,z),
    I(x,z)=H(x,z) Im R(x,z).

Multiplication of H conjugate(r)=0 by r(x), followed by real and
imaginary separation, gives

    integral A(x,z)dS_z=0,
    integral I(x,z)dS_z=0                              (3.12)

for EVERY x. Symmetry gives the corresponding column identities.
Consequently every bounded real wall function psi obeys

    integral_Gamma+^2 I(x,z)[psi(z)-psi(x)]=0.           (3.13)

This uses actual matched rows and both quadratures. It is stronger than
an absolute row estimate and does not replace q by a free density.
Choosing psi(x)=2k d.x eliminates the entire linear sine term. Set

    rho(x,z)=sin(2kt)-2kt,
    C_circ=integral_Gamma+^2 I(x,z)rho(x,z),
    P=integral_Gamma+^2 A(x,z)_+ sin^2(kt),
    N=integral_Gamma+^2 A(x,z)_- sin^2(kt).

Here A_+=max(A,0), A_-=max(-A,0); N is a negative covariance mass,
not the earlier shell norm N=||u||^2. Only this section's P,N notation
is used in the new estimates. To avoid confusion in later comparisons
we also write P_cov=P and N_cov=N. Then

    4j=2(N_cov-P_cov)-C_circ.                          (3.14)

The remainder starts cubically in the separation in incident height:

    |rho(x,z)| <= (4/3)k^3 |t|^3.                     (3.15)

Indeed sin z-z=-integral_0^z(1-cos s)ds and
|1-cos s|<=s^2/2. This is a global bound, not an assumption that the
physical geometry is small relative to wavelength. No linear part of
the original plane-response sum remains in C_circ.

There is also a bounded exact version useful at large separations.
For any fixed real c, subtract the lawful row difference
psi_c(z)-psi_c(x), psi_c(x)=sin(2k(d.x-c)), to get

    C_circ=integral I(x,z) rho_c(x,z),
    rho_c=4 sin(k(d.x-c))sin(k(d.z-c))sin(kt).           (3.16)

Both formulas concern the SAME current. Formula (3.15) is the one used
for the strict local result below; no choice or optimization of an
auxiliary condenser radius enters it.

## 4. The actual signed covariance has both signs, row by row

For x with r(x)!=0, continuity and the positive diagonal singularity
of H imply A(x,z)>0 for every sufficiently close z!=x. Therefore

    m(x):=integral A(x,z)_+dS_z
         =integral A(x,z)_-dS_z >0                    (3.17)

by the true row cancellation (3.12). In particular the negative
covariance part is nonzero on an off-diagonal open set in that row.
This is a statement on the ACTUAL original source, not a sign test on
arbitrary densities. It excludes the shortcut A>=0 before any estimate
of j is made. At r(x)=0 all quantities in that row are zero; no division
or deleted source set is used there.

Both weighted quantities P_cov and N_cov in (3.14) are strictly positive.
To see this, the height ell=d.x is not constant on the compact smooth
closed wall: otherwise that two-dimensional embedded boundary would
lie in one plane, where it would be locally open and also compact.
Thus d_Gamma ell is nonzero on a nonempty open set. The actual source
does not vanish on any open patch, by the own-wall continuation argument
in ccec proof 5 (also strengthened by accepted 2c98210dc59fde04).
Choose x in that height-varying set with r(x)!=0. Near the diagonal,
A>0 and sin^2(kt)>0 on an open subset, proving P_cov>0.

By (3.17) there is z away from x with A(x,z)<0. This persists on a
product of neighborhoods. Variation of x in the direction of
d_Gamma ell makes t nonconstant there, so sin^2(kt) cannot vanish
throughout that product. Integrating on a smaller open product proves
N_cov>0. No claim about their order or their difference is made.

The matched real row admits an exact signed transport comparison:

    P_cov-N_cov
      =integral_(r(x)!=0) integral_Gamma+^2
        [ A(x,z)_+ A(x,w)_- / m(x) ]
        { sin^2(k d.(z-x))-sin^2(k d.(w-x)) }
                                          dS_z dS_w dS_x.     (3.18)

At a zero row set the integrand is defined as zero. The absolute value
of its two expanded terms is integrable, since integration in one
variable returns the original positive or negative row mass. Thus
Fubini and (3.17) prove (3.18) even if m(x) tends to zero. This is a
comparison of the actual row-balanced positive and negative covariance
distributions. It asserts no favorable ordering of their height costs.

## 5. A strict, signed actual-q bound with an evaluated positive remainder

Define, everywhere including source and kernel zeros,

    W(x,z)=|H(x,z)| |r(x)| |r(z)|,
    chi(x,z)=I(x,z)/W(x,z) when W>0, and 0 otherwise.

Then chi is real antisymmetric, |chi|<=1, and I=W chi. Define the
finite, fully evaluated actual-source quantities

    I_2=integral W chi^2
       =integral_(W>0) |H| [Im R]^2/(|r(x)||r(z)|),
    E_2=integral W rho^2,
    M_6=integral W |d.(z-x)|^6.
                                                               (3.19)

These are explicit functions of the single original q through (3.3)
and (3.11), or equivalently through the resonance-invariant affine
transfer (3.5). They are not norms of independently prescribed inputs.
The bound |chi|<=1 and the locally integrable singularity of H justify
all displayed quotients by their zero convention.

Weighted Cauchy--Schwarz gives |C_circ|<=sqrt(I_2 E_2), and (3.15)
gives E_2<=(16/9)k^6 M_6. The following proves that the first inequality
has a genuine strict loss on every actual original source under
consideration, and evaluates that loss on a concrete part of its source.

Let e=(x,z) denote an ordered wall pair, de=dS_x dS_z, and define

    D(e,f)=chi(e)rho(f)-chi(f)rho(e),
    Delta=(1/2) integral integral W(e)W(f)D(e,f)^2 de df.

Expansion gives the EXACT nonnegative remainder identity

    I_2 E_2-C_circ^2=Delta.                            (3.20)

It remains to prove Delta>0 for THIS q; nonnegativity alone is not
credited as progress. The accepted complete source theorem
2c98210dc59fde04, parts 1 and 3 and proof 3--6, applies to the original
outer source r. Its physical current

    kappa_r=Im(conjugate(r)d_Gamma r)

is nonzero almost everywhere, and in particular cannot vanish on an
open height-varying patch. Choose a point x_0 there with kappa_r!=0.
Then r(x_0)!=0. Take a tangent vector v for which BOTH

    a_0=d.v !=0,
    b_0=kappa_r(v)/|r(x_0)|^2 !=0.

Two nonzero linear covectors on a two-dimensional tangent space admit
such a vector: the union of their two kernels cannot fill that space.
Choose a smooth wall curve z(s) with z(0)=x_0 and z'(0)=v. A smooth
local phase phi of r exists near x_0. For small positive s, H(x_0,z(s))
is positive. Therefore, with e_s=(x_0,z(s)),

    chi(e_s)=-sin(phi(z(s))-phi(x_0))=-b_0 s+O(s^2),
    t(e_s)=a_0 s+O(s^2),
    rho(e_s)=-(4/3)k^3 a_0^3 s^3+O(s^4).

In particular the determinant at two actual separation scales is

    D(e_s,e_(2s))=8k^3 b_0 a_0^3 s^4+O(s^5).         (3.21)

It is nonzero for sufficiently small positive s. This is an evaluated
actual-source leading coefficient, not an arbitrary-kernel example.
Continuity away from the diagonal supplies disjoint small open pair
neighborhoods E_1 of e_s and E_2 of e_(2s), on which W>0 and D(e,f)
is nonzero for every (e,f) in E_1 times E_2. Define the concrete local
part of the remainder

    Delta_0=integral_(E_1 times E_2) W(e)W(f)D(e,f)^2 de df >0.
                                                               (3.22)

The equal contribution of the swapped product accounts for the factor
1/2 in (3.20), so Delta>=Delta_0. One can make the lower price entirely
explicit from the chosen neighborhoods: if on them W>=w_i>0,
|D|>=c_0>0, and their pair-area measures are mu_i>0, then

    Delta_0>=w_1 w_2 c_0^2 mu_1 mu_2>0.              (3.23)

Such constants are obtained by shrinking to precompact neighborhoods
of the two displayed actual pairs. They depend on this source and
geometry; no uniform numerical lower bound is claimed. This local
construction also proves I_2>0 and E_2>0.

Equations (3.14) and (3.20)--(3.23) give the new signed bound

    |4j-2(N_cov-P_cov)|
        <= sqrt(I_2 E_2-Delta_0) < sqrt(I_2 E_2),

    (N_cov-P_cov)/2-(1/4)sqrt(I_2 E_2-Delta_0)
       <= j <=
    (N_cov-P_cov)/2+(1/4)sqrt(I_2 E_2-Delta_0).         (3.24)

Every radicand here is nonnegative by (3.20). Without the local price,
the rightmost endpoint (N_cov-P_cov)/2+sqrt(I_2 E_2)/4 is a STRICT
upper bound, and the corresponding left endpoint is a strict lower
bound. An entirely explicit height-moment version is

    |4j-2(N_cov-P_cov)|
        <= sqrt((16/9)k^6 I_2 M_6-Delta_0)
        < (4/3)k^3 sqrt(I_2 M_6).                     (3.25)

Thus the sine error is paid by a cubic height difference with a
strict actual-source loss, while the complete cosine covariance keeps
its signed positive-minus-negative value. No absolute row supremum,
condenser optimization, source nonresonance, or extra measured column
has been used to obtain this estimate.
