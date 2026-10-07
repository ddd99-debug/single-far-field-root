# Independent foundation and endpoint audit

Run: `20260917T200130Z_900e98431c6c`

RH_MODE: `AUDIT_RH`.

Visibility: the current user-supplied statement and proof, the required local verification instructions, and no earlier verdict or mathematical history. This audit is confined to main section 2, the carrying foundation F, the carrying endpoint N, and the section 7 representation-sign/normalization check requested by the root verifier. It does not decide the complete proof's verdict. No model-backed helper, external theorem, installation, branch change, or canonical-state change was used by this sub-audit.

## Assumptions and dependency boundary

The wavenumber is fixed real `k>0`; the incident plane has coefficient one. The far-field convention is `s(r omega)=exp(ikr)F(omega)/r+O(r^-2)`, with ordinary area measure on the unit sphere. The physical obstacle boundaries are smooth and their full exteriors are connected. For the endpoint argument, the common outside obstacle has closure disjoint from the larger closed ball. The bounded annulus has Dirichlet boundary conditions on both spheres. The arguments below do not assume an exterior resonance expansion or import a theorem about resonators.

## Main section 2, checked in its displayed order

1. The radial formula satisfies the Helmholtz equation for `a<r<h`; `r phi=N sin(k(r-a))`. It vanishes at `a,h`, and also at `b=a+pi/k`. Its zero extension belongs to `H^1` because its Dirichlet traces vanish.
2. Direct radial integration gives `4pi N^2*(pi/k)=1` and inner-half mass `1/2` for `N=sqrt(k)/(2pi)`.
3. Harmonic projection of a cavity eigenfunction yields the displayed Sturm--Liouville equation for every `l,m`. Multiplication by its conjugate and integration is legitimate on the fixed smooth annulus. The energy inequality rules out every degree with `l(l+1)>k^2h^2`.
4. With `ka<1/20` and `pi<16/5`, `kh<129/20`; hence `(kh)^2<42`. Since `l(l+1)>=42` for `l>=6`, all these infinitely many degrees are ruled out, without a truncation assumption.
5. At `l=0`, the transformed Dirichlet problem has interval length `2pi/k`, with eigenvalues `n^2k^2/4`. Only `n=2` contributes `k^2`, and its radial and spherical degree-zero multiplicities are both one.
6. At each `1<=l<=5`, the determinant condition follows from the two independent radial solutions `j_l(kr),y_l(kr)` and their nonzero Wronskian. Since `y_l(ka)` is nonzero for sufficiently small positive `a`, division by `-y_l(ka)` is allowed. The divided determinant is `j_l(kh)-(j_l(ka)/y_l(ka))*y_l(kh)`, which tends to `j_l(2pi)`.
7. The five displayed evaluations of `j_l(2pi)` agree with the stated recurrence. For `z=2pi`, the interval `36<z^2<1024/25` makes the first two values negative and the next two positive. For `l=5`, the numerator is `-z^4+105z^2-945`; the displayed strict lower bound equals `723299/625>0`.
8. There are only five low-degree determinant conditions, so their nonzero limiting values permit one common sufficiently small positive `a`. Combined with the all-degree energy exclusion and the `l=0` calculation, this proves simplicity in the full Dirichlet eigenspace.
9. The Machin-angle identity can be selected in the first quadrant: the tangent addition formula gives tangent one for `4 atan(1/5)-atan(1/239)`, and this angle lies strictly between zero and `pi/2`. The alternating arctangent bounds yield the stated rational bounds on pi. Direct exact arithmetic confirms the printed fractions: `281476/89625`, `651864872/204778785`, and the four positive gaps `21`, `255`, `723299/625`, `159/400`. These are elementary arithmetic supplements, not a PDE computation.

Finding: no critical error or substantive gap in section 2.

## Carrying foundation F, checked in its displayed order

