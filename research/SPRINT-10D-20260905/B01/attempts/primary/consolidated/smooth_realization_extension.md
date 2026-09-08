# Scope of the smooth realization

This is a new author-derived extension of the full formal C9 argument. It constructs actual smooth-parameter families with errors flat at the seed. It does not remove those errors, assert equality at a nonzero parameter, or reach pure-plane incidence. The C9 prerequisite is included in full when this extension is assembled for verification.

# lemma lem:cutoff-realization-of-entire-jets

## statement

Let E be the real Fréchet space consisting of two real entire angular functions, one complex entire angular function, and two real scalars, as in the formal trace construction. Given any sequence X_n in E, there is a C-infinity curve X(t) in E with Taylor coefficients X_n at t=0. For each nonzero t the construction is a finite sum of the X_n.

## proof

Use increasing seminorms q_m given by suprema on the complex disks |mu|<=m of the entire components, together with the absolute values of the scalar components. These seminorms make E complete: uniform convergence on every compact disk preserves holomorphicity and the real-conjugation identities.

Fix a real smooth cutoff chi supported on [-1,1] and identically one on [-1/2,1/2]. For n>=1 choose positive epsilon_n tending strictly to zero, with epsilon_n<2^(-n), sufficiently small that

sup_t |d_t^j [t^n chi(t/epsilon_n)]| q_m(X_n) <= 2^(-n)

for every pair of integers j,m<=n/2. This is possible because the displayed scalar derivative is bounded by C_(n,j) epsilon_n^(n-j), and n-j>0 in these finitely many requirements. Define

X(t)=X_0+sum_(n>=1) t^n chi(t/epsilon_n) X_n.

For every fixed derivative order j and seminorm m the differentiated series converges uniformly, since all sufficiently large n obey the displayed bound. Completeness and the ordinary integral identity for the derivatives show that X is smooth with termwise derivatives in every seminorm. At zero the cutoff is constant near zero in each term; hence the derivative of order j is exactly j! X_j. For fixed t!=0, only finitely many cutoffs are nonzero. Real scalar cutoffs preserve all reality conditions.

# lemma lem:realized-flat-boundary-traces

## statement

Apply the preceding construction to the formal coefficients X(t) supplied by the all-formal-boundary-orders theorem, retaining the parametrization (39)--(40). There is epsilon>0 such that for |t|<epsilon the graphs

r_a(t,mu)=a+t z_a(t,mu),  r_b(t,mu)=b+t z_b(t,mu)

are strictly nested positive real analytic radial graphs, smoothly dependent on t. The field

U(t)=(1-t) S_(v(t),theta(t))+t p+t E_a f(t)

is an actual Helmholtz solution at all positive radii, with exactly the stated mixed incident part and an actual outgoing remainder. Its two boundary traces e_a(t), e_b(t), pulled back to the unit sphere, are smooth in t with values in C-infinity(S^2), and every derivative at zero vanishes. Consequently, for every m,N>=0,

||e_a(t)||_(C^m)+||e_b(t)||_(C^m) <= C_(m,N) |t|^N

for sufficiently small |t| (the constants may depend on m,N).

## proof

The outgoing extension is a continuous linear map from the entire angular Fréchet space to smooth Helmholtz fields on every compact annulus bounded away from zero. Indeed the Hankel quotient and every fixed radial or angular derivative grow at most exponentially, times a polynomial in degree, whereas the input coefficients are bounded by any prescribed exponentially weighted seminorm. The same estimates justify continuity into the corresponding smooth spaces. At infinity the outgoing estimates already proved in C7 apply. Thus the realized curve defines actual fields, and the formula preserves its exact incident and outgoing decomposition.

On the real sphere, z_a(t), z_b(t) are bounded in every smooth norm on a small closed parameter interval. Positivity and the separation b-a>0 persist on a sufficiently small interval. For each fixed t the angular functions are entire and real on the real line, so the radial graphs are real analytic. The enclosed domains are bounded, have analytic boundary, and have connected exterior.

