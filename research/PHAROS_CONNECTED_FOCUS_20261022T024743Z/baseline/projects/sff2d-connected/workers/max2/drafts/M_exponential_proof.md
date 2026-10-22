All deductions below are from the hypotheses in the statement. The construction of the selected source interface is not invoked as an unstated theorem. The inherited source estimates needed for the new harmonic majorant are proved here from the displayed complete source kernels.

1. Global source logarithms and uniform estimates at the source face.

Every closed curve in G has the same winding number about a and a0: its winding number is locally constant on its complement, and the connected set closure(D), containing a and a0, is disjoint from the curve. Thus the logarithmic derivative of (z-a)/(z-a0) has zero integral over every closed curve in G. The logarithm normalized to zero at infinity exists and is unique. At a common large exterior point it depends continuously on a; continuation in z with zero periods shows joint continuity in (a,z). Taking a once around Gamma causes no additive period, since an exterior point has winding number zero with respect to Gamma. Complex conjugation gives the asserted reflected logarithms.

We need the bound
 sup_(z in G) int_Gamma |l_a(z)| |q(a)| ds < infinity.              (10)
For large |z| the normalized logarithm is O(1/|z|), uniformly in a. On a bounded part of G, its real part is log|z-a|-log|z-a0|. The second term is uniformly bounded because a0 has positive distance from G. Compactness and smooth embeddedness of Gamma give a finite graph cover and a constant C with length(Gamma intersect B(z,t))<=Ct for every z and all sufficiently small t>0. Consequently
 int_Gamma log^-(|z-a|) ds
 =int_0^infinity length(Gamma intersect B(z,exp(-s))) ds
is uniformly bounded; the initial finite s interval is bounded by the total length and the remaining integral by a constant times int exp(-s)ds. The positive part of log|z-a| is bounded on the compact region.

For completeness the normalized imaginary parts are bounded as well. In a sufficiently small boundary chart rotate coordinates so that Gamma is y=phi(x), |phi'|<=1/10, and the exterior is y>phi(x). If a=(u,phi(u)) and z=(x,y) are in this chart with z exterior, then
 y-phi(u)>phi(x)-phi(u)>=-|x-u|/10.
Thus z-a stays in a fixed sector of aperture less than 2pi, excluding a downward cone, and admits a local logarithm with bounded argument. The nonvanishing z-a0 admits a bounded local logarithm on the same chart. Take a connected product of a source interval and an exterior graph strip. On it the difference between these local logarithms and the normalized l_a(z) is a continuous integer multiple of 2pi i, hence is constant. A finite collection of these charts covers the compact boundary diagonal. Away from that diagonal on a bounded closed region the normalized logarithms extend continuously, since their arguments have no zero or pole there. This bounds their imaginary parts. Multiplication by the finite norm ||q||_infinity proves (10). The proof with |conjugate(q)| is identical because that norm and modulus equal those of q. Under a->conjugate(a), z->w, the same graph and length argument proves the two versions involving l_a^*(w). These bounds hold as interior points approach the complete wall; they impose no bound on Im R.

Choose A0>=1 larger than |a0| and sup_(a in Gamma)|a|, and put
 T0=(|z|+A0)(|w|+A0).
Then |t_a|<=T0. If x=k sqrt(|t|), the positive series sum_(j>=0)(x/2)^(2j)/(j!)^2 is at most exp(x): its jth coefficient is at most x^(2j)/(2j)! by the bound (2j)!/(j!)^2<=4^j. Also
 sum_(j>=1)j(x/2)^(2j)/(j!)^2
 <=(x^2/4)sum_(j>=0)(x/2)^(2j)/(j!)^2.
Use h_j<=j+1 in the series defining E. It follows directly that
 |J(t_a)|<=exp(k sqrt(T0)),
 |E(t_a)|+|E^c(t_a)|<=C(1+T0)exp(k sqrt(T0)),                     (11)
where C depends on k only. Combining (10)-(11) with both complete identities (S) yields
 |p|+|p|^(-1)<=C(1+T0)(1+|R|)exp(k sqrt(T0)).                    (12)
Here and below constants C in source estimates can be enlarged and depend only on the fixed source data. In particular
 |Re(lambda z+eta w)|
 <=k sqrt(T0)+C+log(1+T0)+log(1+|R|).                            (13)
Both phases are essential to this absolute-value estimate.

The identity exp R=(z-a0)(w-conjugate(a0)) gives
 Re Q=1+log(|z-a0||w-conjugate(a0)|/rho^2)>1.
