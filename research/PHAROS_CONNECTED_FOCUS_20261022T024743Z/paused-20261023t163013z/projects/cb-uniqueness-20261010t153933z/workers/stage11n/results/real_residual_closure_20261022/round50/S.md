# N50 — quantitative original-target price in a fixed Gevrey profile norm

execution_backend: PHAROS. Worker stage11n, continuation round50.
Status: AUTHOR_UNVERIFIED. This is one complete price candidate, not an
accepted fact. No native gate is authorized or invoked. N49 is preserved.
This is an INCOMPLETE H INPUT: no same-instance affordable half-step,
first reentry, or original equal-FF4 pair is asserted.

## Fixed physical data and observer

Fix k>0 and d in S² before geometry, with the sole incident field
p(x)=exp(ik d·x), coefficient one. A legal CB material is nonempty,
bounded and path connected; its complete boundary is connected, compact,
embedded, one-sided and C∞; its own complete exterior is connected.
Normals point from material to fluid. For a material E, write
U_E=p+s_E, q_E=partial_nu U_E, and E_E^+g for the complete outgoing
Dirichlet solution with boundary value g. An outgoing field has FF4
w(r theta)=exp(ikr)F_w(theta)/(4pi r)+O(r^-2).

Let D compactly contained in B be an actual legal pair with connected
B\closure(D), with closure(B) inside {|x|<44/k}. Neither wall is
removed. The application is a fixed finite, strictly positive-h
0344a2af43a272ae seed, with its original B and original same root.

The master spaces are unchanged:
  A={50/k<|x|<52/k}, A+={46/k<|x|<54/k},
  Obs(w)=(w|A,F_w),
  ||w||_X²=||w||_H²(A)²+||F_w||_H²(S²)²,
  ||w||_Y+²=||w||_H²(A+)²+||F_w||_H²(S²)².
X is the real Hilbert closure of observations of smooth outgoing
Helmholtz fields on {|x|>44/k}. All angular data and all components of
each complex field are retained. Norm weights, annuli and k,d are fixed.
Two auxiliary spheres used in the proof are S_1={|x|=48/k} and
S_0={|x|=47/k}; they are not physical material walls.

Assume D has the protected real analytic wall patch and actual
transverse conormal zero supplied by accepted0344. Choose one injective
actual q_D chart x(w), w in an open disk W+ in R², so
q_D(x(w))=w_1+i w_2. Fix a closed annulus K compactly contained in
W+\{0}, with nonempty interior. Let dS=mu(w)dw in this chart.
All supports below are contained in K; zero extension is part of every
norm. Fix s>1 and a profile radius rho>0 BEFORE the target and its
requested accuracy. This radius does not vary with the target or eta.

For a real smooth scalar a supported in K define
  |a|_(s,rho)=sum_alpha rho^|alpha|/(|alpha|!)^s
                                ||partial^alpha a||_infinity.
Let G be the real Banach space of such functions with finite norm, and
G_0={a in G: integral_K mu a dw=0}.
These are precisely fixed-radius profiles of R18 at the current base
f=0, where its reference measure is this actual mu. This statement
does not reset the reference measure or widths at a new physical state.

## Complete real operator and feasible price

Fix an integer j>=6. The full linear control space is
  U_phys=H^j(Gamma_D;R) direct-sum H^j(Gamma_B;R) direct-sum G_0
with the sum norm. Write r(x(w))=rhat(w) and extend it by zero.
The actual augmented response, interpreted as a real linear map, is
  L(f_D,f_B,rhat)
    =Obs{E_D^+(q_D f_D)-E_B^+(q_B f_B)
                       +(i/4)E_D^+(r/bar q_D)}.             (S1)
The ordinary slots allow the COMPLETE inner and outer walls.
The second slot uses the actual q_B, never partial_nu U_D on Gamma_B.
The last slot is an effective compensated phase direction, not a free
ordinary first derivative. R18 realizes its sign by using the minus
physical U_D response. Its geometric implementation remains a separate
obligation.

The physical feasible subset consists of smooth ordinary controls and
those eventual compensated graphs satisfying all actual geometry,
forward-error and reentry inequalities. No such graph feasibility is
assumed in defining the linear price:
  P_eta^phys(Z)=inf{||u||_Uphys: ||Lu-Z||_X<=eta||Z||_X},
  0<eta<1.
At Z=0 the price is zero. An empty feasible set has infinite price.
The upper-bound witness below is already smooth in every component.

A smaller witness space is V=G direct-sum G_0 with sum norm. Its embedding
into U_phys sends (fhat,rhat) to (f_D,0,rhat), where
f_D(x(w))=fhat(w), zero elsewhere. Denote the restricted response by K_V.
For each fixed ell>=0 there is an explicit finite chart constant C_ell
such that
  ||f_D||_C^ell(Gamma_D)+||r||_C^ell(Gamma_D)
       <=C_ell ||(fhat,rhat)||_V.                         (S2)
P gives the finite derivative/composition formula for C_ell. Thus this
witness controls all fixed ordinary derivative orders for ONE chosen
smooth control, rather than choosing a different Sobolev approximant
at every order. In any fixed analytic reference chart X_ref on the
protected patch, P also constructs a positive radius r_ord and a finite
C_ord, before Z and eta, such that
  |f_D composed X_ref|_(s,r_ord)<=C_ord |fhat|_(s,rho).   (S2a)
The support cutoff, actual q-chart composition and its radius loss are
included. This supplies a priced local ordinary Gevrey input; it does
not assert that this input is small enough for reentry.

## Candidate price theorem