Composition of these fields with the smooth radial graphs is smooth in the parameter and angular variables. Its Taylor coefficient of any fixed order depends on finitely many coefficient jets and agrees with the formal radial-composition coefficient. Every such coefficient vanishes by the formal theorem. Taylor's integral remainder in each C^m norm gives the stated estimates. The nonzero first graph coefficient from C7 is retained, but neither graph needs to be analytic as a function of t.

# lemma lem:uniform-exterior-boundary-correction-near-sphere

## statement

Let r_0>0 and let Gamma_t be a smooth real family of radial graphs with Gamma_0 equal to the sphere r=r_0, with bounded enclosed domain D_t and connected exterior. Work at wavenumber 1. There are an interval about zero and constants C_m such that the radiating exterior Dirichlet solution w_t with boundary value e_t, pulled back to S^2, satisfies

||w_t^infinity||_(C^m(S^2)) <= C_m ||e_t||_(H^(1/2)(S^2)).

The solution and far-field operators depend smoothly on t. In particular, if e_t is flat at zero with values in H^(1/2), its far field is flat at zero in every C^m norm.

## proof

Choose R>r_0 fixed, with all the inner graphs separated from r=R. On the outer sphere the exact outgoing Dirichlet-to-Neumann operator T_R is diagonal in spherical harmonics, with entries

t_l=h_l'(R)/h_l(R).

The Hankel normalization proved earlier gives t_l=-(l+1)/R+o(1). For completeness, the normalized holomorphic polynomials z_l(s) converge uniformly to 1 on each complex compact set; Cauchy's derivative estimate gives z_l'(R)->0, and logarithmic differentiation gives this formula. Also h_l(R)!=0 and the spherical Bessel Wronskian gives

Im t_l=1/(R^2 |h_l(R)|^2)>0.

It follows that T_R is bounded from H^(1/2) to H^(-1/2), and Re t_l<=0 for all sufficiently large l.

First use the fixed annulus Omega={r_0<r<R}. Let V be the Hilbert space of H^1(Omega) functions with zero inner trace. The outgoing weak form is

B_0(u,v)=integral_Omega (grad u dot grad conjugate(v)-u conjugate(v)) - integral_(r=R) (T_R u) conjugate(v).

The large-degree real part of the last term is nonnegative. The finitely many remaining terms are bounded by a constant times the squared L^2 outer trace. The radial one-dimensional trace inequality bounds that trace by eta ||grad u||_2^2+C_eta ||u||_2^2 for every eta>0. Consequently

Re B_0(u,u)>= (1/2)||grad u||_2^2-C||u||_2^2.

Adding a sufficiently large multiple of the L^2 inner product gives a coercive bounded form and hence an isomorphism V->V*. The embedding H^1(Omega)->L^2(Omega) is compact; the original operator is therefore Fredholm of index zero. These are the usual Hilbert-space form facts: a bounded coercive form induces an isomorphism, and a compact perturbation of an isomorphism is Fredholm of index zero.

Its kernel is zero. If B_0(u,v)=0 for all v, the imaginary part with v=u and the strict positivity of Im t_l show that every outer trace coefficient vanishes. The weak equation imposes the outer normal derivative T_R u=0 as well. Projecting the Helmholtz equation on each harmonic in the spherical annulus gives a radial ordinary differential equation with zero value and derivative at R, hence zero solution. Thus B_0 is an isomorphism with bounded inverse.

Map Omega smoothly onto the perturbed annulus by a radial diffeomorphism Phi_t that equals the identity near the outer sphere and maps the inner sphere onto Gamma_t. One may take Phi_t(r,omega)=(r+eta(r)(r_t(omega)-r_0),omega), with eta=1 at r_0 and eta=0 near R. For small C^1 graph perturbations this is a diffeomorphism. The pulled-back volume coefficients are J_t D Phi_t^(-1) D Phi_t^(-T) and J_t; they approach those of B_0 in L-infinity. Thus the pulled-back form B_t approaches B_0 in operator norm V->V*, smoothly in t. The Neumann series gives a uniformly bounded inverse for small t, with smooth parameter dependence.

