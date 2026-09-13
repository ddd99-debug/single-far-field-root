# Finite radial-jet collar: further actual geometry test

Author research after req3; NOT included in S3/P3/req3 or any independent verdict. This continues C section4. Its purpose is a same-terminal-width exterior estimate usable by a nonlinear correction, rather than another bounded-shell equation. The actual field and outgoing exterior remain required.

## 1. Exact regular meridian tensor

Write a general axisymmetric collar in physical Euclidean coordinates as
X(s,mu,phi)=(P(s,mu)sqrt(1-mu^2)cos(phi), P(s,mu)sqrt(1-mu^2)sin(phi), Z(s,mu)).
P and Z are analytic functions of mu through both poles. For the conformal collar P=e^s M. Set
A=(1-mu^2)P_mu-mu P,
D=Z_s A-P_s Z_mu(1-mu^2).
Assume P and D are nonzero on the collar under discussion; on the real physical collar choose the orientation consistently. Direct Euclidean dot products give
g_ss=(1-mu^2)P_s^2+Z_s^2,
g_smu=P_s A+Z_s Z_mu,
g_mumu=A^2/(1-mu^2)+Z_mu^2,
g_phiphi=P^2(1-mu^2).
Their meridian determinant is D^2/(1-mu^2), so the volume density in ds dmu dphi is P|D| on the real collar. Choosing one constant orientation replaces |D| by either D or -D in analytic formulas, without affecting the divergence quotient.

The inverse meridian coefficients are
g^ss=[A^2+(1-mu^2)Z_mu^2]/D^2,
g^smu=-(1-mu^2)[P_s A+Z_s Z_mu]/D^2,
g^mumu=(1-mu^2)[(1-mu^2)P_s^2+Z_s^2]/D^2.
At mu=+/-1, D=-mu Z_s P. Thus these expressions are holomorphic at both poles when P,D stay nonzero. No normal derivative of a Helmholtz field was divided out.

For zonal functions the exact Laplacian is
(PD)^(-1) sum_(i,j=s,mu) partial_i(PD g^ij partial_j).
Writing g^mumu=(1-mu^2)c and g^smu=(1-mu^2)d expresses it with the smooth spherical operators Delta_S2 and grad(mu) dot grad_S2, together with s derivatives and scalar analytic coefficients. For example the purely angular term is
c Delta_S2 u +(1-mu^2)[partial_mu c+c partial_mu log(PD)] partial_mu u.
The cross terms have the same regular vector field and smooth scalar coefficients. This explains axis removability for this particular zonal calculation. It is not a license to replace the full physical operator on arbitrary nonzonal loads.

## 2. Taylor order and a nonround exact diagnostic

Replace P,Z in a real exterior collar by their cubic Taylor polynomials in s at s=0. They retain the actual boundary embedding and its first three radial jets. For a fixed analytic physical collar, their differences from P,Z are O(s^4), first radial derivatives differ by O(s^3), and second by O(s^2). Rational inversion with P,D bounded away from zero and conjugation by sqrt(P) therefore retain the conformal scalar principal equation up to an O(s^2) differential remainder of order at most2. This is a local Taylor comparison on the existing collar. A UNIFORM complex family estimate at the retained terminal ellipse does not follow merely from that local statement.

The test geometry is Phi(w)=w+epsilon w^2. Its actual conformal coordinates are
P=e^s+2epsilon e^(2s)mu,
Z=e^s mu+epsilon e^(2s)(2mu^2-1),
e^(2s)J=e^(2s)+4epsilon mu e^(3s)+4epsilon^2 e^(4s).
For sufficiently small real epsilon on a fixed compact annulus, the divided difference 1+epsilon(w1+w2) is nonzero and the real collar is regular. The exact conformal metric has g_smu=0 and D=-e^(2s)J.

jet.py uses only exact standard-library Fraction polynomial arithmetic in s,mu,epsilon. With cubic boundary jets it obtains the following first nonzero differences:
g_ss-e^(2s)J =
 s^3[-1/3-6epsilon mu-(32/3)epsilon^2]+O(s^4);
g_smu = (7/3)epsilon s^3+O(s^4);
(1-mu^2)g_mumu-e^(2s)J =
 s^4[-1/12-(17/6)epsilon mu-(16/3)epsilon^2]+O(s^5);
D+e^(2s)J =
 s^3[1/6+3epsilon mu+(16/3)epsilon^2]+O(s^4).
The full exact coefficient output is jet.json, exit0. This checks the proposed order against an ACTUAL nonround Euclidean map and retains a nonzero mixed metric term. It neither substitutes a spherical operator nor proves a whole zero wall. It is a diagnostic outside the verifier's scope.

## 3. Actual downstream analytic estimate still missing

A cubic collar may be constructed from boundary jets without evaluating Phi beyond the terminal angular ellipse. If its true complex pullback is uniformly elliptic and its outgoing zero-Dirichlet inverse has uniform H2/H3 and parameter bounds, the new O(s^2) terms can be estimated on the Poisson trial. Degreewise, with lambda=l+1/2,
integral_0^infinity s^m e^(-2lambda s) ds=m!/(2lambda)^(m+1).
Thus s^2 partial_s^2 e^(-sA) and the corresponding angular order2 terms are L2-controlled by the boundary L2 norm; differentiating once is controlled by its H1 norm. This is favorable for the same-terminal-width gain described in C.

What is still missing is the uniform ACTUAL complex exterior estimate for this finite-jet extension and its derivatives over an appropriate finite-derivative meridian neighborhood, plus comparison of the complex-rotation identity on the properly rotated zonal subspace. P3's H1 variational norm certificate for a chosen extension is not automatically this H2/H3 certificate for a different extension. Nonvanishing P,D alone is not complex strong ellipticity. The source support, far outgoing condition and both axes must remain in that estimate.

Even a successful terminal estimate would not by itself implement the coupled real-wall correction. In a conformal chart the normal-to-tangent map must be bounded with the required width and derivative bookkeeping. At nonzero residual the tangential term differentiates that ACTUAL residual. Finite polynomial coordinates used to border a Fredholm operator would also produce tangential terms unless their transformation is included. No same-width bound for all those terms has been proved here; ordinary unweighted meridian Hilbert-transform intuition is insufficient at the poles. No nonlinear Lyapunov-Schmidt theorem or new zero selection is claimed.

## 4. Search, proof status and use

SEARCH4 records an actual native theorem query for this finite-jet Poisson estimate. Its returned mixed-boundary Riemann-surface, polyharmonic CGO and conic heat-kernel statements do not have the required three-dimensional outgoing analytic hypotheses; none is imported. Earlier primary DtN and Toeplitz sources remain in LIT with their exact scope.

The tensor identities and exact polynomial diagnostic sharpen the attempted repair; they do not fill the uniform complex estimate or the finite physical reduced relation. This is a researched domain impasse for the current nonlinear application, not actual-source nonmembership, a lower bound on an inverse, or physical nonexistence. Original Goal remains UNRESOLVED.
