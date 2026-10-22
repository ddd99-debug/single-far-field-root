# Exact real-source cost, including the full incident tail

These are physical input tests on the shared affine predictor and its real
corrections. They are not a scattering approximation or a new forward inverse.
The regular templates are the actual C111 templates, with normalized k=1:

    m=-i H0(a)j0(r), h=-i H3(a)j3(r)P3(mu),
    r_j=gamma j_j(r)P_j(mu)/[alpha v(j_j(b)-E_j j_j(a))], j=1,2,
    v=1/10, zeta=u+iv.

H_l=j_l+i y_l and the exact old a,b,alpha,gamma,E_j are as in C111
packet001/STATEMENT. Their denominators are the same nonzero old denominators.
The physical incident is (1-t)exp(i chi)(m+zeta h)+t p plus the two actual
exp(i chi)zeta c_j r_j terms, with c_j REAL. The scattered fields are never
replaced by these source modes; each remains its complete actual response.

## Finite phase/u correction at fixed t

Choose a sphere of radius R>0 inside the fixed ENTIRE-INPUT compact, with R<pi.
This tests the known entire incident, not an exterior field inside a material.
Use the exact angular L2 norm with dOmega at r=R. Put

    M_R^2=4pi |H0(a)j0(R)|^2 >0,
    H_R^2=(4pi/7)|H3(a)j3(R)|^2,
    T_j,R=||r_j(R,.)||_L2.

Take any predictor value u,chi and a real correction (du,theta). The input
difference from c=0 at that same t has EXACT squared norm

 ||Delta I||_R^2=(1-t)^2[
      4 sin^2(theta/2) M_R^2
      +|exp(i theta)(zeta+du)-zeta|^2 H_R^2]
        +|zeta+du|^2 sum_(j=1,2)c_j^2 T_j,R^2.       (S1)

Proof: subtract the two whole incident formulas. The coefficient-one plane
cancels exactly because t is held fixed. The remaining angular degrees are
0,3,1,2, which are orthogonal on this SOURCE test sphere. Squaring their norms
gives S1. This is an exact fact about the prescribed incident templates, not
a finite-mode assertion about either wall, field, residual or correction.

Because du is real,

 |exp(i theta)(zeta+du)-zeta|^2
   =[du+u(1-cos theta)-v sin theta]^2
        +[u sin theta+v(1-cos theta)]^2.             (S2)

The minimum over unrestricted real du occurs at du=u(cos theta-1)+v sin theta.
If the actual parameter clearance excludes that value, the cost only rises.
The controls cannot cancel the monopole or degree3 component. Consequently

 ||Delta I||_R >= (1-t){4sin^2(theta/2)M_R^2
              +[u sin theta+v(1-cos theta)]^2 H_R^2}^{1/2}
             >=2(1-t)|sin(theta/2)|M_R.              (S3)

No numerical optimization or radial sample was run. This is completing a real
square in the exact physical source. In particular a t factor in the diagnostic
phase residual R_chi=-it f does not give that factor in the entire input cost.
For an input norm X_L with ||J||_R<=C_R||J||_X_L, a necessary correction budget is

    2(1-t)|sin(Delta chi/2)|M_R <= C_R m_input.       (S4)

The sharper S3 and the actual du must be used if they strengthen this test.
The same uncentered source formula holds while both walls are corrected. A
common final translation by their actual recovered inner barycenter is applied
once. For the phase tube of file002 the walls and center are identical on both
sides, so S1-S4 are also physical centered-frame tests on the same translated
source sphere, with no independent center choice or double payment.

## The entire high-degree plane tail survives finite t motion

Compare any current uncentered input at t with the anchor input at t0, allowing
arbitrary real u,chi and the two true controls. Projection of their difference
onto ALL degrees l>=4 is exactly (t-t0) times that projection of p. Therefore

    ||I-I_star||_R >= |t-t0| P_tail(R),
    P_tail(R)^2=4pi sum_(l>=4)(2l+1)|j_l(R)|^2.      (S5)

Every degree in this convergent entire-wave expansion remains. P_tail(R)>0:
if all degrees >=4 vanished, exp(iR mu) would be a polynomial of degree<=3 on
[-1,1], contradicting its nonzero fourth derivative for R>0. This argument
requires no finite tail sample and no numerical positivity anchor.

Similarly the deviation of I from its CURRENT auxiliary q0(u,chi) obeys
||I-q0(u,chi)||_R>=t P_tail(R). Thus using the old seed-perturbation inverse
requires an actual source-smallness comparison as well as geometry-smallness.
This lower bound alone does not show that the old threshold fails at any new t:
the threshold and old sufficient tau were not evaluated numerically.

## Scope and nearest-prior delta

C111 already distinguishes residual O(t) from source O(1) parameter derivatives;
C114 C006 already retains the source exponential and mixed terms. S1-S4 add an
exact finite, optimized-over-real-u SOURCE lower bound for the current phase
stress, immune to both temporary real controls. S5 is an exact all-tail source
budget, not a new state. These are mechanism tests; no full residual lower
bound, whole inverse obstruction, source incompatibility or CB/SC conclusion
is inferred. Public/corpus firstness is UNKNOWN.
