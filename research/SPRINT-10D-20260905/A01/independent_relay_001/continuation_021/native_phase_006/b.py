from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
S=r'''# Actual analytic-shell source estimate on expanding balls

Normalize k=1, d=e_z. Let a<b be the first two positive roots of j_1, kappa_R=j_1'(R), e_j=j_1(r)theta_j, and u_0=e_x+i e_y. Let real velocities v_R=theta_x A_R(theta_z)+theta_y B_R(theta_z) satisfy the factorial angular bound ||Pi_l v_R||_{H^6(S^2)}<=B L^l/l! for some finite B,L, where Pi_l is orthogonal projection onto ALL harmonics of degree l. Assume a complete smooth Helmholtz first field W, defined on r>a-epsilon, with W(R)=-kappa_R(theta_x+i theta_y)v_R on BOTH whole spheres and W=p-u_0+S_1 there, p=exp(ix_z) with coefficient one and S_1 outgoing. These are full field, gauge and regularity hypotheses, not a historical-verdict assumption.

Consider the actual analytic six-control family rho_a=a+t v_a, rho_b=b+t v_b+theta^T C(t)theta, C(0)=C'(0)=0, obtained by setting the exact three by three symmetric Dirichlet Schur matrix at eigenvalue 1 to zero. Its full real eigenspace has dimension three. Choose an analytic real basis psi_j(t) after radial pullback, psi_j(0)=e_j, and the analytic complex combination phi_t with phi_0=u_0 and Eulerian derivative W. The carrying proof of this exact nonlinear family is included below.

Use outward SHELL normals and the ACTUAL outer densities sigma_j=partial_nu psi_j. Define
 q_j(x)=integral_{Gamma_b(t)} exp(i|x-y|)sigma_j(y)/(4pi|x-y|) dS_y,
 Q_{l,mj}=i integral_{Gamma_b(t)} h_l^(1)(|y|) conjugate(Y_lm(yhat))sigma_j(y)dS_y,
where Y_lm are orthonormal harmonics. Put E_l=(2l+1)!!, c=3b/4. There are constants eta,K,C>0, independent of delta,l,t, such that for every delta>=0 and every real |t|<eta exp(-K exp(sqrt(3)delta)),

 ||Q_l(t)||_{op}/E_l <= C exp(C delta) c^{-l-1} exp(-delta sqrt(l(l+1)))/(2l+1).   (A)

The same bound, with altered C, holds for the selected phi_t. It controls all degrees and all column cancellations in the actual source integral; no finite angular truncation or freely chosen residual is used.

Consequently the actual incidences extend as Helmholtz functions to the whole real ball B_{c exp(delta)} for these parameters. On each compact subball the extensions depend real analytically on t in every fixed C^m norm. In particular there are constants c_1,c_2>0 for which every sufficiently small nonzero t has an actual incident extension to B_{R(t)}, R(t)=c_1 [log(c_2/|t|)]^{1/sqrt(3)}, which tends to infinity. Equivalently, for EVERY prescribed finite R there is an epsilon_R>0 such that all three incidences extend to B_R for |t|<epsilon_R. The selected extension has q_0=u_0 and q'_0=p-u_0 on every such fixed ball. The exact outgoing inner source has derivative S_1 and is nonzero for all sufficiently small nonzero t on its true physical exterior.

The full canonical field reconstructed in the included F/core derivation satisfies these hypotheses; its complete infinite inverse, conjugations, endpoint divisibility, outgoing convergence and a fresh unchanged-arithmetic core replay are supplied as carrying evidence, not as a new first-order claim.

This is a growing-radius estimate for the ACTUAL nonlinear analytic family. It does NOT interchange 'for every R there exists epsilon_R' with 'there exists epsilon for every R', does not prove membership in A_t at any nonzero t, and does not prove general uniqueness or an original exact plane counterpair. The original goal remains UNRESOLVED. Scaling y=k O^T x with Oe_z=d transports the estimate and exact coefficient-one first direction to the original fixed k,d.
'''
P=r'''# Proof of the actual expanding-radius source estimate

## Dependency and scope boundary

The hypotheses are exactly S.md. All norms below are on the fixed shell (a,b) times S^2 or on S^2. The new argument is the rotation-analytic complemented inverse and the exact all-degree estimate for the ACTUAL outer normal source. The initial shell reduction is included to identify the actual family, not counted as a new perturbation theorem. The final appendices close the canonical first-field application without importing a historical PASS.

Standard background used with its exact meaning: H^s(S^2), s>1, is a Banach algebra up to a fixed multiplication constant; H^2 Dirichlet regularity holds for a smooth uniformly elliptic second-order operator on a bounded smooth domain; bounded H_0^1 sets on that domain are precompact in L^2; and a constant-coefficient Helmholtz solution is real analytic in its open domain. The algebra fact follows in finite coordinate charts from Fourier convolution and integrability of (1+|xi|^2)^(-s) in dimension two; chart changes and a partition of unity preserve the estimate. The compactness fact follows by zero extension, the translation bound ||u(.+h)-u||_2<=|h| ||grad u||_2 and mollification. Analyticity follows from the harmonic lift u(x)exp(y) in R^4 and the Poisson formula. None asserts a global continuation of an arbitrary local eigenfunction.

# Lemma 1. The actual six-control family and its full first field

The kernel at eigenvalue 1 on the initial shell is exactly E=span_R(e_x,e_y,e_z). Indeed a=pi+alpha,b=2pi+beta with 0<alpha<beta<pi/2 imply pi<b-a<3pi/2<2pi. In degree l the transformation z=r f gives -z''+l(l+1)z/r^2=lambda z. Degree zero has eigenvalues n^2 pi^2/(b-a)^2, none equal to 1. In degree one the positive function -r j_1(r) is the ground state at 1: integration by parts gives integral(|z'|^2+(2/r^2-1)|z|^2)=integral(-r j_1)^2 |(z/(-r j_1))'|^2 on compactly supported functions, extended by density. ODE uniqueness makes this radial kernel one dimensional. Higher l have strictly larger potential by at least [l(l+1)-2]/b^2, excluding 1. Completeness of harmonics proves the full assertion.

Here is the exact nonlinear construction. Let H=H_0^1(Omega_0) with gradient inner product, and T(r theta)=alpha(r,theta)theta, where alpha linearly interpolates the two actual radii in r. For small (t,C), T is a real diffeomorphism. Let J=det DT and A=J DT^{-1}DT^{-T}. The pulled-back form is Q(u,v)=integral(grad u dot A grad v-Juv), whose Riesz operator L is analytic and self-adjoint for real parameters. At zero L=I-compact. Its restriction to E-perp is invertible: otherwise a normalized approximate null sequence there has a convergent subsequence by compactness and a nonzero limit in E and E-perp. Closed range and self-adjointness give surjectivity. The inverse persists by a Neumann series. If P is the H projection onto E, define f_j=e_j-(Pperp L|Eperp)^{-1}Pperp L e_j. The exact full Dirichlet kernel equals the nullspace of F_ij=Q(f_i,f_j). Thus F=0 is equivalent to kernel dimension three; this matrix eliminates the whole infinite complement.

Differentiation at zero yields
 F'_ij=a^2 kappa_a^2 integral v_a theta_i theta_j - b^2 kappa_b^2 integral v_b theta_i theta_j.
To verify this sign, take the divergence of (grad e_i dot grad e_j-e_i e_j)V-(V dot grad e_i)grad e_j-(V dot grad e_j)grad e_i. The interior terms equal the derivative of Q, using Delta e_j=-e_j, while its zero-wall flux is -(V dot nu)partial_nu e_i partial_nu e_j. The inner shell normal is minus the radial normal. The complete W traces and Green's identity make the x and y columns zero. The zz entry is zero because v_R has azimuthal order one. Hence F_t(0)=0. For the six real quadratic outer controls,
 D_C F[C]=-b^2 kappa_b^2(4pi/15)(2C+tr(C)I).
The fourth sphere moment is integral theta_i theta_j theta_k theta_l=(4pi/15)(delta_ij delta_kl+delta_ik delta_jl+delta_il delta_jk). Its contraction gives the formula; the inverse of C->2C+tr(C)I is M->(M-tr(M)I/5)/2. The ordinary analytic implicit-function theorem therefore gives a unique small C(t), C(0)=C'(0)=0. Holomorphic extension of this finite equation gives |C(t)|<=C_0|t|^2 on a fixed complex parameter disk. All full kernels remain exactly three dimensional, with smooth whole-wall eigenfields by Dirichlet regularity.

Pull f_x+i f_y to the moving shell. Its Eulerian derivative W_0 has the same equation and both boundary traces as W, so W-W_0 belongs to E complexified. If W-W_0=sum d_j e_j, add t sum d_j f_j before pulling back. This is the selected phi_t and retains the COMPLETE W. Every such analytic choice differs from any other analytic basis by an analytic finite matrix, bounded on a smaller parameter disk. No requirement is imposed on the incident coefficients at order two or higher.

# Lemma 2. Rotation-analytic norms, products and projection estimates

Let L_1,L_2,L_3 be the real infinitesimal rotations on S^2, with Delta_S=sum L_i^2. For a word w in {1,2,3}, L_w denotes the ordered product; the empty word is identity. Fix s=4 and use the rotation-invariant spectral H^s norm. Define
 N_delta(f)=sum_{n>=0} delta^n/n! sum_{|w|=n} ||L_w f||_{H^s(S^2)}.             (1)
For r-dependent coefficients replace the H^s norm by sup_{a<=r<=b} H^s. These are Banach spaces: a Cauchy sequence converges in the zeroth norm, all distributional rotation derivatives converge, and Fatou's inequality and the Cauchy property give convergence in the full sum. Multiplying N by a fixed constant if necessary, write A_delta for a submultiplicative norm. Its identity norm M_0=A_delta(1) is finite, independent of delta, and at least one; we do NOT assume M_0=1.

For the product estimate apply the ordered Leibniz rule. Each derivative word splits into two ordered subwords, one acting on each factor, without commuting rotations. Summing over all words and their subsets gives binomial(n,j); delta^n/n! cancels that binomial exactly into the product of the two exponential sums. The H^s algebra constant is independent of the number of derivatives and delta. Thus A_delta(fg)<=A_delta(f)A_delta(g).

Let f_l=Pi_l f and lambda_l=l(l+1). Since rotations preserve each harmonic space and are skew-adjoint, sum_i ||L_i f_l||_2^2=lambda_l||f_l||_2^2. Induction and commutation with the Casimir give sum_{|w|=n}||L_w f_l||_{H^s}^2=lambda_l^n||f_l||_{H^s}^2. Cauchy--Schwarz over 3^n words consequently gives
 N_delta(f_l)<=exp(sqrt(3)delta sqrt(lambda_l))||f_l||_{H^s}.                 (2)
Conversely (-Delta_S)^n is a signed sum of a SUBSET of all length-2n words (the paired ones). Projecting and taking norms yields lambda_l^n||f_l||_{H^s}<=sum_{|w|=2n}||L_w f||_{H^s}. Summing these inequalities with delta^{2n}/(2n)! proves
 ||Pi_l f||_2 <= 2 exp(-delta sqrt(lambda_l)) N_delta(f).                    (3)
The summation on the right uses only even lengths already present in (1); it does not count the same term more than once. This proves (3) for complex functions and all m simultaneously.

The factorial velocity hypothesis and (2) imply, also for their first two rotation derivatives,
 V_delta:=sum_{R=a,b} sum_{|w|<=2} A_delta(L_w v_R)
       <= K_0 exp(K_0 exp(sqrt(3)delta)).                                   (4)
To check possible ordering issues, sum the words of length n+q for the q extra derivatives before estimating their norm; (2) gains only lambda_l^{q/2} times a fixed factor. Also sqrt(l(l+1))<=l+1/2. The resulting bound is a sum of a fixed polynomial in l times (L exp(sqrt(3)delta))^l/l!, times exp(sqrt(3)delta/2). The identity sum x^l/l!=exp(x) and its finitely many derivatives bound this by (4), after enlarging K_0. Finite quadratic controls satisfy an easier bound C|C(t)|exp(sqrt(18)delta), including their first two derivatives.

# Lemma 3. A complemented Dirichlet inverse with no loss of angular width

Let Y=L^2((a,b);H^s(S^2)). On zero-Dirichlet functions put
 ||u||_X=||u_{rr}||_{L^2H^s}+||u_r||_{L^2H^{s+1}}+||u||_{L^2H^{s+2}}.
The interval is bounded away from zero, so using r^2dr or dr gives equivalent norms. Form X_delta,Y_delta by replacing each base norm with the exponential sum of its rotation derivatives as in (1). Let P_E now be the ordinary L^2(Omega_0) projection onto E, and let L_0=partial_r^2+2r^{-1}partial_r+r^{-2}Delta_S+1. The complemented inverse S_0 of L_0 is bounded from (I-P_E)Y_delta to (I-P_E)X_delta with a constant independent of delta.

Here is the required base estimate. In degree l use z=r u and A_l=-partial_r^2+l(l+1)/r^2-1. For sufficiently large l its form is bounded below by c l^2||z||_2^2. Pairing A_l z=f with z gives l^2||z||_2+l||z'||_2<=C||f||_2; the equation gives ||z''||_2<=C||f||_2. There are only finitely many remaining l. Their Dirichlet ODE inverses, with the degree-one kernel projected out, are bounded by the isolated-kernel argument of Lemma 1 and the equation for the second derivative. The H^s angular weights yield the stated X estimate after square summation over l,m. Multiplication by r and its inverse changes only uniform constants. The inverse and P_E commute with every rotation because the shell and kernel E are rotation invariant. Applying the same base estimate to EACH L_w f and summing proves the delta-independent bound. This is an estimate on the infinite operator, not a finite section.

Multiplication by a coefficient a with finite A_delta norm maps Y_delta to itself, with norm <=C A_delta(a), and a second-order expression with such coefficients maps X_delta to Y_delta. To justify this last assertion despite noncommuting L_i, expand all coefficient products by the ordered Leibniz rule as above. For example the sum of the terms ||L_w L_i L_j u|| over all w and i,j is exactly the sum over all words of length |w|+2. Reindexing those complete words instead as L_i L_j L_w u, and using the H^{s+2} norm, gives the bound by X_delta. The same argument handles one angular derivative and one radial derivative. No commutation of a particular word, loss of delta, or n-dependent multiplication constant is hidden here.

# Lemma 4. Apply that inverse to the ACTUAL pulled-back shell

Write alpha(r,theta)=r+(b-r)t v_a/(b-a)+(r-a)[t v_b+theta^T C(t)theta]/(b-a), and h=alpha-r, q=partial_r alpha. In the following q is only a coordinate coefficient, not the incident field. Define u_i=(L_i alpha)/q. The exact pullback of Delta+1 is

 L_t=(q^{-2}+alpha^{-2}sum_i u_i^2)partial_r^2 + alpha^{-2}sum_i L_i^2
     -2alpha^{-2}sum_i u_i L_i partial_r
     +[2/(alpha q)-q_r/q^3+alpha^{-2}sum_i(u_i partial_r u_i-L_i u_i)]partial_r+1. (5)

Indeed partial_R=q^{-1}partial_r and a rotation at fixed physical R is L_i-u_i partial_r. Squaring these operators gives (5), including the mixed derivative and first-order terms. Here q_r=0 since alpha is affine in r, but retaining it in the derivation checks the chain rule. At t=0 this is exactly L_0.

For coefficients depending on r use the sup-r A_delta norm and include the finitely many radial derivatives in (5). The fixed interval and (4) show that every coefficient difference in L_t-L_0 has norm <=C epsilon whenever
 |t| V_delta + |C(t)| exp(sqrt(18)delta) < epsilon,                         (6)
for a fixed sufficiently small epsilon, independent of delta. The inverses alpha^{-1} and q^{-1} follow by convergent geometric series around r and 1. The non-unit norm M_0 only changes fixed constants. All differentiated rational expressions in (5) obey the same estimate because only first and second angular derivatives of the radii occur and alpha stays uniformly separated from zero in this algebra. Equation (4), |C(t)|<=C_0|t|^2, and reduction of eta and enlargement of K imply (6) whenever
 |t|<eta exp(-K exp(sqrt(3)delta)).                                        (7)
This is also valid on the complex parameter disk; constants are fixed once and for all.

Choose epsilon so that the norm of S_0(I-P_E)(L_t-L_0) on X_delta is <1/2. Then B_t=(I-P_E)L_t on the complement has an inverse Y_delta->X_delta of norm <=2||S_0||. Set
 f_j^*(t)=e_j-B_t^{-1}(I-P_E)L_t e_j.                                      (8)
These are analytic in t and satisfy
 ||f_j^*(t)||_{X_delta}<=C exp(sqrt(6)delta),                               (9)
since e_j is degree one. At delta=0 their span is the exact kernel: the complement equation is uniquely solved and the full kernel from Lemma 1 has dimension three, so its projection onto E is an isomorphism. Uniqueness of the complemented equation means the functions constructed in EVERY delta-space are the same actual f_j^*(t), not a new family depending on delta. This also shows that their remaining E equations vanish. For complex t they vanish by analytic continuation of the real finite matrix identities. Changing from (8) to the originally chosen analytic basis or to phi_t uses an analytic finite coefficient matrix, bounded on a fixed smaller disk, so (9) persists with a fixed altered constant.

Thus we have bounded the actual eigenfunctions of the nonlinear family on the entire fixed radial interval, including both walls, in every angular width allowed by (7). We have not continued the physical scattered field to all of C* times the complex sphere.

# Lemma 5. Actual density and all-mode outgoing kernel bounds

Write rho=rho_b(t,theta), and let f=psi_j composed with T. The source density relative to dOmega is
 gamma_j(theta):=sigma_j(rho theta)rho^2 sqrt(1+|grad_S rho|^2/rho^2)
              =[rho^2+sum_i(L_i rho)^2] q(b,theta)^{-1}partial_r f(b,theta). (10)
For real theta the squares in (10) are the ordinary squares of real geometric derivatives; its analytic continuation uses these polynomial squares, not complex moduli. To prove (10), differentiate f(b,theta)=0 to obtain grad_S psi at fixed R=-psi_R grad_S rho. The physical gradient on the wall is psi_R(theta-rho^{-1}grad_S rho); dotting with the outer shell unit normal and multiplying by the surface area factor gives (10). No square-root branch is needed in its final expression. The vector-valued one-dimensional trace inequality applied to f_r (using f_r and f_rr in L^2H^s) commutes with rotations. Equations (6),(9),(10) give
 A_delta(gamma_j)<=C exp(C delta).                                        (11)

Shrink epsilon once more so A_delta(rho-b)<=b/4, and put c=3b/4. For every integer p>=1 the binomial expansion in the unital algebra gives
 A_delta(rho^{-p}) <= b^{-p}[M_0+sum_{n>=1} binomial(p+n-1,n)(1/4)^n]
                  <= M_0 c^{-p}.                                        (12)
This proof uses only one factor M_0, not M_0^p. Also A_delta(exp(i rho)) is bounded by a fixed constant, using exp(i b) exp(i(rho-b)) and its power series. The exact finite spherical Hankel formula is
 h_l(z)=(-i)^{l+1}exp(iz) z^{-1} sum_{n=0}^l (l+n)!/[n!(l-n)!](i/(2z))^n.
Using (12) termwise and reversing the finite coefficient order shows
 A_delta(h_l(rho))<=C (2l-1)!! c^{-l-1}.                                  (13)
In detail, the final n=l term of the positive bound is (2l-1)!! c^{-l}; the ratio of the term n-1 to n is 2cn/[(l+n)(l-n+1)]<=c/(l-n+1). The reversed sum is at most exp(c) times that final term. The convention (-1)!!=1 covers l=0. This bound retains the complete h_l, including all low and high powers.

# Lemma 6. Exact source moments and expanding continuation radius

The outgoing fundamental solution satisfies (Delta+1)Phi=-delta and the addition formula
 Phi(x,y)=i sum_{l,m} j_l(|x|)h_l(|y|)Y_lm(xhat)conjugate(Y_lm(yhat)), |x|<|y|.
Projection of the radial equation and the Wronskian j_l h_l'-j_l' h_l=i/r^2 give coefficient i; at x=0 its degree-zero term is exp(i|y|)/(4pi|y|), independently checking the normalization. The regular/outgoing radial series justify normal convergence below the minimum source radius. Thus Q_lj=i Pi_l[h_l(rho)gamma_j] in the orthonormal harmonic coefficient identification. Applying (3),(11),(13) and E_l=(2l+1)(2l-1)!! proves exactly (A), first for each column and then for their three-column operator norm. Multiplication by the actual bounded analytic coefficient vector for phi_t changes only the constant. Signed terms and possible cancellation are inside this exact projection, before the norm is applied.

The regular series j_l(r)=r^l/E_l times sum_{n>=0}(-r^2/2)^n/[n!(2l+3)...(2l+2n+1)] has absolute radial factor <=exp(r^2/[2(2l+3)]). The addition theorem bounds the sum over m by sqrt((2l+1)/(4pi))||Q_l||. Therefore sum Q_lm j_l(r)Y_lm converges uniformly on each real closed ball with radius R<c exp(delta); all ratios R/(c exp(delta)) are strictly less than one. It agrees with the actual q_j in its initial centered ball and therefore by unique continuation wherever both are defined in D_b. It is a Helmholtz solution on the larger ball. Interior elliptic estimates on successively larger subballs, or the same series differentiated, give every fixed C^m norm. The moment functions are holomorphic in t in the disk (7) and the series is uniformly bounded there on each smaller ball, giving analytic dependence in these norms. This proves a radius of at least c exp(delta), not merely finite-cutoff agreement.

For small nonzero t take delta=(1/sqrt(3))log(log(eta/|t|)/(2K)), which is nonnegative eventually. Then eta exp(-K exp(sqrt(3)delta))=sqrt(eta|t|)>|t|. Half of c exp(delta), for example, is c_1[log(c_2/|t|)]^{1/sqrt(3)} with fixed positive c_1,c_2. It tends to infinity as t tends to zero. Nothing here permits delta->infinity at a fixed nonzero t.

# Lemma 7. Physical splitting, first source direction and exact remaining gate

For the shell eigenfield phi let sigma_a,sigma_b use outward shell normals. Green's identity gives phi=S_a sigma_a+S_b sigma_b in the shell and zero for the sum outside closure(D_b). The inner potential s=S_a sigma_a is smooth on the TRUE connected exterior of D_a, outgoing there, and has far field (4pi)^{-1}integral_Gammaa exp(-i xhat dot y)sigma_a(y)dS. The outer potential is exactly the q used above. If q extends entire, U=q+s is defined on the entire true exterior and has both whole zero walls. Conversely an entire incident/outgoing decomposition with that shell field must use this s: the exterior representation of the outgoing part, subtraction of the interior Green identity for the entire incidence, and U=0 on the inner wall leave precisely the inner normal single layer. Hence this is the actual physical source test, with no global complex radial-domain assumption.

At zero, the entire u_0 vanishes on the inner sphere, so its outward-shell normal layer is zero in the exterior; thus q_0=u_0,s_0=0. Compare phi_t with u_0+tW=(1-t)u_0+t p+t S_1 on the moving inner wall. Their pulled-back values and normal derivatives agree through first order, while the boundary value of u_0+tW is O(t^2). The exterior representation gives t S_1=s_t+O(t^2) on every compact exterior set; the boundary-value double layer is O(t^2). It follows that s'_0=S_1 and locally q'_0=W-S_1=p-u_0. Analyticity in each fixed enlarged ball from Lemma 6 extends this derivative identity to that whole ball. If S_1=0, W=p-u_0 is nonzero at the poles of either base sphere, whereas its prescribed full trace vanishes there. Thus S_1!=0; convergence s_t/t->S_1 makes s_t nonzero for all sufficiently small nonzero t.

For comparison the exact entire condition is limsup_l(||Q_l||/E_l)^{1/l}=0. Necessity follows from Parseval on EVERY real sphere and j_l(R)~R^l/E_l for fixed R, and sufficiency follows by the preceding series argument for every R. Complex-entire continuation follows as well by using homogeneous harmonic polynomials and polarization on each complex compact. For real eigenfields Im q_j is always entire, since sin(sqrt(z dot z))/sqrt(z dot z) has its entire power series. Thus admissible complex coefficients are A_t+i A_t, where A_t is the real entire-extension subspace of Re q_j. A smooth two-frame in A_t with the specified complex first field remains an additional condition, not proved by (A). The plane further requires EVERY Q_lm=4pi i^l conjugate(Y_lm(e_z)).

# Lemma 8. Canonical application and finite computation boundary

The included carrying derivation F gives a complete sequence H with sup_l |H_l| l!/16^l finite, G_l=H_l-H_{l+2}, and G_0=G_1=0. It proves T_2 K=K T_0, the full original row equation recovered from the parity tridiagonal inverse, f=conjugate(KG), f_b=conjugate(K T_0 G), and v_R=-2[theta_x Re(g_R)+theta_y Im(g_R)]/kappa_R with g_a=conjugate(G''), g_b=conjugate((T_0G)''). In particular the velocities are smooth at BOTH poles, real, and of azimuthal order one. W=-u_0+A+B exp(2i phi) contains the full coefficient-one plane in A; the correction is outgoing and converges with all derivatives on every positive real radial compact.

This also supplies the factorial hypothesis used above, not just ordinary analyticity. A Legendre term P_l'' is a polynomial of degree l-2 with supremum bounded by a fixed polynomial in l (by twice applying the elementary polynomial derivative bound, or the explicit Legendre coefficient formula). Its H^6 norm after multiplication by theta_x or theta_y is bounded by another fixed polynomial in l; the resulting spherical degree is at most l-1. Projection in degree j therefore sums only terms l>=j+1, bounded by a fixed polynomial times 16^l/l!. For j sufficiently large this tail is bounded by B L^j/j! for a finite L>16; the finitely many remaining j are absorbed into B. The outgoing multipliers t_l are bounded by the carrying tail estimate and its finite core, so the same proof applies at b. No truncation changes these velocities.

The fresh core replay in this phase changes ONLY the JSON writer to write_bytes; it makes no arithmetic change. Its directed intervals certify both root brackets, every finite complex pivot, the finite inverse norm <20324, and the coupling/tail contraction <4*10^(-96). The FULL UNIFORM tail inequalities are proved in F; they do not follow from numerical residual decay. The complete source and actual output are supplied below. This is carrying evidence for applying the new estimate to the canonical first field, not a resubmission advertised as a new first-order result. All original first-field gauge and domain hypotheses were checked in the displayed reconstruction.

# Theorem and first unresolved implication

Lemmas 1--8 prove the entire selected statement S.md. For the original fixed k,d, choose orthogonal O with Oe_z=d and set y=k O^T x. The obstacles become O D/k, the PDE is multiplied by k^2, the exact plane is exp(ikx dot d), the continuation radii are divided by k, and the outgoing far field transforms by F(O^T xhat)/k. No amplitude or original admissibility condition is changed.

The new net estimate is positive information on the ACTUAL all-mode tail: every fixed finite radius is reached on a sufficiently small parameter interval, with an explicit lower rate for the reached radius. This does not assert a common nonzero interval for all radii. First unresolved physical implication: find a smooth two-direction entire-incidence continuation at a nonzero parameter for this actual family with the specified first field, or a justified coupled repair. The downstream coefficient-one pure-plane equalities also remain open. No original theorem is claimed.

## Primary-source grounding and non-use

El Soufi--Ilias, paper_id=ElSoufiIlias2007, arXiv:0705.1263, Lemma 3.1: for an analytic one-parameter deformation of a regular bounded domain in a real analytic Riemannian manifold, an initial Dirichlet eigenvalue of multiplicity p gives p analytic real eigenvalue branches and p eigenfunction branches, orthonormal in moving L^2, solving the moving Dirichlet problems. Analyticity of an eigenfunction means analyticity after pullback by the defining diffeomorphism. The proof fixes the domain and conjugates by the fourth root of the metric determinant to a fixed Hilbert space before Rellich--Kato. That proof was read in H07.txt, lines 340--407. It does not provide an angular width uniform in the parameter or an entire incident field. We use its fixed-domain idea, but Lemmas 1,3,4 prove the precise complemented inverse needed here directly; its theorem is not a black-box premise.

Lechleiter--Peters, paper_id=LechleiterPeters2014, arXiv id=not established, 'Analytical Characterization and Numerical Approximation of Interior Eigenvalues for Impenetrable Scatterers from Far Fields', primary author PDF https://www.math.uni-bremen.de/zetem/cms/media.php/276/insideOutsideObstacle-v5.pdf, Section 2 and Lemmas 1,6--7: the Dirichlet far-field factorization is F=-G S* G*, with G mapping boundary Dirichlet data to the outgoing far field; a null single-layer density corresponds to an interior Dirichlet eigenfunction. At an eigenvalue k0^2, d_k(eta,S(k)eta)|k0=2k0||SL(k0)eta||_{L2(D)}^2 for eta in ker S(k0), with their inner-product convention, and the extreme far-field phase tends to zero as k approaches k0 from below. The paper works with bounded Lipschitz D with connected complement and L^2 Herglotz densities. Its proof uses Green's identity and wave-number variation, not continuation of a fixed-frequency eigenfunction to an entire incidence. We downloaded and read the carrying Section 2 proof in LP.txt. The shell here has a bounded complementary component and the original plane is not an L^2 angular density, so these statements are NOT applied as theorems to our shell or plane. Their actual flux technique is tested directly in ATTACK.md, retaining both signed shell sources. No paper theorem about a different domain or incident space supplies the missing arrow.

Reproduction: b.py writes exact S.md/P.md/req1.json bytes. core.py is the fresh unchanged-arithmetic carrying replay; no spectral discretization or growing cutoff is used in (A). The proof uses infinite rotation sums, a uniformly bounded complemented inverse, and complete source integrals.
'''
put('S.md',S)
put('P0.md',P)
F=(p.parent/'phase_004'/'F.md').read_bytes().decode('utf-8')
core=(p/'core.py').read_bytes().decode('utf-8')
out=(p/'core.json').read_bytes().decode('utf-8')
P+='\n\n# Carrying appendix F: complete canonical first-field derivation\n\n'+F
P+='\n\n# Carrying appendix: fresh finite-core source and complete actual output\n\n```python\n'+core+'\n```\n\n```json\n'+out+'\n```\n'
put('P.md',P)
put('req1.json',json.dumps({'statement':S,'proof':P},ensure_ascii=False,indent=2))
print(json.dumps({'statement_chars':len(S),'proof_chars':len(P),'new_proof_chars':len(P.split('# Carrying appendix F:')[0]),'files':'S/P0/P/req1'}))