An explicit bounded lift L:H^(1/2)(S^2)->H^1(Omega) of the inner trace is obtained by extending a degree-l coefficient as chi_0(r)(r_0/r)^(l+1), where chi_0 equals one near r_0 and zero near R. Integrating its radial and tangential energies shows a bound C(1+l) per squared boundary coefficient. Orthogonality then gives ||L e||_(H^1)<=C||e||_(H^(1/2)). Solve the zero-trace equation

B_t(v,phi)=-B_t(L e,phi),  u=L e+v.

Uniform inversion gives ||u||_(H^1)<=C||e||_(H^(1/2)). The outer trace q is therefore bounded in H^(1/2). Attach the exact outgoing extension E_R q outside R; the weak normal condition matches its derivative. This is the radiating Dirichlet solution, and all operators constructed depend smoothly on t.

Its far-field coefficients, up to the common normalization, are (-i)^(l+1) q_lm/h_l(R). The reciprocal Hankel factors decay faster than every exponential by their double-factorial normalization. Thus this map is bounded from H^(1/2) to every Sobolev space on S^2, and hence to C^m for every m (use H^(m+2)(S^2) embedded continuously in C^m). This proves the estimate and smooth dependence. Repeated parameter differentiation, or Taylor's remainder for the composed smooth operator, preserves flatness.

# proposition prop:full-composition-formal-solvability-is-insufficient

## statement

The auxiliary entire-function equation

\[
 u(t,z-u(t,z))=t e^z,\qquad u(0,z)=0,
\tag{44}
\]

has a unique formal solution with entire angular coefficients and identity linearization at zero. Every coefficient is of exponential type equal to its parameter order. Nevertheless its parameter series diverges at z=0, and for every nonzero fixed t there is no entire function u(z) solving(44). A shrinking-cutoff realization of its formal series has a residual flat at zero but cannot be corrected to any exact entire solution at nonzero t. This example contains the full composition, including all higher Taylor terms.

## proof

Formal recursion is triangular with linear coefficient the identity. Induction gives $u(t,z)=\phi(te^z)$, where $\phi(w)=\sum_{n\geq1}a_n w^n$ and $a_1=1$. Equation(44) becomes

\[
 \phi(w e^{-\phi(w)})=w.
\]

Thus $\psi(w)=w e^{-\phi(w)}$ is the formal compositional inverse of $\phi$. Formal residue substitution gives

\[
 n a_n=\operatorname{Res}_{w=0}\phi'(w)w^{-n}\,dw
       =\operatorname{Res}_{s=0}\psi(s)^{-n}\,ds
       =[s^{n-1}]e^{n\phi(s)}.
\tag{45}
\]

The residue change of variable follows by substituting $w=\psi(s)$ and differentiating $\phi(\psi(s))=s$; a formal series with nonzero linear coefficient preserves residues. This last fact can also be checked on each Laurent monomial: derivatives have zero residue, and $\psi'/\psi$ has residue one.

Formula(45) is a recursion involving only earlier coefficients, all with positive coefficients. Hence all $a_n>0$, $a_2=1$, and the quadratic exponential term gives $a_n\geq n a_{n-2}$ for $n\geq4$. In particular $a_{2m}\geq2^{m-1}m!$. Therefore the series at z=0 has radius zero, although its nth angular coefficient $a_n e^{nz}$ has exponential type exactly n.

For the stronger nonexistence assertion, suppose an entire u solves(44) for a fixed t!=0, and put $F(z)=z-u(z)$. Differentiation gives

\[
 u'(F(z))(1-u'(z))=t e^z.
\]

It follows that $u'$ never takes the value1 and that $H=u'\circ F$ never takes the value0. Therefore the entire function H omits both0 and1. The classical Little Picard theorem says: **every nonconstant function holomorphic on all of $\mathbb C$ has a range omitting at most one complex number.** We use its full one-variable statement as recorded and proved in P. V. Dovbush, *Schottky's theorem in $\mathbb C^n$*, paper_id=`Dovbush_Schottky_Cn`, theorem_id=`Theorem 0.6`, arXiv id=`2212.14579`, https://arxiv.org/abs/2212.14579. Here “entire” means holomorphic on the whole complex plane, exactly as in that theorem, and the two omitted numbers are the distinct constants0 and1. The paper's proof applies normal-family derivative bounds to rescalings of an entire function and lets the scale tend to infinity; it requires no finite-order growth hypothesis. We do not use its separate quantitative tangent bound in Theorem0.4.

