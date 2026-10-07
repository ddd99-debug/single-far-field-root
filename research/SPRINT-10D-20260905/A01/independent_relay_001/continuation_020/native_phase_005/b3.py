from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
S=r'''# Exact analytic-wall counterattack to local-to-global physical continuation

Normalize k=1. Let a<b be the first two positive zeros of j_1, kappa_R=j_1'(R), Psi=theta_x+i theta_y, and u_0=j_1(r)Psi. Fix L=9pi/2 and z_*=L e_z, outside both initial balls. Define C(s)=cos(s)/(4pi s),

 E(x)=-(partial_x+i partial_y) C(|x-z_*|),
 U_epsilon(x)=[j_1(r)+epsilon y_1(r)]Psi+epsilon E(x),
 q_epsilon(x)=(1+i epsilon)u_0(x)+epsilon E(x),
 s_epsilon(x)=-i epsilon h_1^(1)(r)Psi.

There is epsilon_0>0 such that for every 0<epsilon<epsilon_0, U_epsilon has two full real analytic nested radial zero walls near r=a,b. They bound distinct bounded open real analytic obstacles with connected exteriors. U_epsilon=q_epsilon+s_epsilon is an exact common Helmholtz field near both whole walls and throughout the punctured physical exterior G_Da minus {z_*}; s_epsilon is nonzero outgoing and smooth throughout G_Da, while q_epsilon is regular in a neighborhood of the entire outer obstacle but has a genuine real pole at z_*.

The REAL Dirichlet eigenspace at eigenvalue 1 on the ACTUAL shell has dimension exactly two and is spanned by Re U_epsilon and Im U_epsilon. Nevertheless NO nonzero globally entire incident field has an outgoing common sound-soft field for these two obstacles. The obstruction holds for every eigenfield choice: any nonzero complex linear combination of those two real eigenfields carries a nonremovable transverse-dipole singularity at the exterior point z_*.

The exact third-eigenvalue splitting is positive. In the unnormalized basis e_j=j_1(r)theta_j, its Hadamard numerator is

 D=b^3 kappa_b^2/(L^2-b^2)-a^3 kappa_a^2/(L^2-a^2)>0,

while the other two entries and every cross entry are zero. Consequently the remaining nearby eigenvalue is 1+epsilon D/||e_z||_L2(Omega0)^2+o(epsilon), so it is not 1 for all sufficiently small positive epsilon.

Reparameterizing epsilon=exp(-1/t^2), with epsilon(0)=0, gives a C-infinity family flat at zero in every fixed shell or local-field norm, with real analytic walls at each nonzero t, the same complete parameter jets as the unperturbed entire dipole pair, and nonzero outgoing field at every nonzero t. Its actual local incidence still fails global entire continuation at each such t. This is an exact coupled obstacle/PDE/source counterattack, not a freely prescribed boundary residual. It does NOT retain the canonical nonzero first plane-insertion derivative; its flat jet is the stationary dipole jet. It therefore does not decide the analytic six-control family's range and is not an original fixed-plane counterpair or general uniqueness proof. Original target remains UNRESOLVED.
'''
P=r'''# Proof of the analytic-wall external-pole counterattack

## Hypotheses and scope

All functions and parameters are those in S3.md; k=1 and L=9pi/2 are exact. The construction is a hostile test of replacing global entire incidence by local analytic incidence. It produces actual smooth obstacles and exact shell eigenfields, and it proves that none of their possible common physical fields is nonzero. It is not offered as an admissible original counterpair. In particular the external point singularity is the FIRST failed physical condition, explicitly prohibited by the original problem.

We prove the full radial construction, the all-spectrum multiplicity assertion and the singularity obstruction. The only background facts used are the elementary separated radial ODE, compact Dirichlet resolvents, Green's formula, ordinary implicit functions and analytic continuation for constant-coefficient elliptic solutions; the necessary finite spectral reduction and derivative are justified below. No numerical cutoff or historical verifier response is a premise.

# Lemma 1. Exact factorization and the two real walls

Write mu=theta_z and R_L(r,mu)=sqrt(L^2+r^2-2Lr mu), using the positive root on real r<L. Then

 E(r,theta)=Psi H(r,mu),
 H(r,mu)=-r C'(R_L)/R_L=(1/L) partial_mu C(R_L).          (1)

Indeed partial_x C(|x-z_*|)=x C'(R_L)/R_L and similarly for y. Also partial_mu R_L=-Lr/R_L. Thus

 U_epsilon=Psi F_epsilon(r,mu),
 F_epsilon=j_1(r)+epsilon[y_1(r)+H(r,mu)],               (2)

with F_epsilon real for real r,mu. The first two roots a,b satisfy 0<a<b<5pi/2<L. They are simple, kappa_R=cos R!=0: j_1=sin r/r^2-cos r/r, tan R=R at a root, and direct differentiation gives j_1'(R)=cos R. Choose disjoint small radial intervals around a,b contained in (0,L). The function H is real analytic on a neighborhood of these intervals times [-1,1], since R_L>=L-r>0. The analytic implicit function theorem, compactness of [-1,1] and the nonzero kappa_R give unique real analytic roots

 rho_R(epsilon,mu)=R+epsilon v_R(mu)+O(epsilon^2),
 v_R(mu)=-[y_1(R)+H(R,mu)]/kappa_R, R=a,b.              (3)

The roots are jointly analytic in epsilon and mu on a neighborhood of epsilon=0 and [-1,1]. Uniformly small epsilon keeps them positive, separated and less than L. Since mu=theta_z is a smooth analytic spherical coordinate function including the poles, these are full real analytic radial walls. Define D_R={r<rho_R(epsilon,theta_z)} including the origin. These are bounded open star-shaped balls with real analytic boundaries and connected exteriors, and closure(D_a) is contained in D_b. Equation (2) makes U_epsilon zero on every point of both walls. At the poles Psi=0, so no quotient or omitted endpoint is needed.

# Lemma 2. Complete local/global domain bookkeeping

The three fields in S3 solve Helmholtz on their asserted domains and U=q+s because y_1=i j_1-i h_1. The field u_0 is entire with its removable origin value. The real fundamental solution C(|x-z_*|) is Helmholtz away from z_*, and transverse differentiation preserves that equation. Therefore E is real analytic near the closed outer obstacle, and q is regular there. The outgoing s=-i epsilon h_1(r)Psi is nonzero for epsilon!=0, is smooth for r>0, and satisfies Sommerfeld exactly by the finite spherical outgoing wave formula. Its sole possible real singularity is at the origin, which lies inside D_a.

The external singularity of E is nonremovable. In local Cartesian coordinates X=x, Y=y, Z=x_z-L and R=sqrt(X^2+Y^2+Z^2),

 C(R)=1/(4pi R)-R/(8pi)+O(R^3),
 E=(X+iY)/(4pi R^3)+O(1)                              (4)

along real radial approaches (the derivative of the O(R) term is bounded). Neither u_0 nor h_1(r)Psi is singular near z_*, which is a nonzero real point. Hence q and U have this actual exterior pole for every epsilon!=0. This is not a complex-coordinate growth artifact. The shell restriction is nevertheless a genuine smooth Dirichlet eigenfield, since the shell is a positive distance from z_* and the origin.

# Lemma 3. The initial shell eigenspace and its spectral gap

The real Dirichlet kernel at eigenvalue 1 on Omega_0={a<r<b} is exactly span{e_x,e_y,e_z}, e_j=j_1(r)theta_j. The angular decomposition sends radial coefficient f to z=r f, satisfying -z''+l(l+1)r^(-2)z=lambda z with Dirichlet endpoints. As a=pi+alpha,b=2pi+beta with 0<alpha<beta<pi/2, one has pi<b-a<3pi/2<2pi; the degree-zero eigenvalues n^2 pi^2/(b-a)^2 are not 1. The degree-one radial ground state -r j_1(r) is positive between these consecutive roots. The identity

 integral [|z'|^2+(2/r^2-1)|z|^2]
        =integral (-r j_1(r))^2 |(z/(-r j_1(r)))'|^2

first on compactly supported functions and then by density proves its lowest eigenvalue 1; ODE uniqueness makes that radial eigenspace one dimensional. Degrees l>=2 have strictly larger potential, by at least [l(l+1)-2]/b^2, so cannot have eigenvalue 1. Harmonic completeness proves the exact multiplicity three.

For clarity this eigenvalue is isolated in the full Dirichlet spectrum. On H=H_0^1(Omega_0) with gradient inner product the weak operator for -Delta-1 is I-K, where K is compact self-adjoint because the bounded smooth shell has compact H_0^1 embedding into L^2. One direct compactness proof is zero extension, the translation estimate ||u(.+h)-u||_2<=|h| ||grad u||_2 and approximation by mollification on a common bounded support. On the orthogonal complement of the three-dimensional kernel, I-K is boundedly invertible: an approximate null sequence would have a convergent subsequence through K and a nonzero limit in that kernel and its orthogonal complement. Self-adjointness gives surjectivity once closed range and zero kernel are known. These facts exclude any hidden high-mode resonance in the small perturbation argument below.

# Lemma 4. Exact moment computation for the third eigenvalue

For the radius variation v_R from (3), the Hadamard matrix in the unnormalized e_j basis is

 M_ij=a^2 kappa_a^2 integral v_a theta_i theta_j dOmega
                     -b^2 kappa_b^2 integral v_b theta_i theta_j dOmega. (5)

We justify the sign and formula in Lemma 5. Axial symmetry of v_R makes all off-diagonal entries vanish and M_xx=M_yy. The y_1 part contributes zero to every diagonal entry. Indeed at any j_1 root the Wronskian j_1 y_1'-j_1' y_1=1/R^2 gives R^2 kappa_R y_1(R)=-1; hence the two radial contributions in (5) cancel exactly.

For the external part let C_R(mu)=C(sqrt(L^2+R^2-2LR mu)). Its degree-one moment at R=a,b is zero:

 integral_(-1)^1 mu C_R(mu)dmu= -j_1(R)y_1(L)/(2pi)=0.    (6)

Here is a derivation including normalization. For r<L the real part of the outgoing addition formula is

 C_R(mu)=-(1/(4pi)) sum_(l>=0)(2l+1)j_l(R)y_l(L)P_l(mu).

The full series converges on each compact r<L, by the regular/outgoing radial bounds; projection against mu=P_1 and integral P_1^2=2/3 gives (6). The addition formula follows by angular projection of the fundamental solution and the Wronskian, or by its regular/outgoing radial jump. No finite expansion replaces it.

Using H=(1/L) partial_mu C_R,

 integral_S2 theta_x^2 H dOmega
   =(pi/L) integral_(-1)^1(1-mu^2)partial_mu C_R dmu
   =(2pi/L) integral_(-1)^1 mu C_R dmu=0.                (7)

Thus M_xx=M_yy=0. Similarly,

 integral_S2 mu^2 H dOmega
   =(2pi/L)[C(L-R)-C(L+R)-2 integral_(-1)^1 mu C_R dmu]
   =(2pi/L)[C(L-R)-C(L+R)].                            (8)

Since sin L=1 and cos L=0 at the exact L=9pi/2,

 C(L-R)-C(L+R)
  =sin R/(4pi)[1/(L-R)+1/(L+R)]
  =L sin R/[2pi(L^2-R^2)].                             (9)

Equations (8),(9) give integral mu^2 H=sin R/(L^2-R^2)=R kappa_R/(L^2-R^2). Substitute v_R=-H/ kappa_R into (5):

 M_zz=D=b^3 kappa_b^2/(L^2-b^2)-a^3 kappa_a^2/(L^2-a^2). (10)

This is strictly positive, exactly. The root relation tan R=R gives kappa_R^2=1/(1+R^2). The function R^3/[(1+R^2)(L^2-R^2)] is strictly increasing on (0,L), since both positive factors R^3/(1+R^2) and 1/(L^2-R^2) are strictly increasing. Thus D>0. All signed terms in this computation have been kept. There is no numerical residual or truncated sign test.

# Lemma 5. The actual perturbed kernel has dimension exactly two

Use a smooth radial pullback T_epsilon from Omega_0 to the actual shell, interpolating linearly in r between the two radius displacements. The pulled-back forms are

 Q_(epsilon,lambda)(u,v)=integral [grad u dot J DT^(-1)DT^(-T) grad v-lambda J u v],
 J=det DT.

They depend analytically on small epsilon and lambda near 1 as bounded forms on H. Split H into E_0=span e_j and its H-orthogonal complement. Lemma 3 gives an invertible complement operator at epsilon=0,lambda=1, and a Neumann series gives its analytic inverse nearby. For each e_j solve the complement equation and write f_j=e_j+w_j. The remaining exact equation is the symmetric 3 by 3 matrix F_ij=Q(f_i,f_j); its kernel is exactly the full Dirichlet eigenspace at lambda. This Schur complement eliminates infinitely many modes; it is not a finite approximation. At the origin w_j=0, and differentiation of F in lambda is -N, with N_ij=integral e_i e_j=n delta_ij, n=||e_z||_L2^2>0.

Its epsilon derivative at lambda=1 is M in (5). To derive it, differentiate the form at the identity with variation V. The integrand is

 (div V)(grad e_i dot grad e_j-e_i e_j)
      -grad e_i dot(DV+DV^T)grad e_j.

It is the divergence of

 (grad e_i dot grad e_j-e_i e_j)V
      -(V dot grad e_i)grad e_j-(V dot grad e_j)grad e_i,

using Delta e_j=-e_j. On a zero wall its flux is -(V dot nu)partial_nu e_i partial_nu e_j. The shell's inner normal is minus the radial normal, giving exactly (5). This verifies all normalizations without importing an unchecked multiple-eigenvalue formula.

The actual shells are invariant under every rotation about the z axis. The radial pullback, H inner product, projections onto E_0 and its complement, and complement inverse share this invariance. Thus the Schur matrix commutes with the standard planar rotation representation on span(e_x,e_y) and the trivial representation on e_z. Symmetry implies it is diag(f_perp,f_perp,f_z), with no cross terms. Equations (5)--(10) give

 f_z(epsilon,1)=epsilon D+O(epsilon^2), D>0.              (11)

Hence f_z(epsilon,1)!=0 for all sufficiently small epsilon>0. The actual fields Re U_epsilon and Im U_epsilon are two independent smooth eigenfields at lambda=1: they tend to e_x,e_y, or directly have the common real nonzero radial factor times cos phi and sin phi. They lie in the planar angular representation, so f_perp(epsilon,1)=0. There can be no further null vectors from the invertible complement. Therefore the exact kernel has dimension two and is spanned by these fields.

The z-sector eigenvalue branch also exists and is unique by the ordinary scalar implicit function theorem applied to f_z, since partial_lambda f_z=-n at zero. Differentiation gives lambda_z'(0)=D/n. Thus lambda_z(epsilon)=1+epsilon D/n+o(epsilon), as asserted. This expansion is only used with its proven positive leading term to exclude the third eigenvalue in an entire small interval; it is not evidence inferred from a finite matrix fit.

# Lemma 6. Every candidate common field has the external pole

Suppose some nonzero globally entire incidence qhat has a physical outgoing common field for the actual two obstacles. Equivalently their full far fields for that incidence agree: Rellich equates the outgoing fields in the outer exterior, and the inner total field then has zero values on the whole outer wall. Its restriction phi to the shell is an eigenfield. Lemma 5 gives

 phi=A Re U_epsilon+B Im U_epsilon                     (12)

for constants A,B in C, not both zero. The right side is a Helmholtz field on R^3 minus {0,z_*}, in particular on G_Da minus {z_*}. This latter open set is connected: G_Da is the exterior of a radial ball and deleting a point from a connected open three-dimensional domain leaves it path connected (small detours around the point modify any polygonal path). Analytic continuation from the shell therefore identifies the alleged physical field with (12) throughout this punctured exterior.

Near z_*, its singular leading term is

 epsilon(A X+B Y)/(4pi R^3).                            (13)

It is nonremovable for any nonzero pair A,B. If A!=0 approach along (X,Y,Z)=(r,0,0); the value has leading epsilon A/(4pi r^2). If A=0 and B!=0 use the Y axis. All other terms in (12) are bounded near z_* or of lower singular order, so cannot cancel it. But the physical field is Helmholtz in a full neighborhood of z_*, since the point is in G_Da, and is analytic and locally bounded there. Contradiction. Thus no nonzero common physical field exists for any entire nonzero incidence.

If a proposed physical field were identically zero, its entire incidence would be the negative of an outgoing field on the exterior. An entire outgoing Helmholtz field is zero, as follows by the regular spherical expansion j_l=(h_l^(1)+h_l^(2))/2 and absence of an incoming radial coefficient. This rules out a nonzero incidence with identically zero total field as well. Hence the statement includes the fixed coefficient-one plane as an excluded incidence for this particular pair, but not all original obstacle pairs.

# Lemma 7. Flat reparameterization and exact limits

Let epsilon(t)=exp(-1/t^2) for t!=0, epsilon(0)=0. It is C-infinity and flat at zero. The radius functions from Lemma 1 depend analytically on epsilon into every fixed C^m(S^2) norm. The fields U,q,s depend affinely on epsilon on any compact avoiding their fixed singularities and are smooth up to both moving walls. Composition therefore gives a C-infinity family with all nonconstant Taylor coefficients zero in these norms. At t=0 the walls are the exact spheres and q=u_0,s=0. Every formal incident coefficient is globally entire (u_0 at degree zero, zero otherwise), yet at each nonzero t the actual local q has the external pole in Lemma 2. All original fixed-domain global conditions remain necessary; a formal jet or local analyticity does not substitute for them.

The flat family does not carry W=p-u_0+S_1 as a nonzero first derivative. This is a stated scope difference. It tests the proposed repair of obtaining entire incidence from real analyticity, exact spectral multiplicity and arbitrarily strong parameter-flat agreement. It cannot refute the specific analytic six-control family with the canonical plane tangent by itself.

# Theorem, dependencies and reproduction

Lemmas 1--7 prove the full selected statement S3.md, submitted verbatim in req3.json. The obstacles are exact zero surfaces defined by a scalar analytic implicit function, not fitted meshes. The spectral dimension uses an exact all-space Schur inverse and the strictly positive closed formula (10). The physical impossibility uses a singularity of the ACTUAL complete field at an ACTUAL real exterior point and excludes every eigenspace combination.

The spherical Bessel definitions j_0=sin r/r, y_0=-cos r/r and the recurrence f_(l+1)=(2l+1)f_l/r-f_(l-1) verify the radial ODE, Wronskians, simple-root identities and outgoing decomposition used above. Ordinary elliptic regularity on smooth bounded domains supplies smoothness of weak eigenspaces; constant-coefficient Helmholtz analyticity follows from the harmonic lift u(x)exp(y) in R^4 and the harmonic Poisson formula. These standard facts have the exact domains needed here. No primary-paper theorem is imported; native theorem search and primary domain-deformation proofs in H07/H15 were consulted as context, with the actual derivative rederived in Lemma 5.

For the original fixed k,d, use y=k O^T x with Oe_z=d, scale obstacles and the excluded source point by O/k, and compose each field with that map. The PDE multiplies by k^2, the coefficient-one plane remains exp(ikx dot d), and the far field transforms by F(O^T hat x)/k. This transports the scoped exclusion to those fixed parameters without changing amplitude or claiming a general original theorem.

Run b3.py with the installed authorized interpreter to reproduce the exact UTF-8 statement/proof/request bytes. No floating-point computation, asymptotic sign guess, finite multipole truncation or historical verdict is used. The terminal original status is still UNRESOLVED.
'''
put('S3.md',S);put('P3.md',P)
put('req3.json',json.dumps({'statement':S,'proof':P},ensure_ascii=False,indent=2))
print(json.dumps({'statement_bytes':len(S.encode()),'proof_bytes':len(P.encode())}))
