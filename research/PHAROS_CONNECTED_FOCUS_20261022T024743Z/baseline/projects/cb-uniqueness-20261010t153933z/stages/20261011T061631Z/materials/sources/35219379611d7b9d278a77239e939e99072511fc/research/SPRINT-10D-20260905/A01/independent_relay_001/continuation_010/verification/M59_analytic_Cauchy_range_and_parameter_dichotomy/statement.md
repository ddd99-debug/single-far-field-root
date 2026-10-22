# Statement: exact Cauchy range and parameter dichotomy for an analytic local annular family

This is a private author candidate, not a fresh-verifier result.
The original fixed coefficient-one-plane problem is unchanged.

Assume the explicit analytic pullback hypotheses in Section 1 of
CAUCHY_RANGE_AND_PARAMETER_DICHOTOMY.md: an actual local Helmholtz family
on real moving annuli, holomorphic pullback data on one complex parameter
disk Delta, a nonsingular analytic radial identification, and a middle
surface staying in a compact nonzero complex radial annulus. Use real
orthonormal spherical harmonics, j_l,y_l,h_l=j_l+i y_l, and E_l=(2l+1)!!.

1. The uniquely determined radial coefficients have exact bilinear
   Cauchy representations

       alpha_lm = B(U,y_lY_lm), beta_lm=-B(U,j_lY_lm),
       d_lm=i B(U,j_lY_lm), z_lm=-i B(U,h_lY_lm)=alpha_lm-d_lm,

   where B(U,phi)=integral(U partial_nu phi-phi partial_nu U) and the
   normal points outward from the region containing the origin. These
   formulas are holomorphic in parameter using the actual pulled
   Cauchy data on the moving surface. No division by an irregular
   Bessel value, no angular-mode truncation, and no unproved complex
   spatial evaluation of the total field is used.

2. On every parameter compact K, |d_lm|<=C_K(1+l)^p M_K^l/E_l. Hence
   the outgoing series sum d_lm h_lY_lm converges with all derivatives
   and holomorphic parameter dependence on all sufficiently exterior
   real compact sets, and has a holomorphic C-infinity far field on
   the same parameter disk. Uniform Sommerfeld radiation is proved.
   Its regular completion sum d_lm j_lY_lm is jointly holomorphic on
   Delta times C3 and is a smooth-density Herglotz field for real
   parameter, with density holomorphic in every C^m norm.

3. For a fixed real parameter, the local field admits a global entire
   incident plus the determined outgoing continuation if and only if
   the vector (alpha_lm/E_l)_m is supergeometrically decreasing in l.
   Equivalently (z_lm/E_l)_m has that property. When the local family
   has both entire zero boundaries and the outgoing region overlaps
   the annulus, this representation glues to actual common exterior
   fields for the two radial obstacles, for this determined incident.
   It does not imply that this incident is the fixed plane.

4. If the supergeometric condition holds for a positive-Lebesgue-measure
   set of real parameters, then it holds uniformly on every compact
   subset of the whole connected complex parameter disk. The regular
   incident then exists jointly holomorphically on Delta times C3.
   Otherwise the good real parameter set has measure zero. This is
   proved even when that positive-measure set has empty interior.
   A single failed complex parameter is consequently sufficient for
   the measure-zero alternative, but none is asserted to be found
   for the particular canonical family.

5. For alpha_lm(t)=sum_n alpha_(n,lm)t^n, put

       C_n(T)=sup_l T^l ||(alpha_(n,lm)/E_l)_m||_2,
       R(T)=1/limsup_n C_n(T)^(1/n).

   Assume additionally C_n(T)<infinity for every n>=0 and every T>0.
   This gate is supplied by the canonical all-entire jets, but need
   not hold for a general analytic local family. With this gate,
   joint global-entire convergence on |t|<r is equivalent to
   R(T)>=r for every T>0. The outgoing coefficients instead already
   have uniform Cauchy bounds of the form
   C_(r') (r')^(-n)(1+l)^p M_(r')^l/E_l for every r'<delta.

6. Conditional on the proposed analytic gauge matching all fixed
   canonical jets AND on every individual jet satisfying the finite
   C_n(T) gate in item5, these are the actual canonical coefficients from
   the exact loads and Cramer formulas written in Section 7. The
   outgoing and far-field series then converge with a common local
   parameter radius. The remaining entire-incidence growth test is
   precisely C_n(T); no conclusion that it passes or fails is made.

   This conditional application does not assert existence of the
   all-jet gauge or import a pending verification as a proved premise.
   Geometric regular coefficients at each fixed order are a sufficient
   explicit input for its individual-jet gate; constants need not be
   uniform in the order.

The hypotheses do not follow from finite-order realizability alone.
The separate countertests illustrate sharpness of the parameter and
growth assumptions, not failure of the specific canonical data.
No original fixed-plane pair, unrestricted uniqueness theorem,
continuation to parameter one, or globally convergent canonical
incident series is claimed without the displayed remaining estimate.