Picard makes H constant. F cannot be constant, because then u composed with F would be constant, contrary to(44). The open mapping theorem now shows that u' is constant on an open set, hence everywhere by the identity theorem. Thus u is affine, whose composition with z-u(z) is affine or constant and cannot equal the nonconstant exponential $t e^z$. This is a contradiction.

Finally realize the unique formal coefficients by the cutoff construction in the entire-function Fréchet space. Entire composition is continuous and smooth on such curves: for a fixed compact z-set, the arguments z-u(t,z) stay in another fixed compact set on a small parameter interval, so local uniform holomorphic convergence and Cauchy estimates justify all parameter derivatives. The composition residual consequently has every parameter jet zero. It is nevertheless nonzero for each nonzero t by the proved nonexistence. This refutes automatic correction of a flat residual, including in a full analytic-composition setting with identity formal derivative.

The example is not a Helmholtz scattering construction. In particular, a real analytic obstacle boundary need not remain entire in the angular variable after exact nonlinear correction. It invalidates an abstract bridge, without establishing any physical obstruction.

# theorem thm:smooth-flat-mixed-incidence-far-field-family

## statement

Fix the original k>0 and d in S^2. There are epsilon>0, smooth real parameter functions v(t), theta(t), and two smooth-parameter families of distinct strictly nested admissible real analytic obstacles D_a(t),D_b(t), |t|<epsilon, based at the transverse degree-0/3 seed, with the following property. Under the same exact mixed incidence

I_t(x)=(1-t) exp(i theta(t)) q_(0,v(t))(kx)+t exp(i k x dot d),

their actual physical sound-soft far-field patterns A_a(t),A_b(t) satisfy, for every N,m>=0,

||A_a(t)-A_b(t)||_(C^m(S^2)) <= C_(N,m) |t|^N.

The difference is smooth and all of its parameter derivatives at zero vanish. The two boundary families realize all of the formal jets from the preceding theorem; their first graph coefficients are not both zero. For nonzero t, dividing the fields by t yields the same flat estimate (with different constants) for incidence exp(i k x dot d)+(1-t)exp(i theta(t))q_(0,v(t))(kx)/t.

No equality of far fields at any nonzero t is asserted. The finite auxiliary incident part has not been eliminated. This is neither terminal alternative A nor B.

## proof

At wavenumber 1 use the realized field and graphs from the second lemma. Let e_j be the two traces of that common field. For each obstacle solve the outgoing Dirichlet correction w_j with trace -e_j. Then U+w_j is its exact physical total field for the displayed common incident I_t. Its scattered part is the common outgoing part of U plus w_j. Their far-field difference is therefore w_a^infinity-w_b^infinity. The uniform correction lemma and flatness of both trace errors prove the estimate, smooth dependence and vanishing of every jet. Positivity, strict nesting, boundedness, analyticity of each boundary, connected exteriors and retention of the graph jets were proved above. These are actual families and physical fields, not finite angular truncations.

For nonzero t linearity permits division by t. A function flat to every order remains flat after such division, extended by zero at t=0; apply Taylor's remainder with arbitrarily high order, also after differentiation. The auxiliary term is then generally large near t=0, and this normalization does not produce the target pure plane.

Finally substitute y=kx and divide the radii and their perturbations by k. Helmholtz and radiation transform exactly, while the normalized outgoing far field is multiplied by the common factor 1/k in the usual e^(ikr)/r convention. Any fixed common convention gives a fixed factor, preserving all flat estimates. The coefficient of exp(i k x dot d) is exactly t before division and exactly one after division. No passage to t=1, exact nonlinear boundary matching at t!=0, or terminal uniqueness conclusion occurs.