1. For a fixed smooth exterior truncation, finite boundary charts, flattening/reflection, and a partition of unity provide an `H^1` extension. Fourier truncation on a fixed cube proves `H^1` to `L^2` compactness. The usual chart/Fourier trace argument provides the `H^{1/2}` outer trace. These mechanisms apply to one fixed domain, as required; no uniform moving-boundary regularity is assumed.
2. The reference form controls the full `H^1` norm. In the contradiction argument, compact `L^2` convergence and vanishing gradients give a constant on connected `X`; convergence of the gradients also gives `H^1` convergence to that constant, and trace continuity plus the vanishing weighted outer trace forces the constant to be zero. This contradicts normalization. A connected full exterior has a connected truncation because excursions outside the enclosing sphere can be replaced by paths in its obstacle-free collar.
3. The finite formula for `h_l` has the correct outgoing leading coefficient and solves the radial ODE by coefficient recursion. It agrees with `h_0=-i exp(iz)/z` and `h_1=-exp(iz)(1/z+i/z^2)`. Reversing its coefficients gives precisely the displayed `B_l` polynomial.
4. For its product factor, `2(l-h)/(2l-h)=1-h/(2l-h)` lies in `[0,1]`. The product deficit is at most the sum of the deficits, bounded by `m(m-1)/(2l)` for `m<=l`. The tail coefficients missing when `m>l` obey the weaker but sufficient `m^2/l` bound. Summation against `M^m/m!` proves uniform `B_l=exp(-iz)+O_M(1/l)` on every fixed complex disk.
5. Applying Cauchy estimates on a disk enlarged by one transfers the estimate to every fixed number of derivatives. Since `exp(-iz)` is bounded away from zero on the smaller disk, large-degree `B_l` have no zero there and `B_l'/B_l=-i+O_M(1/l)`.
6. At positive real arguments, `j_l y_l'-j_l' y_l=1/z^2` proves that `h_l=j_l+i y_l` has no zero. The finitely many remaining low denominators can therefore be kept nonzero in a common complex neighborhood of `k`. This and the large-degree estimate establish the full, untruncated DtN family.
7. Logarithmic differentiation gives `T_lambda,l=-(l+1)/R+lambda(i+B_l'/B_l)`. The first term is order `l+1`; the remainder is order `1/l`. With spherical Sobolev weights, the remainder's `H^{1/2}` to `H^{-1/2}` tail norm is order `(l+1)^-2`, so it is compact. Uniform holomorphic estimates on the common neighborhood also give operator-norm analyticity.
8. The volume mass term is compact by the fixed-domain `H^1` to `L^2` compactness. Composing the compact DtN remainder with the bounded trace and its dual preserves compactness. Thus the physical form is a compact perturbation of the coercive reference form on the stated closed space. The supplied compact-operator Fredholm argument, including finite-rank approximation for index zero, applies.
9. At real `k`, direct Wronskian calculation yields `Im T_k,l=1/(k R^2 |h_l(kR)|^2)>0` for every degree, including zero. The imaginary weak energy identity therefore forces every trace coefficient of a homogeneous kernel element to vanish.
10. Its outgoing extension is zero outside the sphere. The variational boundary relation supplies matching weak normal derivatives on the sphere, so the extension solves the same homogeneous Helmholtz equation through that artificial boundary. Unique continuation then makes it zero on the connected physical exterior. The stated harmonic lift is valid: `(Delta_x+partial_t^2)(exp(kt)v)=exp(kt)(Delta_x+k^2)v=0`. Harmonic interior regularity and derivative estimates give the required analyticity. Index zero now gives invertibility.
11. For complex frequency sufficiently near `k`, the local inverse exists and is analytic by the ordinary Neumann series. This is only a local fixed-obstacle claim, consistent with its use.
12. Solving the displayed variational equation for the total field is exactly equivalent to attaching the outgoing continuation of `U-p`: `partial_r U-T_lambda U=partial_r p-T_lambda p`. Thus the interior/exterior pieces join without an artificial sphere source and retain the original incident wave.
13. The local boundary regularity mechanism stated in F is applicable to smooth fixed Dirichlet charts: tangential difference quotients and ellipticity recover second derivatives, and iteration gives higher Sobolev orders. Fixed charts and parameter compactness suffice for the asserted local dependence. This claim does not assert a neck-uniform boundary estimate.
14. The reciprocal Hankel denominator decays factorially in degree at fixed sphere radius, uniformly in the stated frequency neighborhood. Consequently the far-field harmonic coefficients and every fixed number of angular derivatives are absolutely summable for an `H^{1/2}` trace. The far-field expansion, including radial derivatives, can also be obtained from Green representation on a larger smooth sphere, as F expressly allows; this avoids an unjustified exchange of a merely pointwise asymptotic with an infinite series.
15. Zero full far field forces each outgoing harmonic coefficient to vanish, and then connected-domain unique continuation applies. This proves the Rellich implication actually needed by the main proof and N.

