## 6. A different finite spatial test: the full amplitude-weighted cost

Return to the same f=a psi and v=R_-f. Define the continuous H1 form

 S_rho(v,w)=int[2rho grad v.grad conjugate(w)
                                      -(k^2rho+a)v conjugate(w)].

All its terms are finite by (2.1), bounded rho, and H1 regularity.
For two actual H1 fields Lv=-f and Lw=-g, with f,g of the source class
used here, the polarized amplitude identity is

 S_rho(v,w)=int conjugate(w)v d sigma
          +int rho[f conjugate(w)+v conjugate(g)].       (6.1)

For smooth fields this is L(v conjugate(w)) paired with rho_ext.
For H1 fields it follows without a product regularity assumption:
polarize (2.1), and test each weak equation by rho times the other
field, which has zero trace on BOTH physical walls. Multiplication
by the Lipschitz rho is bounded on H1; (2.1) pays the literal source
products. Approximation then gives (6.1). In the self-pairing, g=f,
the complete inner sigma term is |q||Tr_-v|^2=0, hence

 C_out+B_R(v)=S_rho(v,v)-2 Re F_a(rho v),
 B_R(v)=2 int_R |a_R||Tr_R v|^2.                         (6.2)

This is finite and includes the entire regular-sheet cost, even when
R is empty. Every other stratum remains in the volume terms. It assumes
no form-domain entrance of v/rho and no vanishing of t. Its exact first
unpaid reverse estimate is

 S_rho(v,v)-2 Re F_a(rho v)<=B_R(v),                     (6.3)

or a genuinely independent upper bound tending to that right side.
By (6.2), (6.3) is equivalent to C_out=0 for this particular source.
Merely calling S_rho or a complement positive gives the wrong direction.

There is a concrete elementary check on any universal sign inference:
inside a fixed ball in the ORIGINAL nonzero set {rho>0}, take a smooth
compactly supported real chi and w_N=chi exp(iN xi.x), |xi|=1. Then

 S_rho(w_N,w_N)=2N^2 int rho chi^2+O(1)>0

for large N. This tests only the quadratic-form claim S_rho<=0; these
functions are not asserted to be canonical responses or new physical
fields. It does not refute (6.3) for the actual source.

The full spectral decomposition does not remove the unsigned terms.
For finite Dirichlet spectral sums w=sum c_i e_i, put
M_ij=int rho e_i e_j and H_ij=2 int_R |a_R|e_i e_j. Direct integration
using (1.1), with both zero wall traces, gives

 S_rho(e_i,e_j)=(lambda_i+lambda_j-2k^2)M_ij+H_ij.       (6.4)

For w=w_0 from (3.2), interpreted by convergence of the entire partial
sums in H1,

 S_rho(w_0,w_0)
 =sum_ij (lambda_i+lambda_j-2k^2)M_ij c_i conjugate(c_j)
                                      +B_R(w_0),
 2 Re F_a(rho w_0)
 =sum_ij (lambda_i+lambda_j-2k^2)M_ij c_i conjugate(c_j). (6.5)

No absolute double-series assertion is needed; these are the limits
of the stated finite spectral sums. All lambda_i<k^2 remain and the
matrix M is generally not diagonal. Write z=z_t+e_v, with EVERY
resonant coefficient from (3.3). Since Lz=0, (6.1) gives

 S_rho(w_0,z)=int w_0 conjugate(z)d sigma+F_a(rho z),
 S_rho(z,z)=int |z|^2 d sigma.                          (6.6)

Equations (6.5)--(6.6) recover exactly (6.2). In particular F_a(E)=0
does not imply F_a(rho E)=0. The surviving resonant and lift terms
cannot be discarded to assign a favorable sign to the complementary
sum. This checks the whole spatial test, rather than only its top
positive term.

## 7. Conditional phase analysis of the ACTUAL response

This section works with v itself, not v/rho. It computes its radial
and phase cross terms and its actual two-wall conditions. It does not
reuse the old homogeneous-g energy identity as a new independent row.

Define the phase-lifted finite measure sigma_hat as follows. Over a
regular sheet point put mass |a_R| at each of alpha_R and alpha_R+pi;
over an inner wall point put mass |q| at alpha_-; over an outer wall
point put mass |r| at alpha_+. The physical point is retained as well
as the circle coordinate. Thus its projection to physical space is
exactly sigma. For an H1 physical field w let

 W_w=phase pushforward of (Tr w) sigma_hat,
 B(w)=int |Tr w|^2 d sigma_hat,
 M=theta_*(rho dx), W=phase pushforward of sigma_hat.