Hence 1+|R|<=C_rho |Q|. On |z|<=B,
 T0<=C(1+B)(1+|eta w|).
Since log(1+T0)<=C sqrt(T0) and |Re(lambda z)|<=|lambda|B, one source-dependent A>=1 gives
 |Re F|<=a_B sqrt(1+|F|)+b_B+log|Q|, F=eta w,                    (14)
with exactly a_B,b_B in the statement, for every B>=1. Interchanging z,w and lambda,eta in (13), and using the reflected versions of (10), proves (14) for F=lambda z on |w|<=B. Enlarge A once to cover the two bounds.

2. The entire harmonic majorant.

Here is a pointwise calculation usable on any Riemann surface. Suppose F,Q are holomorphic, Re Q>1, and at the points under consideration
 |Re F|<=a sqrt(1+|F|)+b+ell, ell=log|Q|>=0,
where a,b>=0. Put tau=1/[16(a+1)], epsilon=8tau^2, c=tau/sqrt(2), and H=Re C_tau(F). We claim
 exp(c sqrt(|F|))<=4H+18 exp(1+epsilon b)Re Q^epsilon.              (15)
Write r=|F|, x=Re F, y=Im F. First consider
 r>=tau^(-2), sqrt(r)>=8tau(b+ell).                              (16)
The premise implies
 |x|/r<=sqrt(2)a tau+1/8<1/4,
because a tau<1/16. Choose the sign of iF whose real part is |y| and choose, for this pointwise computation only, its square root u+iv with u>=0. The square-root identities give
 u=sqrt((r+|y|)/2)>=sqrt(r/2),
 |v|=|x|/(2u)<=|x|/sqrt(2r),
 tau|v|<=tau a+1/(8sqrt(2))<1/4.
The last bound uses r>=1 in the a term and the second inequality of (16) in the b+ell term. The other even-series summand is cos(tau(u+iv)), so
 H=cosh(tau u)cos(tau v)+cos(tau u)cosh(tau v)
   >=(1/2)cosh(tau u)-2
   >=(1/4)exp(c sqrt(r))-2.
Thus exp(c sqrt(r))<=4H+8 in this case.

If (16) fails, sqrt(r)<=tau^(-1)+8tau(b+ell). With C_b=exp(1+epsilon b) we obtain
 exp(c sqrt(r))<=C_b exp(epsilon ell),
 |H|<=2exp(tau sqrt(r))<=2C_b exp(epsilon ell).
It follows that exp(c sqrt(r))<=4H+9C_b exp(epsilon ell). That last inequality also holds in the first case, since 9C_b exp(epsilon ell)>=9e>8. Finally epsilon<=1/32, |arg Q|<pi/2, and
 |Q|^epsilon<=sec(pi epsilon/2)Re Q^epsilon<=2Re Q^epsilon.
This proves (15).

The function C_tau is entire by the two series in the statement. The holomorphic function Q^epsilon is globally defined by the right half-plane logarithm. Consequently the right side of (15) is a globally defined real harmonic function, even though its positivity has only been proved where the parabolic premise holds. There is no globally chosen square root of F in this construction. Multiplying (15) by exp(c) and using sqrt(1+r)<=1+sqrt(r) gives a majorant of exp(c sqrt(1+|F|)).

Apply this with (14). The inequality
 sqrt(1+|w|)<=c_eta sqrt(1+|eta w|)
proves the asserted domination by H_B on |z|<=B. The growth bound |C_tau(F)|<=2exp(tau sqrt(|F|)) gives H_B(s)<=M_B(s). If the WHOLE image of j has |z|<=B, H_B composed with j is positive harmonic on Delta, and its circular mean at every radius is H_B(j(0)). Integration of the pointwise domination proves (L). At finite angular endpoints, Fatou's lemma proves the same estimate for nu_j. No assertion about a conditioned restriction of mu enters this argument.

3. The original-disk comparison, including the radius limit.

Suppose first that Z is nonconstant. Its critical points are isolated and countable, hence the exceptional moduli excluded in the statement form a countable set. At any permissible B the set |Z|=B is a smooth real-analytic one-dimensional submanifold of Delta. For almost every radius the circle |zeta|=r is transverse to this set; this follows by applying the one-dimensional regular-value theorem to the radius function in a countable cover of its smooth arcs. Constant-radius components contribute only countably many exceptional radii. Thus the required sequence r_n exists. On a compact disk of such a radius, the relevant level has a finite smooth-arc cover, and the component Omega_(B,r) has piecewise smooth boundary with finitely many transverse corner points. Harmonic measure and the Dirichlet representation apply on this bounded domain. Corner points have harmonic measure zero, for example by a logarithmic barrier at each individual point.