Finding: no critical error or substantive gap in F. The chart trace theorem, fixed-domain elliptic estimates, spherical harmonic decomposition, and compact-operator arguments are standard mechanisms correctly specified here; the audit reconstructed their needed transitions rather than treating a prior verdict as evidence.

## Representation signs and normalization in main section 7

For the outgoing homogeneous field outside `S_R`, use `(Delta+k^2)Phi_k=-delta` and Green's second identity in the exterior annulus. The inner normal of that annulus is minus the radial normal. The resulting representation is exactly

`w(x)=integral_(S_R)[w(y) partial_(r_y)Phi_k(x,y)-Phi_k(x,y) partial_r w(y)] dS_y`.

The leading far-field term of `Phi_k` is `exp(ikr)exp(-ik omega dot y)/(4pi r)`. Therefore

`4pi f(omega)=integral_(S_R)[w partial_r p_(-omega)-p_(-omega) partial_r w] dS`.

Substituting `omega=-e` gives the claimed `f_e(w)=4pi f(-e)`. Bilinear symmetry of the full DtN, not a Hermitian symmetry assumption, is exactly what replaces its action on `p_e` by its action on `w` in that load. The field need only be homogeneous outside the sphere; its cavity forcing causes no omitted term in this exterior calculation.

The outgoing convention also gives `Im integral partial_r w conjugate(w)=k integral_(S^2)|f|^2`. The real volume part of the pulled-back form hence gives `Im z=-k||f||^2`, with the stated sign. Ordinary unit-sphere area `4pi` gives `max |f|>=||f||/sqrt(4pi)`, so the factor `2sqrt(pi)/k` in the excitation and far-field lower bound has the correct normalization.

Finding: no sign or normalization error.

## Carrying endpoint N, checked in its displayed order

1. The closure separation puts the entire annulus `a<r<b` in the actual fluid. Smoothness supplies the inner Dirichlet trace and, under the contradiction assumption, the entire outer zero trace. Projection into the complete harmonic basis yields equation (E1).
2. Integration of that radial ODE against its conjugate yields the exact displayed energy identity. The bound `r^2<=b^2` forces every degree with `l(l+1)>k^2 b^2` to vanish. This establishes actual finiteness, rather than an approximation by a finite sum.
3. At each remaining degree, the solutions with zero initial value at `a` form a one-dimensional space by ODE uniqueness. The displayed `phi_l` has derivative `-1/(k a^2)` at `a`, from the Wronskian, and is thus nonzero. The actual shell field equals the finite sum (E2).
4. Each summand is smooth and solves Helmholtz on all `r>0`. Consequently (E2) is a legitimate comparison solution on the whole connected actual exterior of the smaller ball plus common obstacle. The difference from the actual field vanishes in the nonempty fluid annulus. Interior unique continuation identifies them throughout that exterior.
5. The finite-order radial recurrence makes each `j_l(kr),y_l(kr)` of order `1/r` at real infinity. Since only finitely many degrees remain, the continuation is uniformly `O(1/r)`. The physical field instead satisfies `U=p+s` with `|p|=1` and `s=O(1/r)`, which is incompatible with this decay. The coefficient-one assumption is used here.
6. For equality of the two far fields, subtract the fields in the connected exterior of the larger obstacle. The difference is outgoing, has zero full far field, and is therefore zero there. The larger solution has zero trace on `r=b`; the smaller solution is smooth through this sphere, so it would have that forbidden trace as well.
7. Conversely, a zero trace on the larger sphere would make the smaller-obstacle field restricted to the larger exterior its unique Dirichlet scattering solution, giving equal far fields. Thus the equivalence stated in N is justified.
8. This argument permits any smooth common obstacle outside the larger closed ball; no radial symmetry of that obstacle is used. Its conclusion is restricted to the two concentric spherical walls and says nothing about other second nodal surfaces or the original full inverse problem.

Finding: no critical error or substantive gap in N.

## Scoped audit result

Critical errors found in the assigned material: none.

Substantive gaps found in the assigned material: none.

The carrying references to an earlier section 5 or historical text P are not needed premises: F explicitly supplies the Wronskian alternative and the outgoing/unique-continuation foundations, while N supplies its radial argument. Historical candidate-status prose carries no mathematical authority in this audit.

Reproducibility: read the assigned supplied sections in their written order and check the identities above using the displayed radial ODE, recurrence, Green identity, and exact rational arithmetic. No numerical spectral calculation, truncated PDE computation, previous verifier output, or external theorem is needed for this bounded audit. The root verifier must still adjudicate all unassigned parts and write the final verification JSON.
