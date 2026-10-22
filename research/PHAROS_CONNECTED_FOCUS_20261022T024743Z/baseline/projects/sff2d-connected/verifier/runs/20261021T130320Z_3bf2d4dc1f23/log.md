started_at_utc: 2026-10-21T13:03:20.444707+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a15e8f-23d6-7ac2-ba2b-e64663ec888d
--------
user
Run_id: 20261021T130320Z_3bf2d4dc1f23. Statement: Fix k>0 and alpha in R, and write d=(cos alpha,sin alpha), lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha). An admissible planar obstacle is a nonempty bounded connected open set with a connected complete C-infinity embedded one-sided boundary and connected complete exterior. Let D,D_+ be a hypothetical admissible pair with closure(D) contained in D_+ and identical complete complex far fields for the same coefficient-one incident wave exp(ik d.x). For j=D,D_+, its actual total field U_j=exp(ik d.x)+s_j solves (Delta_x+k^2)U_j=0 in its exterior, vanishes on its complete boundary, and s_j satisfies the outgoing two-dimensional Sommerfeld condition; the far field means lim_(r->infinity) sqrt(r)exp(-ikr)s_j(r theta), theta in S^1. Identify R^2 with C, put Gamma=boundary(D), G=C\closure(D), G^*={conjugate(z):z in G}, and let q=partial_(nu_D)U_D on Gamma, where nu_D points from D into G. In particular q is the fixed actual smooth density, not a freely chosen density. All source integrals below are over the COMPLETE Gamma with arclength ds.

Choose a0 in D and 0<rho<dist(a0,Gamma). For a in Gamma and independent variables (z,w) in G times G^*, set
 t_a=(z-a)(w-conjugate(a)),
 p(z,w)=exp(lambda z+eta w),
 J(t)=sum_(j>=0)(-k^2 t/4)^j/(j!)^2,
 h_j=sum_(l=1)^j 1/l,
 E(t)=[i/4-(log(k/2)+gamma_E)/(2pi)]J(t)
      -(1/(2pi))sum_(j>=1)(-1)^(j+1)h_j(k^2t/4)^j/(j!)^2,
 E^c(t)=E(t)-iJ(t)/2,
where gamma_E is Euler's constant. Let l_a(z) be the single-valued holomorphic logarithm of (z-a)/(z-a0) on G normalized to zero at infinity, and let l_a^*(w)=conjugate(l_a(conjugate(w))). These logarithms exist for the exterior of the Jordan curve Gamma.

Define on G times G^*
 H=-int_Gamma J(t_a)q(a) ds,
 H^c=-int_Gamma J(t_a)conjugate(q(a)) ds,
 V=p-int_Gamma E(t_a)q(a) ds
       +(1/(4pi))int_Gamma J(t_a)[l_a(z)+l_a^*(w)]q(a) ds,
 V^c=p^(-1)-int_Gamma E^c(t_a)conjugate(q(a)) ds
       +(1/(4pi))int_Gamma J(t_a)[l_a(z)+l_a^*(w)]conjugate(q(a)) ds.

Assume the following analytic source interface is supplied. C is the reduced irreducible curve component of VH^c-V^cH=0 selected by a physical outer-wall germ on which H is nonzero, and n:S->C is its connected normalization. Write z,w also for the coordinate functions on S. The quotient R=4pi(V composed with n)/(H composed with n) extends holomorphically to S, equals log|z-a0|^2 on the selected physical germ, and satisfies
 exp R=(z-a0)(w-conjugate(a0)),
 p=int_Gamma [E(t_a)-J(t_a)(R+l_a(z)+l_a^*(w))/(4pi)]q(a) ds,
 p^(-1)=int_Gamma [E^c(t_a)-J(t_a)(R+l_a(z)+l_a^*(w))/(4pi)]
                       conjugate(q(a)) ds.                         (S)
Thus every logarithm R used below is this canonical logarithm on this same S. In particular Q=1+R-2log rho has Re Q>1. Powers Q^epsilon use the principal logarithm on the right half-plane, without replacing R by a principal logarithm of the coordinate product.