The trace bound (2.1) makes W_w a finite complex measure. For a
circle function h and physical w, the notation w-h means its actual
value off Z and its TWO separate sheet traces in this lifted measure.
No phase at a critical zero of zero weight is prescribed.

The full phase-composition law, reconstructed from (1.1), is

 L(rho h(theta))_ext=a(h+h'')(theta)dx+sigma_hat[h],       (7.1)

for smooth periodic h, where the last term means the physical measure
with the specified sheet and two-wall values of h. The map
z -> |z|h(arg z) is Lipschitz, with gradient bounded by C_h|grad U|.
Its regular-sheet jumps give the two terms stated above. The same
small-ball and small-gradient-wall cutoff proof used in a47 removes
the other strata: no additional distribution is asserted there. Thus
(7.1) holds globally and in H^-1. Its pairings with H1 fields extend
by (2.1), so no C1 hypothesis on this v is needed.

Let theta_*(a dx)=m(t)dt. To prove this density and its regularity,
first regard it as a measure and test (7.1) by 1. It obeys

 m''+m=k^2 M-W.                                         (7.2)

The Fourier coefficients away from +/-1 are O(n^-2), since the right
side is a finite measure. The entire measure therefore has a
continuous density. Its second derivative is a finite measure, so
m is Lipschitz and m' is BV. The two first coefficients are retained,
not inverted or set to zero.

Current conservation div J_U=0, tested by a phase function with a
cutoff zero at rho<epsilon, gives

 theta_*(mu dx)=kappa dt,
 kappa=(2pi)^-1 int mu>0,
 m>=kappa/||rho||_infinity>0.                            (7.3)

The cutoff error is bounded by C int_(0<rho<2epsilon)|grad U|^2 and
tends to zero. The full walls have J_U=0. Thus no boundary current
is omitted. Equation (7.3) uses the strictly positive phase energy
in (1.1), not a presumed nonzero period at a newly chosen locus.

Now define the response moment n initially as theta_*(a v dx), and
C=theta_*(rho f dx). Its complete weak Green row is

 n''+n=-C-W_v,
 C=c(t)dt, c=kappa P_mu psi in L_infinity(S1).           (7.4)

Indeed test Lv=-f by rho h(theta), which vanishes on both walls,
and use (7.1) for the other Green row. The inner term of W_v is zero
because Tr_-v=0, while its outer term is |r|t at phase alpha_+;
both regular-sheet phases remain. Fourier inversion as for (7.2)
gives n Lipschitz with BV derivative. Therefore

 h=P_a v=n/m is Lipschitz, h' is BV,
 eta=v-h(theta), P_a eta=0.                             (7.5)

