# Smooth simple critical curve: a second-wall phase obstruction

Status: CANDIDATE, fresh verification pending. Original problem UNRESOLVED.

**General smooth-wall assertion.** Let Sigma be a C∞ one-sided boundary
patch in R³ and let U be a complex C∞ solution of (Delta+k²)U=0 up to its
exterior side, with U=0 on the whole patch. Let q=partial_nu U on Sigma,
where nu points to that side. Suppose C is a smooth curve in Sigma on
which q vanishes, and p belongs to C. Choose a smooth unit tangent vector
tau to Sigma normal to C, and write c=partial_tau q on C. Suppose c(p)!=0.
If

 Im(Delta_Sigma q(p)/c(p)) != 0,

then U has no zeros on the exterior side in a sufficiently small tubular
neighborhood of p, apart from the original wall itself. The expression's
nonvanishing is unchanged by reversing tau. In particular no second
complex zero hypersurface can emerge from this simple critical curve
into that exterior neighborhood. No symmetry or analyticity of Sigma is
assumed in this local assertion.

The following spherical version includes its explicit numerical diagnostic.

Let a>0, k>0 and mu0 in (-1,1). Let a complex axisymmetric C∞ function
U(r,mu), defined for r>=a in a neighborhood of (a,mu0), satisfy

 U_rr+(2/r)U_r+r^(-2)L_mu U+k² U=0,
 L_mu f=(1-mu²)f''-2mu f',
 U(a,mu)=0.

Write q(mu)=U_r(a,mu). Suppose q(mu0)=0 and c=q'(mu0)!=0.
If Im(q''(mu0)/q'(mu0))!=0, there are eps,delta>0 such that

 U(r,mu)!=0 for a<r<a+eps and |mu-mu0|<delta.

Thus a simple critical latitude can coexist with a local absence of any
second complex zero wall in the exterior side. More precisely, a C² real
graph mu(t), mu(0)=mu0, t=r-a>=0, satisfying U(a+t,mu(t))=0 for all small
t>0 would require

 mu'(0)=0,
 mu''(0)/2 = L_mu q(mu0)/(6 a² q'(mu0)).

The right side would have to be real, so the displayed nonzero-imaginary-part
condition rules it out. The stronger no-other-zero conclusion above follows
from the real implicit function theorem, not just from excluding graphs.

The spherical PDE assertion applies to a genuine axisymmetric physical total
field when its stated q values have been established. The general version
above does not require symmetry but retains its specified simple critical
curve hypotheses. Neither version settles the case where the phase ratio
is real or imposes a new restriction on the original uniqueness target.

There is also an exact auxiliary Helmholtz example on a spherical annulus
with k=a=1 whose q(mu)=mu+i mu². It has a whole critical equatorial circle
and satisfies this phase obstruction. This auxiliary field is not claimed
to have coefficient-one plane incidence plus an outgoing scattered part.

The numerical two-ball root and its approximate ratio in OUTPUT.json remain
DIAGNOSTIC_ONLY. Neither its exact existence nor the sign of its exact ratio
is certified by the numerical file. No physical equal-far-field pair is claimed.