Let Delta={zeta in C:|zeta|<1}, fix a physical basepoint s0 in S, and let pi:Delta->S be the original universal cover with pi(0)=s0. Set Z=z composed with pi, W=w composed with pi, and Rcal=R composed with pi. Assume that the finite angular limits of (Z,W,Rcal) exist outside one set of normalized angular measure zero in S^1. Write m=dtheta/(2pi), define the endpoint map beta_0(xi)=(Z_b(xi),W_b(xi),R_b(xi)) there, and define its probability measure mu=(beta_0)_*m on C^3 (arbitrary definitions on the null set have no effect). Let
 Mixed_z={ (b,c,r) in C^3:b in Gamma,c in G^* },
 Mixed_w={ (b,c,r) in C^3:b in G,c in conjugate(Gamma) },
each restricted to the actual arriving triples.

Then there exists A>=1, depending only on k,alpha,Gamma,q,a0,rho, with the following conclusions. For B>=1 define
 a_B=A sqrt(1+B), b_B=A(1+B),
 tau_B=1/[16(a_B+1)], epsilon_B=8 tau_B^2,
 c_B=tau_B/sqrt(2), c_eta=max(1,|eta|^(-1/2)), gamma_B=c_B/c_eta,
 C_tau(F)=sum_(n>=0) tau^(2n)(-iF)^n/(2n)!
                +sum_(n>=0) tau^(2n)(iF)^n/(2n)!.
Equivalently C_tau(F)=cosh(tau sqrt(-iF))+cosh(tau sqrt(iF)), interpreted by its entire series, so no square-root branch is chosen. Define the real harmonic function on all of S
 H_B(s)=exp(c_B)[4 Re C_(tau_B)(eta w(s))
                   +18 exp(1+epsilon_B b_B) Re Q(s)^(epsilon_B)]
and the positive numerical bound
 M_B(s)=exp(c_B)[8 exp(tau_B sqrt(|eta w(s)|))
                   +18 exp(1+epsilon_B b_B)|Q(s)|^(epsilon_B)].

(1) On {|z|<=B} in S, H_B>=exp(gamma_B sqrt(1+|w|))>0. Positivity outside that region is not asserted. For every holomorphic map j:Delta->S for which |z composed with j|<=B on the WHOLE disk,
 sup_(0<r<1) int_(S^1) exp(gamma_B sqrt(1+|w(j(r xi))|)) dm(xi)
       <=H_B(j(0))<=M_B(j(0)).                                      (L)
If the full finite angular endpoint triple beta_j=(z_b^j,w_b^j,R_b^j) exists m-almost everywhere, its measure nu_j=(beta_j)_*m obeys the corresponding endpoint bound. This measure is not identified with any restriction of mu.

(2) Put z0=Z(0), w0=W(0), Q0=Q(s0), v0=log(|z0-a0|/rho)>0, and define
 c_*=[16 sqrt(2)c_eta(A+1)]^(-1),
 K_*=exp(1/(16sqrt(2)))
           [8 exp(sqrt(|eta w0|)/16)+18 exp(33/32)|Q0|^(1/32)].
For every real B>max(1,|z0|,|a0|+rho) and T>=0, the ORIGINAL measure satisfies
 mu{(b,c,r):|c|>T}
 <=K_*exp[-c_*sqrt((1+T)/(1+B))]
                  +v0/log((B-|a0|)/rho).                            (O)

There is a more precise version with a specified joint-exit remainder. If Z is nonconstant, take such a B outside the countable set of moduli |Z(zeta)| at critical points Z'(zeta)=0. Choose any increasing sequence r_n->1 such that the circle |zeta|=r_n is transverse to the level |Z|=B. For each n, let Omega_(B,r_n) be the component containing 0 of {|zeta|<r_n,|Z(zeta)|<B}, let omega_(B,r_n) be its harmonic probability measure from 0, and let A_(B,r_n) be its artificial boundary portion |Z|=B (corner points can be allocated either way). Let u_(r_n,T) be the Poisson extension to {|zeta|<r_n} of the function 1_{|W(r_n xi)|>T} on its entire circle. Define
 E_(B,r_n)(T)=int_(A_(B,r_n)) u_(r_n,T) d omega_(B,r_n),
 E_B(T)=liminf_(n->infinity) E_(B,r_n)(T).
Then
 0<=E_B(T)<=v0/log((B-|a0|)/rho),
 mu{|c|>T}<=H_B(s0) exp(-gamma_B sqrt(1+T))+E_B(T).                  (J)
If Z is constant, set Omega_(B,r)=r Delta, A_(B,r)=empty, and E_B(T)=0; (J) holds. No limiting equality of artificial measures is claimed. If, for one permissible fixed B, the additional estimate E_B(T)=O(T^(-beta)) as T->infinity holds with beta>1/2, the original half-moment int sqrt(1+|c|)dmu is finite. Such a decay estimate is not a conclusion of this theorem.