This regularity of P_a v is a statement about the admitted response
projection. It says nothing about the domain of v/rho. The exact
coefficient equation is

 (m^2 h')'=-m[C+W_v-h W+k^2 h M].                       (7.6)

All products with measures use continuous circle representatives.
The unknown actual outer trace occurs in W_v; (7.6) cannot be used
as an estimate independent of that trace.

## 8. Every radial/phase cross term, including the source and walls

All the following finite quantities refer to v and h from (7.5):

 E_eta=int rho|grad eta|^2 off Z,
 T_h=int m|h'|^2,
 A_eta=int a|eta|^2,
 M_eta=int rho|eta|^2,
 G_eta,h=int rho eta conjugate(h(theta)),
 C_eta,h=int rho grad eta.beta conjugate(h'(theta)),
 F_eta=int rho f conjugate(eta),
 B_eta=int |Tr v-h|^2 d sigma_hat.                      (8.1)

The off-Z gradients include the ordinary derivative of h(theta).
Their weighted energies are finite because h' is bounded and
int a<infinity. Ordinary spatial H1 regularity of h(theta) is neither
needed nor asserted. In particular the distinct sheet values stay in
B_eta. Its physical-wall pieces are exactly

 int_Gamma- |q||h(alpha_-)|^2
       +int_Gamma+ |r||t-h(alpha_+)|^2.                  (8.2)

These are the actual inner condition eta=-h(alpha_-), and actual
outer condition eta=t-h(alpha_+). Setting eta=0 at either wall would
change the test. On a sheet the two residual values are
Tr_R v-h(alpha_R) and Tr_R v-h(alpha_R+pi).

For smooth h_j converging to h by circle mollification, define
eta_j=v-h_j(theta). Then

 R_j=int a eta_j conjugate(h_j''(theta))
     =int m(h-h_j)conjugate(h_j'')dt ->0.                (8.3)

The bound is ||m||_infinity ||h-h_j||_infinity TV(h'). This pays
the entire BV angular second derivative, including its singular part.
All volume energies converge since m is bounded and h_j' converges
in L2; all lifted sheet/wall terms converge by uniform convergence.

Expanding B_eta and inserting (7.2), (7.4), then using (8.3), gives

 2T_h=B(v)-B_eta+int m|h|^2+k^2 int rho|h(theta)|^2
                                      +2 Re F_a(rho h(theta)). (8.4)

For clarity, the algebra before the limit is
B(eta_j)=B(v)-2 Re int conjugate(h_j)dW_v+int|h_j|^2dW.
Replace W_v by -n-n''-C and W by k^2M-m-m'', and integrate twice on
the circle. The derivative terms are -2 int m|h_j'|^2+2 Re R_j.
This establishes the displayed signs and retains every wall measure.

Expand the finite spatial identity (6.2):
E(v)=E_eta+T_h+2 Re C_eta,h,
int a|v|^2=A_eta+int m|h|^2,
int rho|v|^2=M_eta+int rho|h|^2+2 Re G_eta,h.
Subtract (8.4). The COMPLETE response-residual identity is

 2E_eta+4 Re C_eta,h
 =A_eta+B_eta+k^2 M_eta+2k^2 Re G_eta,h+2 Re F_eta.       (8.5)

This is the actual forced analogue of a phase-fiber Dirichlet identity.
In particular its forcing has NOT been set to zero by P_a psi=0:

 F_eta=int mu psi conjugate(eta),
 |F_eta|<=(int mu|psi|^2)^(1/2)(int mu|eta|^2)^(1/2).    (8.6)

The first factor is strictly positive for this source and is at most
||rho||_infinity^(1/2) delta_a. It has no small parameter. Similarly
G_eta,h need not vanish, because P_a eta=0 concerns a dx, not rho dx.

The gradient cross term is equally explicit. On complete regular
phase fibers Sigma_t, with dmu_t=rho|beta|dH2, put

 H_v(t)=int_Sigma_t rho (beta/|beta|).grad v dH2,
 D_v(t)=H_v(t)-m(t)h'(t).

Local coarea charts and exhaustion, followed by Cauchy--Schwarz, give

 int |H_v|^2/m <=int rho|grad v|^2,
 C_eta,h=int D_v conjugate(h')dt.                       (8.7)

At beta=0 use D_theta w=0 and define grad_perp w=grad w; otherwise
D_theta w=beta.grad w/|beta|^2 and
grad_perp w=grad w-beta D_theta w. There is an exact conditional
variance decomposition, with no assumed gap:

 E_eta=int |D_v|^2/m
       +int a|D_theta eta-D_v(theta)/m(theta)|^2
       +int rho|grad_perp v|^2.                         (8.8)

Indeed P_a(D_theta eta)=D_v/m by the definition of H_v. Orthogonal
variance decomposition in each complete fiber gives the first two
terms; pointwise normal/tangential orthogonality gives the third.
Thus all gradient cross terms in (8.5) are accounted for. Completing
the square in D_v and h' returns (8.4) and (6.2), not a new upper bound.

There is also an exact weak radial interpretation without an unpaid
singular integral. Define the circle distribution b_v by

 <b_v,chi>=int rho beta.grad v chi(theta)+int a v chi'(theta).

Both integrals are finite: rho beta is bounded and a v is integrable.
Then b_v=H_v-n', b_1=-m', and

 D_v=b_v-h b_1.                                         (8.9)

On any off-nodal submersion chart, integration by parts identifies b_v
with the pushforward of v beta.grad rho. Equation (8.9) is its complete
weak radial covariance, defined on the WHOLE shell by the two finite
integrals. No unproved absolute integrability of that singular density,
no deleted critical distribution and no zero cross term is presumed.
The coefficient is tied to the original source through

 C_eta,h=int rho beta.[grad R_-(a psi)-h'(theta)beta]
                                                conjugate(h'(theta)). (8.10)

Every object in this formula comes from U=p-S_-q and the actual
outgoing response. It is not an independent free density or an
unspecified correction. Its elementary bound
|C_eta,h|<=sqrt(E_eta T_h) is finite, but has no strict absorption
coefficient and no favorable sign for (6.3).

## 9. Conditional-fiber estimate attempt and the exact unpaid input

One possible next estimate would bound the complete weak covariance
D_v and the two radial terms in (8.5) by a strictly smaller part of
the full transverse/conditional energy in (8.8), while preserving
(8.2) and the actual source factor in (8.6). Neither P_a eta=0 nor
F_a(E)=0 provides such a bound. Fiber averaging alone controls variance
only after a genuine fiber Poincare/coercivity premise; no such premise
has been proved for these actual phase fibers, which need not form a
regular fibration and may have disconnected components and critical loci.
In particular zero average on the WHOLE fiber is not automatically
zero average on each component. No spectral gap is assumed here.

The exact external comparison inspected was Legoll--Lelievre,
*Effective dynamics using conditional expectations*, arXiv:0906.4865v1
(the current listed arXiv version), Proposition 3.1 and its proof,
with Lemmas 2.2 and 3.2 and definitions (9)--(13). Its conditional
measures live on levels of a smooth real reaction coordinate with a
gradient bounded above and away from zero. Its error bound additionally
assumes a uniform logarithmic Sobolev constant on those measures and
bounded tangential coupling. The proof explicitly spends these premises
to control the conditional covariance. Our circle-valued singular
phase, a-weight, nodal strata and unknown fiber coercivity have not
been shown to satisfy them. No theorem from that paper is imported
into this proof. The direct calculations (7)--(8) above replace, rather
than assume, the derivative-commutation step for the actual field.

Two precise attempted implications have therefore failed to close:

* The actual trace inserted into B* does not become an annihilator by
  the canonical normal equations. Its full factorization is (4.2),
  and the two tested real components are both retained in (4.4).
* Small extension energy and the O(delta^3) source pairing in the
  collar do not make the commutator small. Equations (5)--(13) of the
  included collar calculation identify its exact surviving surface
  source and outgoing correction, for this particular trace test.

The second spatial amplitude/conditional-fiber test remains an honest
candidate mechanism, but its first missing inequality is (6.3), with
all terms explicitly given by (6.2), (8.1)--(8.10). The source-specific
claim (6.3) has not been refuted; no actual violating trace was built.
The elementary high-frequency test only refutes the generic sign
shortcut specified after (6.3). No physical counterpair, extra measured
incident column, material continuation or geometry modification occurs.

## 10. Exact comparison with the bounded source, if one uses it

The preceding tests use only the original a-source. To prevent an
implicit substitution in any downstream estimate, define P_mu and
e_mu by the corresponding full-E least-square problem in L2(mu dx),
and put phi_mu=P_mu(p-e_mu), psi_mu=p-e_mu-phi_mu(theta),
f_mu=mu psi_mu. Direct subtraction, with the original (1.2) unchanged,
gives

 xi=(e_a-e_mu)+(phi-phi_mu)(theta),
 f_mu=rho f_a+mu xi,
 R_-f_mu=R_-(rho f_a)+R_-(mu xi).                        (10.1)

This is the only conversion used if bounded-source regularity is
desired. It does not identify v_a with v_mu, or their outer traces.
Alternatively let M_a=rho_ext v_a on G_-. Product differentiation
using (1.1), interpreted by (2.1), gives the combined H^-1 distribution

 C_a=L M_a+rho f_a
  =[2grad rho.grad v_a+(a-k^2rho)v_a]dx
     +2|a_R|Tr_R v_a H2|R+|r|t_a dS_Gamma+,
 v_mu=M_a+R_-(C_a+mu xi).                               (10.2)

The inner term is |q|Tr_-v_a=0, explicitly evaluated. The whole outer
term |r|t_a is precisely one of the costs under study; it cannot be
removed in a supposed small correction. In this distributional form,
C_a=div(v_a grad rho_ext)+grad rho_ext.grad v_a, which is H^-1.
Individual summands need not be assigned stronger separate regularity.
Thus any estimate transferred from the bounded source must pay (10.1)
or (10.2) in full. No new source is introduced into (4)--(9).

## 11. Physical consumer and scope

The original joint q/r source relation yields the exact compact W_1
and the full source compatibility in (3). Inserting the PARTICULAR
trace in the real adjoint yields (4.2)--(4.4), then the complete collar
commutator calculation. The different amplitude test yields (6.2),
with the source-specific fiber expansion (8.5)--(8.10). The small
collar source term and the improved literal regularity in (2.5) are
valid author-level information; neither bounds C_out by zero or a
smaller independently controlled quantity.

The physical next arrow is still a proof of (6.3), or another actual
q/r estimate implying C_out=0. If paid, (2.6) gives nonradiation on
the complete outer exterior, including critical r zeros. Formula (3.4)
then retains the positive inner-plane return delta_a^2; an opposite
return estimate would still be needed for N exclusion by this source.
General N, general X, general CB and SC remain separately OPEN.

This whole argument is an author derivation, not a collection of new
fact-graph building blocks. The only accepted inputs are the three
specified existing facts. Every new internal transition remains inside
this one unverified object until main authorizes a complete review.
