# Original residual projection and fixed-design control price

execution_backend: PHAROS. Worker stage11n, round49.
Status: AUTHOR_UNVERIFIED. One integrated candidate; no fact_submit authorized.
This is an INCOMPLETE H INPUT. It does not establish an affordable half-step,
a first reentry, or a distinct equal-FF4 pair.

## Physical objects and a fixed exterior norm

Fix k>0 and d in S² before geometry, and retain only p(x)=exp(ik d·x),
with coefficient one. A legal CB material is nonempty, bounded and
path connected, with a connected compact embedded one-sided C∞ complete
boundary and connected own exterior. Normals point from material to fluid.
Write U_E=p+s_E, q_E=partial_nu U_E and E_E^+a for the actual total
field, its full conormal, and the complete outgoing Dirichlet solver.
The FF4 convention is w(r theta)=exp(ikr)F_w(theta)/(4pi r)+O(r^-2).

Take B,C and the finite positive-h family D_h of accepted
0344a2af43a272ae and be009316fe50f7a8. In coordinates with e3=d,
B is the solid torus of major radius 32/k and minor radius 8/k;
C has the same major radius and minor radius 8/k-delta, with the
accepted delta>0. Every D_h lies in C, all channels have positive
scale, B\closure(D_h) is connected, and the same six-control seed root
u_h is used. No retuning accompanies the linear responses below.

Before choosing a finite design or its accuracy, fix
A={50/k<|x|<52/k}, A+={46/k<|x|<54/k}, and S_o={|x|=51/k}.
Candidate subsequent physical paths must stay inside {|x|<44/k}.
This is an independently specified containing region, not a proved
successful path. For an outgoing field w put
  Obs(w)=(w|A,F_w),
  ||w||_X²=||w||_H²(A)²+||F_w||_H²(S²)²,
  ||w||_Y+²=||w||_H²(A+)²+||F_w||_H²(S²)².
All Sobolev norms use physical volume/area and include the L² term.
X is the real Hilbert closure, in this product norm, of the observations
of smooth outgoing Helmholtz solutions on {|x|>44/k}. It includes the
actual fields considered here. These norms control complete complex
fields on positive-width annuli and the complete complex-valued FF4
on every real direction by Sobolev embedding. They contain no chosen
angular truncation. No inward or complex continuation is required
by this candidate. No claim is made in the old seed's larger complex
norm from these exterior norms in the reverse direction.

For any current nested legal D inside B, put
Sigma=partial B, Gamma_D=partial D,
R=U_B-U_D, e=||R||_X, T=U_D|Sigma, Q=partial_N U_D|Sigma.
Let F_B a denote the full FF4 of E_B^+a, and let Lambda_B^± be the
complete outgoing/incoming material-normal DtN maps. Put
  gamma=k/(16pi²), J_B=(Lambda_B^+-Lambda_B^-)/(2i),
  lambda_D=i(Q-Lambda_B^-T), ell_D(a)=Re integral_Sigma a bar(lambda_D),
  chi=i q_B, Z_0=E_B^+chi, m_B=||q_B||_L²(Sigma)²,
  C_d=2 gamma ||F_B chi||_L²(S²),
  C_X=2 gamma ||Z_0||_X/m_B,
  C_+=2 gamma ||Z_0||_Y+/m_B.
These constants depend on B, k,d and the already fixed observer only.
They are finite and strictly positive. Set
  e_bar=min(1,m_B/(2 C_d),1/(8 C_X)).
The symbol e_bar is a scalar-projection eligibility threshold only,
not an H qualification threshold.

## The actual augmented real response and its price

Choose a protected exposed q_h annulus from 0344, and a relatively
compact open set P within its interior, with nonempty interior and
fixed positive distance from all mouths and zeros. It can be chosen
independently of small h using the limiting transverse q chart.
Choose a fixed closed support set K_P inside P, containing a nonempty
open set. Mean-zero smooth tests below are supported in K_P; using
its interior gives the same annihilator argument.

Let s>=6 be an integer. 𝒰_h is the real Hilbert direct sum
  H^s(Gamma_Dh;R) + H^s(Sigma;R) + H^s_{K_P,0}(Gamma_Dh;R),
where the third space is the H^s closure of real C∞ functions supported
in K_P with integral r dS=0. The norms are sums of the integrals of
squared covariant derivatives through order s, combined in l².
The admissible smooth subspace 𝒰_h^sm uses C∞ functions in all three
components. Every ordinary part of both complete walls is allowed;
the selected upper-bound certificate happens to use exposed support.
Its existence is not an endpoint claim for stationary housing.