Fix one of these radii r and T>=0. To handle the discontinuous circle indicator explicitly, take
 f_N(xi)=min(1,N max(0,|W(r xi)|-T)), xi in S^1.
These are continuous, increase to 1_{|W(r xi)|>T}, and lie between zero and one. Let u_N be their Poisson extensions to r Delta. On the portion of boundary(Omega_(B,r)) lying on |zeta|=r, u_N=f_N and
 f_N<=exp(-gamma_B sqrt(1+T))H_B composed with pi.
Indeed f_N vanishes unless |W|>T, where the majorant is at least exp(gamma_B sqrt(1+|W|)). On the artificial boundary A_(B,r), retain u_N itself. The harmonic representation and nonnegativity of H_B on the whole closure of Omega_(B,r) give
 u_N(0)
 <=exp(-gamma_B sqrt(1+T))
       int_(boundary(Omega)\A_(B,r)) H_B composed with pi d omega_(B,r)
     +int_(A_(B,r))u_N d omega_(B,r)
 <=exp(-gamma_B sqrt(1+T))H_B(s0)
     +int_(A_(B,r))u_N d omega_(B,r).
Monotone convergence, first in the Poisson extensions at each interior point of the artificial boundary and then in harmonic measure, proves
 int_(S^1)1_{|W(r xi)|>T}dm
 <=H_B(s0)exp(-gamma_B sqrt(1+T))+E_(B,r)(T).                     (17)
The finitely many corner points contribute no mass.

The function v(zeta)=log(|Z(zeta)-a0|/rho) is positive harmonic on Delta: Z-a0 is holomorphic, never vanishes, and has modulus greater than rho. On A_(B,r) it is at least m_B=log((B-|a0|)/rho)>0. Its harmonic representation therefore gives
 omega_(B,r)(A_(B,r))<=v0/m_B,
 0<=E_(B,r)(T)<=omega_(B,r)(A_(B,r))<=v0/m_B.                     (18)
All means on the left of (17) concern the entire ORIGINAL radius-r circle.

Let r=r_n tend to one. Outside the single null set in the endpoint hypothesis W(r_n xi) converges to W_b(xi). For every T>=0,
 1_{|W_b|>T}<=liminf_(n->infinity)1_{|W(r_n xi)|>T}.
Fatou's lemma and (17) give (J), with the precise liminf remainder stated there. No exclusion of atoms of the distribution of |W_b| is needed, because the event is the strict inequality |W_b|>T. The same endpoint map retains Z_b and R_b, so the resulting probability is exactly mu. We do not reselect the sheet by evaluating a principal logarithm at the endpoint.

For the constants in (O), direct substitution gives
 gamma_B>=c_*/sqrt(1+B),
 epsilon_B b_B<=1/(32A)<=1/32,
 tau_B<=1/16, epsilon_B<=1/32, c_B<=1/(16sqrt(2)).
Since |Q0|>1, M_B(s0)<=K_*. Equations (17)-(18) and the endpoint limit prove (O) at permissible B. For any remaining B>max(1,|z0|,|a0|+rho), choose permissible B_l decreasing to B. Apply the already proved (O) at each B_l and let l tend to infinity in its numerical right side, which is continuous at B. This proves (O) for all stated B. It does not assign an unproved limiting artificial measure at an exceptional B.

If Z is constant, |Z|=|z0|<B throughout Delta; the whole disk satisfies the majorant, and the harmonic mean gives (17) with no artificial boundary and zero remainder. The same Fatou argument proves (J) and (O). Finally the layer-cake identity
 int sqrt(1+|c|)dmu
 =1+(1/2)int_0^infinity mu{|c|>T}(1+T)^(-1/2)dT
follows by integrating sqrt(1+t)=1+(1/2)int_0^t(1+T)^(-1/2)dT and applying Tonelli. At fixed B the exponential term in (J) is integrable with this weight. An additional E_B(T)=O(T^(-beta)), beta>1/2, makes the remaining integral finite.