(3) Suppose E_1,E_2,... are disjoint measurable subsets covering Mixed_z up to a mu-null set. For each index j with m_j=mu(E_j)>0, let j_j:Delta->S be a whole parameter disk with |z composed with j_j|<=B_j for some B_j>=1, and with a finite angular endpoint triple almost everywhere. Put nu_j=(beta_(j_j))_*m. Suppose that mu restricted to E_j is absolutely continuous with respect to nu_j, on the SAME measurable space C^3 with the SAME endpoint coordinates including the actual R-coordinate. Let
 f_j=d(mu|_(E_j)/m_j)/dnu_j,
 D_j=int f_j log f_j dnu_j in [0,infinity],
with 0 log 0=0. Then the extended nonnegative integrals obey
 int_(Mixed_z) sqrt(1+|c|) dmu(b,c,r)
 <=sum_(j:m_j>0) [m_j/gamma_(B_j)]
              [D_j+log M_(B_j)(j_j(0))].                            (E)
Consequently finiteness of the displayed weighted entropy sum suffices for the original Mixed_z half-moment. The absolute continuity and this summability are additional assumptions. They are not consequences asserted here.

Every conclusion (1)-(3) has a reflected version with z and w exchanged, lambda in place of eta, Gamma replaced in the controlled-coordinate condition by conjugate(Gamma), and log(|W-conjugate(a0)|/rho) in the escape comparison. In particular the reflected (E) controls Mixed_w. The same A can be enlarged once to handle both orientations; |lambda|=|eta|, while the basepoint bounds are evaluated with the exchanged coordinates.

(4) If the ADDITIONAL interior joint-growth condition
 min(1+|z(s)|,1+|w(s)|)<=B0 for all s in S                          (G)
holds for some finite B0>=1, then there are c,C>0, depending only on the fixed source data, B0 and s0, such that
 sup_(0<r<1) int_(S^1)
     exp[c sqrt(1+|Z(r xi)|+|W(r xi)|)] dm(xi)<=C.                    (I)
The same bound holds under the original endpoint law mu. Hence both original Mixed half-moments are finite under (G).

The analytic interface (S) and finite original endpoint map were explicit hypotheses; no new existence theorem for this interface is asserted. The conclusions do not establish (G), the weighted entropy summability in (E), or integrable decay of E_B. In particular they do not establish the unconditional original-measure half-moment or fixed-single-plane-wave uniqueness.. Proof:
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

Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T130320Z_3bf2d4dc1f23/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, verify its external citation, and write the verdict JSON to the specified path.
exec
/bin/bash -lc "pwd; rg --files -g 'AGENTS.md' -g 'SKILL.md' -g 'GUIDANCE.md' .agents /home/ddd/src/Pharos/agents/skills/verify ../expert_guidance 2>/dev/null" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
../expert_guidance/GUIDANCE.md
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat AGENTS.md ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.
# CURRENT — 2026-10-21 已授权的2维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证、human-closed物理构造限制与共享计算限额不变。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal、不重开物理反例构造仍有效；原不增加角色限制已由12:02UTC新指令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

codex
The statement explicitly supplies the analytic interface, canonical logarithm, and endpoint limits, so those need no separate existence proof here. I’m checking the source estimates and constants that support the harmonic majorant.
codex
The source estimates and the pointwise harmonic majorant check out, including the constants in (15). Next I’m checking the passage to the original endpoint measure, especially the artificial-boundary term and the limit over radii.
codex
The original-measure comparison also checks out: the proof keeps the full-circle measure and uses Fatou’s lemma correctly with the liminf remainder. The entropy transfer and joint-growth arguments are internally consistent. I’ll now verify the cited lemma against the paper.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: "0801.4708" "Lemma 2.4" finite measure f psi f log entropy ...
web search: 
web search: 'Lemma 2.4'
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

