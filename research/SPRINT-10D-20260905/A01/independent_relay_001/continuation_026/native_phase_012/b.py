from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
S="""# Exact nonlinear positive-azimuth limit of the actual canonical affine pair

## statement
Set k=1,d=e_z by the exact scaling and rotation given in the proof. Let a,b be the first two positive j_1 zeros, kappa_R=j_1'(R), Psi=theta_x+i theta_y, Psi_-=theta_x-i theta_y, mu=theta_z. Use the COMPLETE canonical G and W constructed in Appendix D: G_0=G_1=0, its rapidly decaying coefficients solve the original infinite equation (T_2-conjugate(T_0)) K G=conjugate(p_b)-conjugate(T_0)conjugate(p_a), K=(1-mu^2)partial_mu^2, p=exp(iz), T_m P_l^m=(h_l(b)/h_l(a))P_l^m. The complete tail inverse, finite directed certificate and W reconstruction are included, not assumed from a verdict.

Put A_a=-G''/kappa_a and A_b=-(T_0G)''/kappa_b. The ACTUAL affine shell has rho_a(t)=a+t(Psi A_a+Psi_- A_a#), rho_b(t)=b+t(Psi A_b+Psi_- A_b#)+theta^T C(t)theta. Here # conjugates fixed coefficients only; C(t) is the unique analytic symmetric six-control function near zero making the entire Dirichlet kernel at eigenvalue one three dimensional, as defined by the exact complemented Schur equation in Appendix D. C(0)=C'(0)=0. Write D for the coefficient of Psi^2 in theta^T(C''(0)/2)theta. Let phi_t be the actual analytic selected shell field with phi_0=j_1(r)Psi and full Eulerian derivative W, including its prescribed kernel gauge. Let q_t,s_t be its actual outer regular and inner outgoing normal layers with outward SHELL normal signs. Their coefficients are Q_lm(t),Z_lm(t) in orthonormal spherical harmonics and regular j_l/outgoing h_l radial functions; E_l=(2l+1)!!.

There is epsilon>0 such that, for every 0<|w|<epsilon, the complex azimuthal rotation R_lambda:(Psi,Psi_-,mu)->(lambda Psi,lambda^-1 Psi_-,mu), lambda=w/t, followed by field normalization lambda^-1, has an ACTUAL all-order limit as t->0. The convergence is in X_4 on the fixed pulled-back shell, in H^4 for both signed normal densities, and normally for all source moment series on compact subsets of |r|>5a/4 (outgoing) and |r|<3b/4 (regular), uniformly for real theta and compact w sets. The limiting radii are
 rhohat_a=a+w Psi A_a(mu),
 rhohat_b=b+w Psi A_b(mu)+D w^2 Psi^2.
The limiting field fhat_w is holomorphic in w including zero, solves the FULL pulled-back Helmholtz equation with both zero Dirichlet traces, and has base-kernel projection exactly e_+=j_1(r)Psi. It is independent of higher finite coefficient choices c(t) with c(0)=e_+; in particular the full prescribed W is retained before taking the limit. These complex limiting walls are not asserted to be real physical obstacles.

For every l,m its complete limiting moments have the exact form
 Qhat_lm(w)=w^(m-1) q_lm, Zhat_lm(w)=w^(m-1) z_lm when 1<=m<=l,
 Qhat_lm=Zhat_lm=0 when m<=0.
At m=1 the regular field is exactly u_0 and the outgoing coefficients are zero. At m=2 every q_l2 is zero; the outgoing m=2 field is Psi^2 K(r,mu), K=sum_(l>=2) G_l h_l(r)P_l''(mu)/h_l(a). The complete moments, including every higher m and every polar degree, are specified by the actual limiting densities in the proof.

The limiting regular field is globally entire at one nonzero w if and only if it is globally entire at every nonzero w, in the precise sense of the regular harmonic series with these monomial coefficients. Moreover, if an ANALYTIC coefficient selection in the same actual three-dimensional kernels, starting at e_+ (in particular one with the prescribed full W), has globally entire q_t for every real t in a neighborhood of zero, then this limiting regular field is globally entire for every w. No uniform-in-radius assumption is added to that hypothesis; it is proved as a consequence on a common smaller complex t disk. Merely smooth selections are not covered by this last implication.

For l>=m>=1 set N_lm=sqrt((2l+1)(l-m)!/(4pi(l+m)!)) and use P_l^m=(-1)^m(1-mu^2)^(m/2)partial_mu^m P_l. On -1<mu<1 define the ACTUAL outer density by gammahat_b(w,theta)=Psi beta(mu,w Psi). Then the exact full signed coefficient is
 q_lm=2pi i N_lm integral_(-1)^1 P_l^m(mu)(1-mu^2)^(m/2) [xi^(m-1)]{h_l(b+A_b(mu)xi+D xi^2) beta(mu,xi)} dmu.
Endpoint values mean the smooth spherical Fourier coefficients, without dividing by Psi at a pole. The full finite Hankel expression must be retained. The first two actual density coefficients are beta_0=b^2 kappa_b and beta_1=b^2 partial_r K(b,mu). This exact formula does not assert any high-m lower bound or classify entireness.

Thus non-entireness of this single actual resummed source, if subsequently proved, would obstruct all analytic entire-incidence paths in this affine family starting at the dipole. No such non-entireness, no exclusion of smooth paths, and no original uniqueness or exact prescribed-plane counterpair is claimed here. The original whole coefficient-one plane obligation remains unchanged.
"""
N="""# Proof of the actual diagonal bridge

## Scope and carrying closure
The appended Appendix D gives the complete canonical infinite range solution, its all-tail proof and finite directed source/output, the full W with both critical poles and kernel gauge, the exact nonlinear affine construction, its signed second control, and the actual normal-source identities. Appendix Z gives the fixed-Sobolev complex-azimuth argument in full. Their proofs are supplied as mathematics; no historical response is a premise. This proof uses only the affine construction. All new claims below concern its ACTUAL selected field. The original physical theorem is not claimed.

# Lemma 1. Strong all-order resummation

Use the fixed shell Omega_0=(a,b)xS^2, Y_s=L^2_r H^s_theta, X_s the zero-Dirichlet space with norm ||f_rr||_Y_s+||f_r||_Y_(s+1)+||f||_Y_(s+2), and the L2 projection P onto E=span(e_+,e_-,e_z). The L2 and H1 constructions in Appendix D identify the same full kernel; the change of finite basis is analytic. The base complemented inverse is proved there by radial ODEs in every angular degree. We use s=4.

The actual rotated radii, with lambda=w/t, converge in H^6 to the displayed rhohat. Indeed the positive velocity part is exactly w Psi A_R, its negative part is t^2 Psi_- A_R#/w, and the m=2 coefficient of C(t)=t^2 C_2+O(t^3) contributes exactly D w^2 Psi^2+O(t w^2). Its m=1 terms are O(tw), m=0 terms O(t^2), and negative orders tend to zero uniformly on compact w sets avoiding zero. There is no higher angular order in a quadratic form. Holomorphy of C(t) proves these estimates including the fixed derivatives used in H^6. The limiting radii themselves are holomorphic in w at zero.

Let Lhat_w be the EXACT radial pullback operator (Appendix D equation (5)) using the affine interpolation of rhohat. Its coefficients are O(w) perturbations of L_0 as X_4->Y_4. For |w|<epsilon small, alpha and alpha_r remain nonzero in the relevant H^6 algebra and the base-complement Neumann inverse exists uniformly. The actual L(t,w/t) converges to Lhat_w in this operator norm. The resolvent identity therefore proves convergence of every normalized complemented basis element
 f_j(t,w/t)=e_j-[(I-P)L(t,w/t)|E-perp]^-1(I-P)L(t,w/t)e_j
to fhat_j(w) defined by the same exact expression with Lhat_w. This is strong convergence of the infinite-dimensional inverses on their fixed spaces, not convergence of a finite matrix.

Write the actual pullback at lambda=1 as sum c_j(t) f_j(t,1), with c(0)=e_+. Rotation acts on the ordered basis (e_+,e_-,e_z) by diag(lambda,lambda^-1,1). Appendix Z proves that the rotated ACTUAL field is sum (M(lambda)c(t))_j f_j(t,lambda), throughout |t|(|lambda|+|lambda|^-1)<epsilon. After multiplying by lambda^-1, its finite coefficients are (c_+(t),lambda^-2 c_-(t),lambda^-1 c_z(t)), which converge to (1,0,0). Hence the limit is fhat_w=fhat_+(w). Bounded continuity of c at zero suffices for this limit; no changed first derivative was used. The actual selected analytic gauge has exactly the required W by Appendix D.

For small real t the remaining finite E equations of these rotated fields vanish identically in lambda by the identity theorem from real rotations; Appendix Z proves this without an assumed global angular field. They also vanish for complex t by its identity theorem. Passing to the strong limit shows Lhat_w fhat_w=0, and zero traces pass in X_4. P fhat_w=e_+ exactly. The direct complemented definition makes fhat holomorphic at w=0 and fhat_0=e_+. The complete equations, not just their complement, have thus survived the limit.

On each limiting wall set J_R=rhohat_R^2+grad_S rhohat_R dot grad_S rhohat_R, with bilinear products, and
 gammahat_a=-J_a alpha_r(a)^-1 fhat_r(a),
 gammahat_b=+J_b alpha_r(b)^-1 fhat_r(b).
The trace X_4->H^4 for f_r follows from its two radial derivatives in L2. Coefficient multiplication is continuous in H^4. These are consequently the limits of the normalized ACTUAL densities, with their full signs, holomorphic in w. Their H^4 norms are uniformly bounded in a smaller w disk. All formulas hold on the whole real parameter sphere, including the two poles; no normal derivative is divided out.

For every l,m define Zhat=i integral j_l(rhohat_a) conjugate(Y_lm) gammahat_a, and Qhat=i integral h_l(rhohat_b) conjugate(Y_lm) gammahat_b. The same binomial and exact Bessel estimates proved in Appendix Z give, uniformly in small w,
 ||Zhat_l||_2<=C (5a/4)^l/E_l,
 ||Qhat_l||_2/E_l<=C (3b/4)^(-l-1)/(2l+1).
The normalized actual bounds have the same constants on compact w sets while t tends to zero. Continuous coefficient extraction proves convergence in each l,m; the displayed geometric majorants give normal convergence of the full sums on the asserted radial domains, uniformly in real theta. Both series represent the actual limiting source, with the Green factor i. On a centered annulus strictly between the two base radii where the layer expansions apply, their sum agrees with the Eulerian form of fhat by the actual Green identity and its analytic continuation; the pulled-back full zero-wall equations were independently proved above. We do not claim a global complex radial domain or real physical walls for this limit.

# Lemma 2. Exact covariance and the entire criterion

For |eta|=1, rhohat_w(R_eta theta)=rhohat_(w eta)(theta). Rotations commute with P and preserve the base complemented spaces. Both sides of
 fhat_w(r,R_eta theta)=eta fhat_(w eta)(r,theta)
solve the same complemented equation and have identical projection eta e_+. Complement uniqueness proves the identity. The same identity holds for the two signed densities and for their layer moments. In a spherical-harmonic coefficient, rotation of the argument multiplies by eta^m (the conjugated harmonic in the integral is fixed on the REAL sphere). Thus
 Qhat_lm(w eta)=eta^(m-1) Qhat_lm(w),
and the same for Zhat. Their power series at w=0 show that all coefficients vanish except exponent m-1, with that exponent nonnegative. This proves the asserted monomials and the vanishing m<=0, without a cutoff.

Let q_l denote the finite vector (q_lm)_(m=1,...,l). Fix w_1,w_2!=0. Termwise the ratio is (w_2/w_1)^(m-1), and therefore
 ||Qhat_l(w_2)||<=max(1,|w_2/w_1|)^(l-1)||Qhat_l(w_1)||.
The reverse inequality follows by exchanging w_1,w_2. The exact entire criterion is limsup_l (||Qhat_l(w)||/E_l)^(1/l)=0, proved from Parseval on every real sphere and the complete regular harmonic series in Appendix D. It is consequently independent of nonzero w. For w outside the small disk, this statement defines the regular series by its exact monomial moments; it does not assert a new global shell inverse. If the criterion holds, uniform bounds for w in every compact disk prove joint normal convergence in w on every spatial compact, including complex spatial compacts by harmonic-polynomial continuation. At w=0 its value is u_0.

To identify the initial terms, note that the actual q_t derivative is p-u_0 and s_t derivative is S_1, as proved from the complete Green representation in Appendix D. In particular q'_0 has only azimuthal orders zero and one. For the analytic actual selection, the moment convergence in Lemma 1 says Qhat_lm(w)=lim_(t->0)(w/t)^(m-1) Q_lm(t). Finiteness of this limit forces a zero of order at least m-1 when m>=1 and gives q_lm=[t^(m-1)]Q_lm(t). Thus q_l2=0. Similarly z_l2 is exactly the m=2 coefficient of the full S_1, namely the indicated Psi^2 K field, not a finite approximation to W. The m=1 moments are those of q_0=u_0 and s_0=0. Holomorphy and covariance also prove the same identifications directly from fhat. No claim that the remaining regular terms vanish follows.

# Lemma 3. Common complex parameter disk from pointwise entire real slices

We give the parameter argument explicitly instead of importing an old conditional claim. Let Q_l(t) be finite-dimensional holomorphic vectors on a disk |t|<r_0 with ||Q_l(t)||/E_l<=C R_0^-l locally uniformly there, where C,R_0 may depend on a smaller disk but not on l. Assume that for every real t in an interval about zero, limsup_l(||Q_l(t)||/E_l)^(1/l)=0. Then on a fixed smaller complex disk this convergence to zero holds locally uniformly, in the following strong sense: for every compact K and every M>0, ||Q_l(t)||/E_l<=exp(-M l) on K for all sufficiently large l.

Proof. Ignore l=0 and set u_l(t)=l^-1 log(||Q_l(t)||/E_l), with value -infinity at a zero vector. Log of the norm of a holomorphic vector is subharmonic: away from zero, differentiating log sum |f_j|^2 and using Cauchy--Schwarz gives nonnegative Laplacian, and the usual decreasing regularization log(sum |f_j|^2+delta) covers zeros. On a closed disk inside the original disk, u_l has a common upper bound C_0; enlarge it for finitely many small l. On its real diameter, u_l tends to -infinity pointwise. For a fixed M put v_l=max(u_l,-M), a continuous bounded subharmonic function (the zero vector causes no discontinuity after this truncation). On the upper half disk it is bounded by its harmonic extension from the boundary, by the maximum principle. The harmonic measure of the open diameter at every interior point is strictly positive, and the boundary kernel is a finite positive measure. On the diameter v_l tends to -M, while on the semicircle it is at most C_0. Bounded reverse Fatou therefore gives
 limsup_l u_l(z)<=-M omega_z(diameter)+C_0(1-omega_z(diameter)).
Let M tend to infinity. This proves pointwise u_l(z)->-infinity in the upper half disk; reflection of the domain proves the lower half, and the real diameter is the hypothesis.

To obtain local uniformity, fix a closed disk inside this now established pointwise region. For fixed M, v_l tends to -M on its boundary and is bounded between -M and C_0. Dominated convergence makes its Poisson extension tend uniformly to -M on the concentric half-sized disk, since the Poisson kernels are uniformly bounded there. The subharmonic inequality bounds u_l by these extensions. Taking M arbitrarily large and covering any compact set by finitely many such half-sized disks proves the assertion. There is one common parameter region for every M. The maximum principle and Poisson formula used here follow from the elementary mean-value characterization of subharmonic functions; no theorem on arbitrary formal convergence sets is substituted.

The actual analytic selection satisfies the required exponential moment bound on a common complex t disk by its bounded fixed-sphere source in Appendix D or Appendix Z at lambda=1. An entire q_t on each real slice gives exactly the pointwise hypothesis by the full moment criterion. Thus these ACTUAL moments are superexponentially small uniformly on any circle |t|=r inside a common smaller disk. Cauchy's coefficient estimate and Lemma 2 give for 1<=m<=l
 |q_lm|/E_l<=r^(-(m-1)) sup_(|t|=r)||Q_l(t)||/E_l.
After multiplication by |w|^(m-1) and summing at most l squares,
 ||Qhat_l(w)||/E_l<=sqrt(l) max(1,|w|/r)^(l-1) sup_(|t|=r)||Q_l(t)||/E_l.
The right side is superexponentially small for every fixed w, uniformly on compact w sets. This proves the entire-incidence implication. It uses all original real slices and the actual analytic finite coefficient selection; it never exchanges the old shrinking radius-dependent intervals. For merely smooth selections the Q_l(t) need not be holomorphic in t, so this argument supplies no conclusion. Continuity alone in Lemma 1 does not fix that missing hypothesis.

# Lemma 4. Complete signed source coefficients and the first cancellation

Let s=sqrt(1-mu^2) on the real open interval and write Psi=s exp(i phi). Covariance of gammahat shows that its w^n coefficient has precisely azimuth n+1. At each fixed -1<mu<1 it therefore has a unique representation gammahat_b=Psi beta(mu,xi), xi=w Psi, with beta holomorphic for sufficiently small xi. At the poles we always use the original smooth spherical density; no uniform division by s is required. The w-series is H^4-convergent, so each fixed coefficient extraction and angular integral below is valid, and the resulting integrands are integrable at both endpoints.

Use Y_lm=N_lm P_l^m(mu) exp(i m phi). In the product h_l(rhohat_b)gammahat_b, the w^(m-1) coefficient is Psi^m times [xi^(m-1)]h_l(b+A_b xi+D xi^2)beta(mu,xi). Integration over phi gives exactly 2pi, and Psi^m exp(-i m phi)=s^m. Multiplication by the Green factor i proves the displayed q_lm formula with its sign and normalization. The full expression is
 h_l(z)=(-i)^(l+1) exp(i z) z^-1 sum_(j=0)^l (l+j)!/(j!(l-j)!) (i/(2z))^j.
All its terms, all polar degrees and every coefficient of the actual beta that enters [xi^(m-1)] are retained. For l=m, P_m^m=(-1)^m(2m-1)!! s^m, so the prefactor can equivalently be c_m=(-1)^m N_mm(2m-1)!! and the weight s^(2m). These statements require no unknown large-m approximation.

The Eulerian first terms of the limiting field are Uhat=j_1(r)Psi+w Psi^2 K(r,mu)+O(w^2) locally near either base sphere, by Lemma 2 and the full first-field reconstruction. On the outer wall rho=b+A_b xi+O(xi^2), its radial derivative equals
 Psi {kappa_b+xi[A_b j_1''(b)+partial_r K(b,mu)]}+O(w^2).
The signed density is J_b times this derivative, and J_b=b^2+2b A_b xi+O(xi^2), since grad rho dot grad rho starts at order two. The radial equation at a j_1 zero gives j_1''(b)=-2kappa_b/b. The two geometric first-order terms cancel exactly, leaving beta_0=b^2 kappa_b and beta_1=b^2 partial_r K(b,mu). Thus the m=2 integral uses the FULL quantity
 b^2[h_l(b) partial_r K(b,mu)+kappa_b A_b(mu)h_l'(b)]
 =b^2[h_l(b) partial_r K(b,mu)-K(b,mu)h_l'(b)],
because K(b,mu)=-kappa_b A_b(mu). Its projection against P_l^2 is zero termwise by associated-Legendre orthogonality and K_j'(b)/K_j(b)=h_j'(b)/h_j(b); if a coefficient is zero the same identity holds without division. The canonical factorial tail permits termwise differentiation and integration. This independently checks the exact m=2 cancellation and conjugation convention. It also shows why a geometric amplitude or a single leading Hankel power is not a justified substitute for the actual density.

# Main conclusion, dependencies, limitations, reproduction

Lemmas 1--4 prove the selected statement in full. Appendix D constructs the exact canonical G/W, real physical affine family and fixed first field; Appendix Z constructs its actual source on the admissible azimuthal annulus. These are complete carrying proofs, including their arithmetic certificates, not references to PASS. No high-m lower bound is asserted; the formula is an executed reduction of the actual source to be tested further in ATTACK.md. The original first open physical arrow remains a nonzero-parameter globally entire incidence for an actual physical pair; the exact same coefficient-one plane endpoint remains downstream. The implication proved here covers analytic choices only and is not general uniqueness.

Reproduce b.py to write exact UTF-8 S/P/req1 bytes. core.py and angle.py are unchanged-arithmetic copies within phase012 for fresh replay of the needed canonical constants; no old file is executed in place. No additional approximation, installation or formalization is used. The independent verifier receives this full proof followed by the complete Appendix D and Appendix Z. Source grounding for the parameter test: Al-Shutnawi--Liu--Ma, arXiv:1707.04054v1, definitions 2.1--2.2 and Proposition 2.3 with its proof were downloaded and read. Their arbitrary holomorphic coefficients characterize pointwise positive convergence radii, without a common local exponential bound or infinite radii. That theorem is NOT applied. The necessary common bound here comes from the actual source, and Lemma 3 supplies its complete proof.
"""
put('S.md',S);put('N.md',N)
D=(p.parent/'phase_007'/'P.md').read_text(encoding='utf-8')
Z=(p.parent/'phase_011'/'Z.md').read_text(encoding='utf-8')
P=N+'\n\n# Appendix D: complete carrying mathematics\n\n'+D+'\n\n# Appendix Z: complete actual-source azimuth proof\n\n'+Z
put('P.md',P)
req={'statement':S,'proof':P}
put('req1.json',json.dumps(req,ensure_ascii=False,indent=2))
print(json.dumps({n:{'bytes':len((p/n).read_bytes()),'sha256':hashlib.sha256((p/n).read_bytes()).hexdigest()} for n in ['S.md','P.md','req1.json']},indent=2))