For an outgoing Helmholtz field Z defined throughout {|x|>46/k}, put
E=||Z||_X and M=||Z||_Y+, with M<infinity. Define its actual real flux by
  ell_D(Z)=Im integral_S0
          {Z partial_n bar(U_D)-bar(U_D) partial_n Z} dS. (S3)
Suppose ell_D(Z)=0. This is the actual scalar compatibility, not a
prescribed free-source condition.

There are finite C_*>0 and nu>0, depending only on the fixed current
physical state, k, the complete inverse, protected chart, support,
s,rho and the fixed observer, such that for every such Z and every
0<eta<1, there exist REAL fhat in G and rhat in G_0 with
  ||K_V(fhat,rhat)-Z||_X <= eta E,
  ||(fhat,rhat)||_V <= C_* M^(nu+1) (eta E)^(-nu)          (S4)
when E>0. The zero field uses zero controls. In particular,
  P_eta^phys(Z) <= C_emb,j C_* E (M/E)^(nu+1) eta^(-nu). (S5)
All complete-wall/FF4 measurements occur in this estimate.

The proof gives the following exponent ledger. R18's complete
source-kernel estimates, transported into this actual q chart and
multiplied by the actual area density, supply a positive Gevrey radius
tau and a finite amplitude constant C_G, neither depending on Z or eta.
Fix a nonnegative cutoff chi supported strictly inside K, equal to one
on a smaller nonempty patch, with finite Gevrey norms at rho and tau.
Such cutoffs are constructed in P. Choose R_w so K is strictly inside
(-pi R_w,pi R_w)^2. A Fourier test gives constants a>0,b>0, with
  a=s(2rho/R_w)^(1/s)+1,
  b=(log 2)/2 * (tau/(2sqrt(2)R_w))^(1/s),
  theta=(b/2)/(a+b/2) in (0,1).                         (S6)
Enlarging a or decreasing b is permitted if the concrete chart norm
uses a larger fixed constant. P uses the displayed choices.

If rho<=tau, direct balanced tests give the better choice theta=1/2;
the Fourier alternative is unnecessary in that case. This is an
optional choice of a radius before targeting, not an after-the-fact
width reduction.

Choose the finite material-crossing and exterior chains constructed
in P, and let J>=1 include every harmonic three-ball enlargement.
Then one may take
  beta=theta 2^(-J), nu=1/beta-1.                       (S7)
C_* is obtained by the finite kernel, trace, local coercive solve,
ball-chain and Green-pairing bounds in P. Its ledger retains the
COMPLETE incoming/outgoing physical inverse and the actual unit-plane
field norm. No shell nonresonance or discarded resonant mode occurs.
These constants have no asserted uniform bound as h, finite design,
channels or future physical states vary.

## Apply to the ORIGINAL seed residual, without preparation

Write R=U_B-U_D, e=||R||_X, Sigma=Gamma_B, T=U_D|Sigma,
Q=partial_N U_D|Sigma. Let F_B be the FF4 Dirichlet map of B and put
  gamma=k/(16pi²),
  J_B=(Lambda_B^+-Lambda_B^-)/(2i)=gamma F_B*F_B,
  lambda_D=i(Q-Lambda_B^-T),
  chi_B=i q_B, Z_0=E_B^+chi_B, m_B=||q_B||_L²(Sigma)²,
  C_d=2gamma||F_B chi_B||_L²,
  C_X=2gamma||Z_0||_X/m_B, C_+=2gamma||Z_0||_Y+/m_B.
Set
  e_bar=min(1,m_B/(2C_d),1/(8C_X)).
These are fixed outer-body and observer constants. For 0<e<=e_bar,
define
  d_D=Re integral_Sigma chi_B bar(lambda_D),
  alpha=gamma||F_R||_L²²/d_D,
  Z=-R+alpha Z_0.                                      (S8)
The proof rederives, without using N49 as a predecessor,
  d_D>=m_B/2, ell_D(Z)=0,
  ||Z+R||_X<=C_X e², 7e/8<=E<=9e/8,
  M<=||R||_Y++C_+ e².                                 (S9)
There is no physical O(t) preparation and no inward recovery from X.

Consequently define the actual source ratio
  L_R=(||R||_Y++C_+e²)/e.
For eta=1/8 the theorem supplies a smooth exactly balanced control with
  B:=||(fhat,rhat)||_V
       <= C_* (64/7)^nu e L_R^(nu+1),
  ||R+K_V(fhat,rhat)||_X <= 17e/64.                    (S10)
Every quantity belongs to the SAME current finite positive-scale seed.
L_R is its actual larger-domain ratio, not an assumed favorable bound.
Accepted0344 permits scalar eligibility e<=e_bar after a finite-design
selection and a positive h choice; that does not qualify H.

If e=0, no projection or division by e is made. R and its outgoing
FF4 vanish, the chosen controls are zero, and the linear price is zero.
No zero residual is asserted to occur for the seed family.

## Exact limitation

S10 prices an effective response in a fixed Gevrey profile norm and
provides one smooth ordinary control with all finite derivative costs.
It does not show that B, its phase component B_r, or its ordinary
component are below the same seed's nonlinear/safe-geometry/reentry
thresholds. The complete R18 realization uses epsilon=B_r for a
one-shot response and normalized tolerance of order e/B_r. Its three
errors, frequency, mixed ordinary/phase effects and changed q/area
must all be paid together. A finite price or arbitrarily tiny damping
does not prove a fixed net fraction.

The original H and exact distinct legal CB endpoint remain open.
This candidate narrows the unpaid arrow to comparison of these actual
state constants and target ratio with the same-instance H budget;
it does not replace that comparison by an assumption.