codex
The citation matches Lemma 2.4, equation (2.7), in the specified arXiv version. Its hypotheses agree with the proof’s use, and the truncation argument handles the integrability condition. I’m writing the verification report now.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T130320Z_3bf2d4dc1f23/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T130320Z_3bf2d4dc1f23/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T130320Z_3bf2d4dc1f23/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ca53f8e7067066033b715128e1116efd7d31706a
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T130320Z_3bf2d4dc1f23/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified all five proof sections in textual order. The uniform source-logarithm bounds and complete kernel estimates establish (14) in both orientations. The entire-series calculation proves the harmonic majorant with the stated constants, giving (L) and its auxiliary endpoint bound while retaining the canonical logarithm. The harmonic-measure comparison on truncated original disks, the strict-tail Fatou argument, and the exceptional-radius and exceptional-B handling establish (J) and (O) for the original measure, with precisely the stated joint-exit remainder. The normalized entropy argument correctly uses truncation and proves (E) for extended nonnegative integrals under the explicit absolute-continuity assumptions. Under (G), the joint-phase estimate supplies a positive global harmonic majorant and proves (I) and both half-moment conclusions. After querying arXiv theorem search, the external citation was verified directly against [Arnaudon–Thalmaier–Wang, arXiv:0801.4708v1, Lemma 2.4, equation (2.7)](https://arxiv.org/pdf/0801.4708v1#page=5); its measure-space hypotheses match, and the proof independently supplies the needed extension. The statement is self-contained, and no hard-prohibition violation was found. The supplied analytic interface and endpoint limits remain hypotheses; the additional moment conditions are not inferred without proof. No critical errors or gaps were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T130320Z_3bf2d4dc1f23/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T130320Z_3bf2d4dc1f23/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ca53f8e7067066033b715128e1116efd7d31706a
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T130320Z_3bf2d4dc1f23/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified all five proof sections in textual order. The uniform source-logarithm bounds and complete kernel estimates establish (14) in both orientations. The entire-series calculation proves the harmonic majorant with the stated constants, giving (L) and its auxiliary endpoint bound while retaining the canonical logarithm. The harmonic-measure comparison on truncated original disks, the strict-tail Fatou argument, and the exceptional-radius and exceptional-B handling establish (J) and (O) for the original measure, with precisely the stated joint-exit remainder. The normalized entropy argument correctly uses truncation and proves (E) for extended nonnegative integrals under the explicit absolute-continuity assumptions. Under (G), the joint-phase estimate supplies a positive global harmonic majorant and proves (I) and both half-moment conclusions. After querying arXiv theorem search, the external citation was verified directly against [Arnaudon–Thalmaier–Wang, arXiv:0801.4708v1, Lemma 2.4, equation (2.7)](https://arxiv.org/pdf/0801.4708v1#page=5); its measure-space hypotheses match, and the proof independently supplies the needed extension. The statement is self-contained, and no hard-prohibition violation was found. The supplied analytic interface and endpoint limits remain hypotheses; the additional moment conditions are not inferred without proof. No critical errors or gaps were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T130320Z_3bf2d4dc1f23/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified all five proof sections in textual order. The uniform source-logarithm bounds and complete kernel estimates establish (14) in both orientations. The entire-series calculation proves the harmonic majorant with the stated constants, giving (L) and its auxiliary endpoint bound while retaining the canonical logarithm. The harmonic-measure comparison on truncated original disks, the strict-tail Fatou argument, and the exceptional-radius and exceptional-B handling establish (J) and (O) for the original measure, with precisely the stated joint-exit remainder. The normalized entropy argument correctly uses truncation and proves (E) for extended nonnegative integrals under the explicit absolute-continuity assumptions. Under (G), the joint-phase estimate supplies a positive global harmonic majorant and proves (I) and both half-moment conclusions. After querying arXiv theorem search, the external citation was verified directly against [Arnaudon–Thalmaier–Wang, arXiv:0801.4708v1, Lemma 2.4, equation (2.7)](https://arxiv.org/pdf/0801.4708v1#page=5); its measure-space hypotheses match, and the proof independently supplies the needed extension. The statement is self-contained, and no hard-prohibition violation was found. The supplied analytic interface and endpoint limits remain hypotheses; the additional moment conditions are not inferred without proof. No critical errors or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T130320Z_3bf2d4dc1f23/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T130320Z_3bf2d4dc1f23/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ca53f8e7067066033b715128e1116efd7d31706a
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T130320Z_3bf2d4dc1f23/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified all five proof sections in textual order. The uniform source-logarithm bounds and complete kernel estimates establish (14) in both orientations. The entire-series calculation proves the harmonic majorant with the stated constants, giving (L) and its auxiliary endpoint bound while retaining the canonical logarithm. The harmonic-measure comparison on truncated original disks, the strict-tail Fatou argument, and the exceptional-radius and exceptional-B handling establish (J) and (O) for the original measure, with precisely the stated joint-exit remainder. The normalized entropy argument correctly uses truncation and proves (E) for extended nonnegative integrals under the explicit absolute-continuity assumptions. Under (G), the joint-phase estimate supplies a positive global harmonic majorant and proves (I) and both half-moment conclusions. After querying arXiv theorem search, the external citation was verified directly against [Arnaudon–Thalmaier–Wang, arXiv:0801.4708v1, Lemma 2.4, equation (2.7)](https://arxiv.org/pdf/0801.4708v1#page=5); its measure-space hypotheses match, and the proof independently supplies the needed extension. The statement is self-contained, and no hard-prohibition violation was found. The supplied analytic interface and endpoint limits remain hypotheses; the additional moment conditions are not inferred without proof. No critical errors or gaps were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified all five proof sections in textual order. The uniform source-logarithm bounds and complete kernel estimates establish (14) in both orientations. The entire-series calculation proves the harmonic majorant with the stated constants, giving (L) and its auxiliary endpoint bound while retaining the canonical logarithm. The harmonic-measure comparison on truncated original disks, the strict-tail Fatou argument, and the exceptional-radius and exceptional-B handling establish (J) and (O) for the original measure, with precisely the stated joint-exit remainder. The normalized entropy argument correctly uses truncation and proves (E) for extended nonnegative integrals under the explicit absolute-continuity assumptions. Under (G), the joint-phase estimate supplies a positive global harmonic majorant and proves (I) and both half-moment conclusions. After querying arXiv theorem search, the external citation was verified directly against [Arnaudon–Thalmaier–Wang, arXiv:0801.4708v1, Lemma 2.4, equation (2.7)](https://arxiv.org/pdf/0801.4708v1#page=5); its measure-space hypotheses match, and the proof independently supplies the needed extension. The statement is self-contained, and no hard-prohibition violation was found. The supplied analytic interface and endpoint limits remain hypotheses; the additional moment conditions are not inferred without proof. No critical errors or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T130320Z_3bf2d4dc1f23/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T130320Z_3bf2d4dc1f23/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ca53f8e7067066033b715128e1116efd7d31706a
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T130320Z_3bf2d4dc1f23/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified all five proof sections in textual order. The uniform source-logarithm bounds and complete kernel estimates establish (14) in both orientations. The entire-series calculation proves the harmonic majorant with the stated constants, giving (L) and its auxiliary endpoint bound while retaining the canonical logarithm. The harmonic-measure comparison on truncated original disks, the strict-tail Fatou argument, and the exceptional-radius and exceptional-B handling establish (J) and (O) for the original measure, with precisely the stated joint-exit remainder. The normalized entropy argument correctly uses truncation and proves (E) for extended nonnegative integrals under the explicit absolute-continuity assumptions. Under (G), the joint-phase estimate supplies a positive global harmonic majorant and proves (I) and both half-moment conclusions. After querying arXiv theorem search, the external citation was verified directly against [Arnaudon–Thalmaier–Wang, arXiv:0801.4708v1, Lemma 2.4, equation (2.7)](https://arxiv.org/pdf/0801.4708v1#page=5); its measure-space hypotheses match, and the proof independently supplies the needed extension. The statement is self-contained, and no hard-prohibition violation was found. The supplied analytic interface and endpoint limits remain hypotheses; the additional moment conditions are not inferred without proof. No critical errors or gaps were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
77,251
{
  "verification_report": {
    "summary": "Verified all five proof sections in textual order. The uniform source-logarithm bounds and complete kernel estimates establish (14) in both orientations. The entire-series calculation proves the harmonic majorant with the stated constants, giving (L) and its auxiliary endpoint bound while retaining the canonical logarithm. The harmonic-measure comparison on truncated original disks, the strict-tail Fatou argument, and the exceptional-radius and exceptional-B handling establish (J) and (O) for the original measure, with precisely the stated joint-exit remainder. The normalized entropy argument correctly uses truncation and proves (E) for extended nonnegative integrals under the explicit absolute-continuity assumptions. Under (G), the joint-phase estimate supplies a positive global harmonic majorant and proves (I) and both half-moment conclusions. After querying arXiv theorem search, the external citation was verified directly against [Arnaudon–Thalmaier–Wang, arXiv:0801.4708v1, Lemma 2.4, equation (2.7)](https://arxiv.org/pdf/0801.4708v1#page=5); its measure-space hypotheses match, and the proof independently supplies the needed extension. The statement is self-contained, and no hard-prohibition violation was found. The supplied analytic interface and endpoint limits remain hypotheses; the additional moment conditions are not inferred without proof. No critical errors or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
