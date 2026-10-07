# Whole-data real dual at the finite-wavelength crossing base
AUTHOR_RESEARCH pending certificate/review. Normalize k=1,d=e3; a=6,c=2. On unit angular variable mu let P_n be Legendre polynomials.
f(mu)=i sum_(n>=0)(2n+1) j_n(a)/h_n^(1)(a) P_n(mu).
g(mu)=sum_(n>=0)i^(n-1)(2n+1)/(a² h_n^(1)(a)) P_n(mu).
The second is the actual total normal derivative on the radius-a sphere for the unit plane; no total field is called outgoing. Physical translated responses are exp(±ic(1-mu))f, so Delta=(E-E^-1)f. This formula covers the complete physical data and proves Delta not identically zero because f not identically zero and E-E^-1 has no open zero set. Nonzero f follows from exterior uniqueness/Rellich: a vanishing scattered field would require a nonzero plane to vanish on the whole sphere.

For a real zonal normal speed h, the local outgoing far field is K(-hg), where K diagonal multiplier m_n=(-i)^(n+1)/h_n(a). Thus A(h+,h-)=E K(-h+g)-E^-1 K(-h-g). For D+=E^-1 Delta and D-=E Delta with Legendre coefficients D_j,n, set
q+=Re[-g sum m_n conjugate(D+,n)P_n], q-=Re[g sum m_n conjugate(D-,n)P_n].
Then Re<Delta,A h>_(L2S2)=2pi integral_-1^1(h+ q+ +h- q-)dmu. The factor2pi is angular measure; h is physical normal length in normalized coordinates. For arbitrary real nonzonal h, average about e3: current spheres, actual plane, Delta and each response operator commute with these rotations. Averaging preserves pointwise amplitude bounds and cannot increase L2 residual. Hence this identity supplies a full-control bound, not a zonal-only exclusion.

If B=2pi integral(|q+|+|q-|) and I=2pi integral(q++q-), then all ||h_j||infinity<=H satisfy
||Delta+A h||/||Delta|| >=1-H B/||Delta||².
For a finite one-sided box -l<=h_j<=u (real), the lower bound is
1-[(u+l)B-(u-l)I]/(2||Delta||²).
This is an actual residual-direction estimate. It says nothing alone about full nonlinear endpoints at finite deformation.

At amplitude box[-1/4,2], the sphere-centered radial graphs r=6+h preserve each own exclusive B1/4(±7.5e3) and exclude the other, stay insideB10, containB_(15/4)(0), and remain connected-exterior radial bodies about their centers. Additional star-about0 requires a normal-gradient condition; it is not automatic from amplitudes. The tested family retains that condition when used. Exact containment permits equality boundary margins only with strict inequalities chosen at endpoints.

All-mode tail plan: |1/h_n(a)|<=min(a,a^(n+1)/(2n-1)!!); |j_n(a)|<=[a^n/(2n+1)!!]exp[a²/(2(2n+3))]. The first follows from the positive finite polynomial for |h_n|². Therefore full f and g tails and dual multiplier tails are bounded by explicit geometric majorants afterN=32. Finite retained coefficients/projections and real dual norms will be bounded by outward integer arithmetic, not by diagnostic quadrature agreement.