For u=(f_D,f_B,r), define
  L_h u=Obs{E_Dh^+(q_h f_D)-E_B^+(q_B f_B)
                        +(i/4)E_Dh^+(r/bar(q_h))}.                 (S1)
The quotient is extended by zero outside the protected nonzero annulus.
There is no division through any conormal zero. Ordinary controls are
the true physical derivative of R. The phase term has the normalization
of accepted 91c17995419db195: use the minus-sign physical response for
U_D so that its contribution to R is +(i/4)E_D(r/bar q_D).
Its realization is through the single total carrier and complete DtN
compensator of that fact, not through a free complex boundary control.
A linear profile price is not the physical cost of that realization.

For 0<eta<1 and Z in X, set
  P_eta,h(Z)=inf{||u||_𝒰_h: ||L_h u-Z||_X<=eta||Z||_X},
with inf(empty)=infinity. Smooth feasible controls are required when
realizing an actual C∞ shape. Their infimum has the same value for the
nonzero compatible targets below; the proof uses approximation with
strict error slack, not realization of arbitrary nonsmooth minimizers.
At Z=0 this price is zero.

## Candidate proposition

1. For every such current pair with e<=e_bar, define
  d_D=ell_D(chi), Pi_D=gamma||F_R||_L²(S²)²,
  alpha_D=Pi_D/d_D, Z_D=-R+alpha_D Z_0.                            (S2)
Then
  d_D>=m_B/2,
  ell_D(Z_D|Sigma)=0,
  ||Z_D+R||_X<=C_X e²,
  (7/8)e<=||Z_D||_X<=(9/8)e.                                    (S3)
No small physical-wall trace is assumed or inferred from e.
The full radiative factorization proves the denominator estimate.
The functional ell_D has a bounded representation on X by the
incoming adjoint on S_o, and its value is invariant between Sigma and
S_o. In particular the correction is a change of the target used for
linear approximation, not an actual preprocessing change of D or B.
Its entire error alpha_D Z_0 remains in the final residual ledger.

2. For each sufficiently accurate final finite design m of 0344,
freeze all its rows, endpoints, full three-mode matrix, routes,
exposed patch and six-control root family before taking h small.
Its full actual residuals R_h have a limit R_* in Y+, and
  e_*:=||R_*||_X>0.                                              (S4)
After reducing the positive h interval, e_h>=e_*/2,
Z_h=-R_h+alpha_h Z_0 converges in Y+ to a nonzero Z_*, and
  ||Z_h||_Y+ <= L_m e_h,
  L_m=2||R_*||_Y+/e_*+1+C_+ e_bar.                               (S5)
Thus this is a paid relative larger-domain bound on the ORIGINAL
source-derived residual family at a fixed design. It is not a bound
uniform as the design or a subsequent physical state changes.

3. For every fixed m as above, eta in (0,1) and integer s>=6, there is
one smooth real pair (f_m,r_m), supported in K_P and with integral
r_m dS=0, and one finite B_m,eta,s, independent of small positive h,
such that u_m=(f_m,0,r_m) obeys
  ||u_m||_𝒰_h=B_m,eta,s,
  ||L_h u_m-Z_h||_X<=eta||Z_h||_X,
  P_eta,h(Z_h)<=B_m,eta,s.                                      (S6)
P defines B_m by a finite Gram problem using full observation fields,
after rebuilding the complete limiting response and endpoint adjoint.
It provides no favorable bound on B_m as e_* decreases across designs.
The h limit is used only to prove estimates for finite positive h;
no limiting material is declared legal.

4. The exact restricted real adjoint and the Hilbert singular-value
price formula in P§8 use both q_D and q_B and the actual mean-zero
phase class. They give an actual full-operator test for any proposed
budget. They do not supply numerical or asymptotic bounds for the
actual singular coefficients.

## Exact remaining arrow

At eta=1/8 and e_h<=e_bar, an implementation of u_m with total physical
error at most (15/64)e_h would give
  ||R_new||_X<=e_h/2,                                          (S7)
since the two already counted errors sum to at most (17/64)e_h.
No such implementation, geometry budget, or first reentry is proved.

In particular S6 alone cannot choose a prescribed nonzero response
amplitude, pay the R18 frequency/compensator/mixed terms, or compare
B_m with the same design's safe shape and regularity reserves.
The full joint system in RESULT.md has no demonstrated feasible
(m,h_*,controls,frequency) instance. This is the first unpaid H
estimate, not an impossibility theorem. Neither the original H nor
the original exact CB problem is solved.