For the reflected comparison use the parabolic inequality for F=lambda z on |w|<=B proved after (14). The entire-series calculation is unchanged with that F. On the original cover take components of {|zeta|<r,|W|<B} and the positive harmonic function log(|W-conjugate(a0)|/rho). Its lower bound on |W|=B is log((B-|a0|)/rho). Repeating the displayed harmonic representation with the full original circle indicator 1_{|Z(r xi)|>T} proves the stated reflected (O)-(J), with base values exchanged. This specifies every change of measure, function and constant involved.

4. Entropy transfer on actual triples.

The external reference for the elementary entropy mechanism is Marc Arnaudon, Anton Thalmaier, Feng-Yu Wang, Gradient Estimate and Harnack Inequality on Non-Compact Riemannian Manifolds, arXiv:0801.4708v1 (2008), Lemma 2.4, equation (2.7); paper_id=0801.4708, theorem_id=Lemma 2.4. Its full statement is: on a finite measure space (E,F,mu_tilde), if f>=0 belongs to L^1, mu_tilde(f)>0, and psi f belongs to L^1, then
 int psi f dmu_tilde
 <=int f log(f/mu_tilde(f))dmu_tilde
       +mu_tilde(f)log int exp(psi)dmu_tilde.
These are measurable-space hypotheses; no manifold or diffusion hypothesis is attached to that lemma. To remove its target-integrability premise in our application, the required normalized version is proved next.

Let nu be a probability measure, f>=0 with int f dnu=1, and X>=0 measurable. Suppose gamma>0 and int exp(gamma X)dnu<=M<infinity. The negative part of f log f has integral at most 1/e. If D=int f log f dnu is infinite, the desired extended inequality is automatic. For finite D, put X_N=min(X,N) and M_N=int exp(gamma X_N)dnu. Define the probability beta_N by d beta_N=exp(gamma X_N)dnu/M_N. The density of f dnu relative to beta_N is t_N=f M_N exp(-gamma X_N). Since t log t>=t-1, its relative entropy is nonnegative. Expansion, justified by boundedness of X_N and integrability of f log f, yields
 0<=int t_N log t_N d beta_N
   =D+log M_N-gamma int X_N f dnu.
Since M_N<=M, monotone convergence gives
 gamma int X f dnu<=D+log M.                                    (19)
This proves the needed version without assuming the conclusion finite.

On the common endpoint triple space C^3, apply (19) to nu_j, f_j, X(b,c,r)=sqrt(1+|c|), gamma=gamma_(B_j), and M=M_(B_j)(j_j(0)). Its exponential premise follows from (L) and Fatou for the full auxiliary endpoint map. Multiplication by m_j and summation over the disjoint original-measure sets E_j gives (E) by countable additivity for nonnegative functions. The probability density is mu|_(E_j)/m_j, not an unnormalized density. The R-coordinate is part of both measures in the Radon--Nikodym premise. The reflected local bound, with X(b,c,r)=sqrt(1+|b|), proves the stated Mixed_w assertion by the same inequality (19).

5. The extra interior joint-growth condition.

Assume (G). On S put F=lambda z+eta w,
 M=max(1+|z|,1+|w|), m0=min(1+|z|,1+|w|).
Since |lambda|=|eta|=k/2, the reverse triangle inequality gives
 |F|>=(k/2)(M-m0), M<=2|F|/k+B0.
Furthermore T0<=A0^2 M m0<=A0^2 B0(2|F|/k+B0). Insert this into (13), and use 1+|R|<=C_rho|Q|, to obtain finite a,b>=0, depending only on the source data and B0, such that
 |Re F|<=a sqrt(1+|F|)+b+log|Q|
on ALL of S. Apply (15), multiplied by exp(c), to these F,Q and these a,b. The resulting globally harmonic function majorizes exp(c sqrt(1+|F|)) positively everywhere, so its pullback under the original pi has finite circular means equal to its value at s0.

For D0=max(2/k,2B0)>0,
 1+|z|+|w|=M+m0-1<=2|F|/k+2B0-1<=D0(1+|F|).
Decreasing the exponent to c/sqrt(D0) proves (I) with C equal to the finite majorant value at s0. Fatou along the original finite endpoint map gives its mu version. Since an exponential of a positive multiple of sqrt(1+|b|+|c|) dominates each individual square root up to a finite numerical constant, the two half-moments are finite. The argument has used the interior bound at every point of S; no endpoint location assertion has been substituted for it.

This completes all conclusions. The estimates retain the entire source, both phases, the fixed normalization and the canonical logarithm. The only globalization steps giving moment finiteness require precisely the additional remainder decay, weighted entropy sum, or interior growth condition stated in the theorem.
