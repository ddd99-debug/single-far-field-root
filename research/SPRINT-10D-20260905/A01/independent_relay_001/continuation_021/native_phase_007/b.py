from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s):(p/n).write_bytes(s.encode('utf-8'))
S='''# Actual source localization and an exponential-gap coupled repair

Normalize k=1,d=e_z. Let a<b be the first two positive j_1 zeros, kappa_R=j_1'(R), e_j=j_1(r)theta_j and u_0=e_x+i e_y. Assume real velocities v_R=theta_x A_R(theta_z)+theta_y B_R(theta_z) with ||Pi_l v_R||_{H^6}<=B L^l/l!, and a COMPLETE smooth Helmholtz field W on r>a-epsilon satisfying W(R)=-kappa_R(theta_x+i theta_y)v_R on BOTH whole spheres and W=p-u_0+S_1, where p=exp(ix_z) has coefficient one and S_1 is outgoing. The supplied canonical F/core construction satisfies these full hypotheses, with no historical verdict used as a premise.

(1) Besides the actual affine six-control shell rho_a=a+t v_a, rho_b=b+t v_b+theta^T C_A(t)theta, there is an actual analytic coupled shell

 rho_a=a+t v_a,
 rho_b=rho_a+(b-a) exp((t(v_b-v_a)+theta^T C_E(t)theta)/(b-a)).       (E)

In each case the exact Dirichlet eigenspace at eigenvalue 1 has real dimension three; the real analytic symmetric matrix C_A or C_E is O(t^2). These are exact nonlinear bounded-shell PDE families, not finite jets. Each admits an analytic selected eigenfield phi_t with phi_0=u_0 and complete Eulerian derivative W. For small real t both walls are whole analytic embedded spheres, the bounded radial obstacles are strictly nested and have connected exteriors. In (E) the two entire angular radius functions have NO common value at any theta in Q={theta in C^3:theta dot theta=1}, because their difference is a nonzero exponential. Complex zeros of an individual radius are allowed; no global nonvanishing-radius hypothesis is imposed.

(2) For either actual family let psi_j be the real analytic eigenbasis, sigma_{a,j} its INNER outward-SHELL normal density, and define the ACTUAL outgoing multipole matrices

 Z_{l,mj}=i integral_{Gamma_a} j_l(|y|) conjugate(Y_lm(yhat)) sigma_{a,j}(y)dS_y.

Here Y_lm are orthonormal harmonics and E_l=(2l+1)!!. Put A_*=5a/4 and c_*=3b/4. There are eta,K,C>0 such that for every delta>=0 and |t|<eta exp[-K exp(sqrt(3)delta)],

 ||Z_l(t)||op <= C exp(C delta) A_*^l exp[-delta sqrt(l(l+1))]/E_l.   (I)

Thus the SAME physical outgoing source continues as a Helmholtz solution to the real exterior r>A_* exp(-delta). On the radial cover C* times Q its outgoing Hankel series is holomorphic in

 |r|>A_* exp(-delta) B(theta),
 B(theta)=sqrt(theta dot conjugate(theta)+sqrt((theta dot conjugate(theta))^2-1)).

This is a statement on the specified outgoing radial branch, not a single-valued entire function of complex x. The actual outer regular source has the corresponding complete bound ||Q_l||op/E_l<=C exp(C delta)c_*^(-l-1) exp[-delta sqrt(l(l+1))]/(2l+1), for BOTH families. It extends on the cover where |r|B(theta)<c_* exp(delta). In particular, at small nonzero t, the actual total shell field extends to an annulus whose inner excluded radius is at most C_1[log(C_2/|t|)]^(-1/sqrt(3)) and whose outer reached radius is at least C_3[log(C_2/|t|)]^(1/sqrt(3)). These are actual nonzero-parameter extensions. The selected outgoing field satisfies s_0=0,s'_0=S_1!=0 and is nonzero at all sufficiently small nonzero t; the regular source satisfies q_0=u_0,q'_0=p-u_0 on every fixed compact ball after shrinking the parameter interval.

(3) For the CANONICAL affine family there are two exact complex crossings at latitude theta_z=0 with theta_x+i theta_y=w_+(t)/t or w_-(t)/t, where w_+ and w_- tend to distinct nonzero constants and their common radii tend to nonzero finite constants. At both crossings the two normals span a nondegenerate plane and their squared bilinear angle invariant is nonreal. A nonzero holomorphic Helmholtz germ cannot vanish on both wall germs there. The full signed second-control moment, both infinite harmonic tails, and a fresh directed core replay are supplied. These crossings lie OUTSIDE the outgoing domain certified by (I) with the displayed logarithmic choice of delta; no singularity or failure of physical entire incidence is inferred from that fact. Family (E) removes this entire crossing condition while preserving the complete first field and the exact bounded-shell PDE.

No assertion here supplies an entire incidence at a fixed nonzero parameter for either family. The original fixed-plane goal is UNRESOLVED. The first open physical implication is a globally entire incident continuation with the complete prescribed first field, or a further justified coupled repair. The exact coefficient-one-plane endpoint remains downstream. Scaling y=k O^T x, Oe_z=d, transports these statements to the same original k,d with plane coefficient unchanged; source and continuation radii divide by k.
'''
P='''# Proof of the new source-domain and coupled-geometry statement

## Hypotheses, dependencies, and proof boundary

The exact hypotheses are S.md. Appendix D below is the complete carrying phase006 proof, including its actual shell reduction, all-word rotation inverse, canonical F derivation, uniform infinite tail proof and directed core source/output. It is supplied as mathematics, not as a historical verdict. The present core.py is byte-identical to its phase006 source and has actually been replayed in this phase. Appendix V gives the additional signed coefficient proof and complete executed angle.py/angle.json. No conclusion about entire incidence is assumed in any construction. We first establish the actual fields and domains, then the crossing test and repair; the main conclusion is last.

# Lemma 1. Construct the exponential-gap family without losing the full field

Write d0=b-a and H(t,C,theta)=(t(v_b-v_a)+theta^T C theta)/d0. Define the radii by (E), first for arbitrary small real t and symmetric real C. They are smooth radial graphs, with positive inner radius and strictly positive gap d0 exp(H). At zero they are a,b. Their t derivatives are v_a,v_b and their C derivative on the outer radius is theta^T C theta. The radial interpolation T(r theta)=alpha(r,theta)theta, alpha affine in r between these radii, is therefore a small smooth diffeomorphism of the closed base shell.

Use the exact form construction in D, Lemma 1: on H_0^1 of the base shell, with gradient inner product, pull back the Dirichlet form of -Delta-1. Its Riesz operator has a three-dimensional kernel E=span(e_x,e_y,e_z), and an invertible complement. The same isolated-kernel proof applies here because the base operator is unchanged. The analytic complemented solutions f_j give the exact symmetric Schur matrix F_ij=Q(f_i,f_j). The FULL kernel has dimension three precisely when F=0; this is not an approximate spectral constraint.

The Hadamard derivative is again

 F'_ij=a^2 kappa_a^2 integral v_a theta_i theta_j-b^2 kappa_b^2 integral v_b theta_i theta_j.

Green's identity for the complete W makes the x,y columns zero, and the remaining zz entry vanishes by azimuthal order one. Thus F_t=0. Also

 D_C F[C]=-b^2 kappa_b^2 (4pi/15)(2C+tr(C)I),

an isomorphism on the six-dimensional real symmetric matrices, with inverse for its tensor factor M -> (M-tr(M)I/5)/2. The analytic implicit-function theorem gives a unique small C_E(t), C_E(0)=C_E'(0)=0. For a smaller complex t disk it is holomorphic with |C_E(t)|<=C0|t|^2. The whole complement remains invertible, so the full eigenspace is exactly three dimensional. Dirichlet regularity gives smooth whole-boundary eigenfields. The coefficients and physical walls are real analytic in spatial charts.

An analytic real eigenbasis can be taken from the complemented basis. For its x+i y combination, the Eulerian derivative W0 solves Helmholtz and has the same two full traces as W. Their difference is a complex element of E. Adding t times that fixed complex combination of the three analytic basis elements makes the derivative EXACTLY W, including its shell-kernel gauge. This repeats a necessary dependency of the old construction with the new exact radii; it does not assume that matching boundary traces alone matches W.

For each fixed small t, v_a and v_b extend holomorphically to Q by their factorial harmonic bounds. The quadratic control does too. Thus (E) defines entire angular radii and rho_b-rho_a=d0 exp(H) is nowhere zero on Q. Individual radii may vanish at complex points. This permission is essential and is consistent with the original real obstacle class. No logarithm of rho_a or global inverse of rho_a is used. Both physical radial balls are bounded open with smooth boundary and connected exterior; strict nesting follows from positivity of the real exponential. This is an exact analytic geometric/PDE repair, not a formal or flat correction.

# Lemma 2. Actual rotation-width estimates for the repaired shell

Use the exact Banach norms A_delta,X_delta,Y_delta and complemented inverse from D, Lemmas 2--4. In particular A_delta is submultiplicative, its identity norm is a fixed M0>=1, the all-word inverse has norm independent of delta, and the factorial velocities give V_delta<=K0 exp[K0 exp(sqrt(3)delta)]. These facts and their proofs are present in D; no finite spectral approximation is substituted.

For the new exponent H, its A_delta norm and those of its first two rotations are at most C e, where e=|t|V_delta+|C_E(t)| exp(sqrt(18)delta). The power series in the unital algebra gives A_delta(exp H-1)<=exp(A_delta H)-1. Its derivatives are exp(H)L_i H and exp(H)(L_i L_j H+(L_i H)(L_j H)), in their correct ordered form. Thus, when e is sufficiently small, the new rho_b-b and its first two rotations have norms at most C e. The same holds for rho_a-a. Radial derivatives of the affine interpolation are controlled by the fixed interval.

Consequently all coefficients of the EXACT pulled-back strong Helmholtz operator (D, equation (5)) differ from the base ones by at most C e as operators X_delta -> Y_delta. The complemented Neumann inverse and exact-kernel argument in D apply without a width loss. The functions so constructed agree with the actual three eigenfields by complement uniqueness; they are not a new delta-dependent family. In an analytic basis we get ||f_j||_{X_delta}<=C exp(C delta).

Take eta smaller and K larger, once for both families, so that |t|<tau_delta:=eta exp[-K exp(sqrt(3)delta)] implies all those conditions and

 A_delta(rho_a-a)<=a/4,   A_delta(rho_b-b)<=b/4.

This includes all degrees and both boundary traces. The exponential gap causes no extra loss under this smallness condition; we are not asserting it is small in every angular width for one fixed nonzero t.

# Lemma 3. The actual INNER density and its full outgoing moments

Let f=psi_j composed with T. Use outward SHELL normals throughout. Differentiating f=0 tangentially on r=a gives the inner density relative to dOmega as

 gamma_{a,j}=-[rho_a^2+sum_i(L_i rho_a)^2] alpha_r(a)^(-1) f_r(a).       (1)

The minus sign distinguishes the inner shell normal from the outward normal of the inner obstacle. To verify (1), the physical gradient on a radial zero wall is psi_R(theta-rho_a^(-1)grad_S rho_a). The shell normal is its negative radial-graph normal, and the area factor is rho_a^2 sqrt(1+|grad_S rho_a|^2/rho_a^2). Multiplication cancels the two square roots. On complexification the resulting sums are bilinear squares, not Hermitian moduli. The one-dimensional trace estimate for f_r and f_rr, applied to every rotation word, yields

 A_delta(gamma_{a,j})<=C exp(C delta).                              (2)

The exact addition formula outside the inner source is

 s_j(r theta)=sum_{l,m} Z_{l,mj} h_l^(1)(r)Y_lm(theta),
 Z_{l,mj}=i integral j_l(rho_a) conjugate(Y_lm) gamma_{a,j} dOmega.   (3)

The factor i follows from j_l h_l'-j_l' h_l=i/r^2 and (Delta+1)Phi=-delta, as proved in D. It also agrees with the fundamental solution at a centered source. The conjugation in (3) affects only the harmonic, not j_l or the density. For real geometry (3) is exactly the physical outgoing single layer, initially for r>max rho_a.

Put A_*=5a/4. The binomial identity and A_delta(rho_a-a)<=a/4 give for every integer p>=0

 A_delta(rho_a^p)<=M0 A_*^p.

For p=0 this is the identity norm; for p>=1 expand around a, leaving one identity term M0, and sum the positive binomial coefficients. There is no spurious factor M0^p. The complete regular Bessel series is

 j_l(z)=z^l/E_l sum_{n>=0} (-1)^n z^(2n)/[2^n n! product_{h=1}^n(2l+2h+1)].

It implies A_delta(j_l(rho_a))<=M0 A_*^l/E_l exp(A_*^2/[2(2l+3)])<=C A_*^l/E_l. Apply the all-mode projection estimate ||Pi_l F||_2<=2 exp[-delta sqrt(l(l+1))]N_delta(F), then (2) and the algebra inequality, to (3). This proves (I) for each column, hence for the finite three-column operator norm. Every source term is retained before projection. This is an infinite-series estimate on the actual density.

# Lemma 4. Continuation of the outgoing BRANCH and the actual annulus

For theta in Q let s=theta dot conjugate(theta)>=1 and B(theta)=sqrt(s+sqrt(s^2-1)). The analytically continued harmonic addition identity gives

 sum_m |Y_lm(theta)|^2=(2l+1)P_l(s)/(4pi)<=(2l+1)B(theta)^(2l)/(4pi). (4)

For completeness, the real addition theorem is the rotation-invariant reproducing kernel of the degree-l space; its coefficient is fixed by its diagonal trace 2l+1 and the zonal harmonic P_l. Polynomial continuation in its two arguments proves the complex identity, then set the second argument equal to conjugate(theta). For s>=1, the generating function or its elementary angular integral gives P_l(s)=pi^(-1) integral_0^pi(s+sqrt(s^2-1)cos u)^l du, bounded by (s+sqrt(s^2-1))^l. The integral identity follows by integrating its geometric-series generating function to (1-2st+t^2)^(-1/2). This proves (4) with no change of harmonic normalization.

The exact finite Hankel formula in D gives, on each compact set of r!=0,

 |h_l^(1)(r)|<=C_r (2l-1)!! |r|^(-l-1).

Indeed reverse its finite sum; the ratio of consecutive reversed positive terms is at most |r|/(j+1), so their sum is at most exp(|r|) times the leading singular term, with exp(|Im r|) from exp(ir). Multiplying this bound, (I), and (4), then summing by Cauchy--Schwarz over m, gives normal convergence of the SAME series (3) whenever |r|>A_* exp(-delta)B(theta). Compact subsets have a strict geometric ratio less than one. Uniformly convergent holomorphic series gives the Helmholtz equation and all derivatives there. It agrees on its initial exterior with the actual source and hence is its continuation.

For real positive r and real theta this continues s_j to the exterior of the smaller centered ball; at infinity it is the same outgoing field, so its Sommerfeld condition and far field are unchanged. This does NOT declare a globally single-valued function on complex x: on the radial cover h_l^(1)(-r)(-1)^l=h_l^(2)(r), while Y_lm(-theta)=(-1)^lY_lm(theta). Flipping the radial sheet changes the outgoing to the incoming radial branch. All domain assertions retain the chosen outgoing branch.

For the outer source use its actual positive-shell density and the same estimate for f_j at b. The negative powers of rho_b are bounded by M0(3b/4)^(-p), exactly as in D, Lemma 5. The complete h_l(rho_b) bound and projection estimate therefore give the stated Q_l bound for the new family as well as the affine one. Its regular series converges where |r|B(theta)<c_* exp(delta), c_*=3b/4. The actual total field q+s consequently continues to the intersection of these two cover domains, and to the real annulus A_*e^(-delta)<r<c_*e^delta. For delta large enough this includes both whole actual walls; their traces are the actual zero traces from Lemma 1.

For sufficiently small nonzero t choose

 delta(t)=(1/sqrt(3))log(log(eta/|t|)/(2K)).

Then |t|<tau_delta, and the displayed contracting/enlarging radii follow. Analyticity in t on every fixed punctured spatial compact follows from the holomorphic source coefficients and locally uniform convergence after choosing a fixed sufficient delta. No limit delta->infinity at one fixed nonzero parameter is taken.

# Lemma 5. The prescribed outgoing and incoming first fields survive

Green's identity in the actual shell gives phi=S_a sigma_a+S_b sigma_b, and the sum of these two outgoing layers is zero outside the outer obstacle. Thus s=S_a sigma_a is the actual outgoing inner source and q=S_b sigma_b is the actual regular source near the shell. At zero s_0=0 and q_0=u_0. Comparing the moving whole-wall values and normal derivatives of phi_t and u_0+tW, their difference is O(t^2) after pullback. In the exterior representation, the boundary-value double layer of u_0+tW is O(t^2), and the normal layer equals s_t+O(t^2). Since u_0+tW=(1-t)u_0+t p+t S_1, and the first two terms are entire, this gives s'_0=S_1 and locally q'_0=W-S_1=p-u_0. The regular continuation just proved extends the derivative identity to every fixed real ball on its appropriate small parameter interval. If S_1=0, W=p-u_0 would have nonzero values at the poles of either sphere, contrary to its full trace -kappa_R Psi v_R=0 there. Hence S_1!=0, and s_t/t -> S_1 on an exterior compact where S_1 is nonzero proves nonvanishing of s_t for every sufficiently small t!=0.

# Lemma 6. Actual affine crossings and the domain test

This lemma uses the CANONICAL coefficients certified in Appendix V. Put Psi=z, Psi_-=(1-mu^2)/z. The actual velocities are v_R=R(Psi alpha_R(mu)+Psi_- alpha_R#(mu)), with alpha_a=-G''/(a kappa_a), alpha_b=-(T_0G)''/(b kappa_b). The # operation conjugates coefficients, never the holomorphic variable. At mu=0 write A_a=a alpha_a(0), A_b=b alpha_b(0), and similarly A'_a,A'_b for their mu derivatives. Let D_2 be the coefficient of Psi^2 in the t^2 coefficient of theta^T C_A(t)theta. The whole second-order Green compatibility of the selected FULL W determines D_2 as in V, independently of the unused m=0 quadratic freedom.

Set z=w/t for nonzero t. The exact difference of the two affine radii at mu=0 is

 Delta_t(w)=d0+(A_b-A_a)w+O(t^2)/w+D_+(t)w^2/t^2+D_0(t)+D_-(t)t^2/w^2,

where D_+(t)/t^2 -> D_2 and D_0,D_- are O(t^2). Thus Delta_t converges holomorphically on compact subsets of w!=0 to

 P(w)=d0+(A_b-A_a)w+D_2 w^2.                       (5)

The directed certificate proves D_2!=0, a nonzero discriminant, two distinct nonzero roots w_+,w_-, and r_*=a+A_a w_*!=0. The analytic implicit-function theorem at each simple root produces exact w_+(t),w_-(t) for all small t, with common radii tending to these nonzero constants. These are actual intersections of the full analytic affine graphs; the unknown higher six controls are inside the O(t) analytic perturbation after rescaling, not discarded from the actual walls.

At mu=0 the bilinear angular metric is dmu^2+dphi^2, and partial_mu z at fixed phi is zero, partial_phi z=i z. The limit of grad rho_a is (A'_a w,i A_a w), and that of grad rho_b is (A'_b w,i(A_b w+2D_2 w^2)). The xz and yz parts of higher quadratics contribute O(t); the mu derivative of a Psi^2 quadratic coefficient is zero at this latitude. The higher control terms are O(t) after rescaling. With common r=r_* the exact normal Gram invariants therefore tend to

 A=1+[(A'_a w)^2-(A_a w)^2]/r^2,
 B=1+[(A'_a w)(A'_b w)-(A_a w)(A_b w+2D_2w^2)]/r^2,
 C=1+[(A'_b w)^2-(A_b w+2D_2w^2)^2]/r^2.          (6)

The certificate gives AC(AC-B^2)!=0 and K=B^2/(AC) nonreal at both limits (Im K approximately -0.02447549 and -0.0001512376). By continuity the corresponding exact invariants are nondegenerate and nonreal for every sufficiently small real nonzero t.

Here is the needed local curved nodal-angle lemma, rather than an imported planar conclusion. If a nonzero holomorphic Helmholtz germ vanishes on two smooth hypersurface germs meeting with nondegenerate normal span, its first nonzero homogeneous Taylor polynomial is harmonic and divisible by both tangent linear forms. Choose complex orthogonal coordinates so their intersection direction is the third coordinate, and choose the coefficient with highest power of that coordinate in this harmonic polynomial. Its nonzero homogeneous polynomial in the transverse two variables is harmonic and divisible by both linear forms. (Terms of larger third-coordinate power are absent, so they cannot contribute to its transverse Laplacian.) A degree-m binary harmonic polynomial is a combination of (x+i y)^m and (x-i y)^m. Two distinct noncharacteristic zero lines then have angle alpha satisfying exp(2i m alpha)=1. To check this, normalize their normals to (1,0) and (cos alpha,sin alpha); cos alpha+i sin alpha is nonzero and has a local complex logarithm. Vanishing of the two binary powers on the two lines makes their ratios m-th roots of unity. Hence their squared normal invariant is cos^2(pi j/m), which is real. The nonreal values in (6) contradict this necessary condition. Thus any common holomorphic Helmholtz germ at either actual crossing is zero.

This local conclusion is NOT a global physical obstruction unless both wall traces and the same actual field are continued to these germs. In fact on the latitude chart B(theta(z,0))=max(|z|,|z|^(-1)), since theta dot conjugate(theta)=(|z|^2+|z|^(-2))/2. At our crossings it is asymptotic to |w_*|/|t|, while r tends to a nonzero finite value. The certified outgoing-domain condition with delta(t) would require |r|>C B(theta)/[log(eta/|t|)]^(1/sqrt(3)), whose right side tends to infinity. These points are outside that domain. A spherical enclosure reaching them would have to have radius O(|t|); our positive enclosure is much larger. This is failure of this continuation certificate, not a proof of an actual outgoing singularity. No signed source flux or finite residual is used to claim more.

# Lemma 7. What the coupled repair removes and what it still must solve

For (E) the two complex angular graphs never intersect, so the bad common germs in Lemma 6 and the repeated-sheet tangency mechanism cannot occur between these two graphs. This is a global angular geometric fact for every actual small nonzero t, proved by the explicit nonzero gap. Lemmas 1--5 retain exact real walls, the complete first field, all three actual eigenfields, the true outgoing branch and the growing/shrinking source domains for this repaired family. This is why the repair is relevant; it is not being inferred from an arbitrary residual or from a formal jet.

It still has no proved entire regular source at one nonzero parameter. Precisely, with its ACTUAL regular moment matrices Q_l, a coefficient vector c gives an entire incidence if and only if limsup_l(||Q_l c||/E_l)^(1/l)=0. Necessity follows from Parseval on every real sphere and j_l(R)~R^l/E_l; sufficiency follows from the full harmonic series on every ball. For a real basis the imaginary part of each q_j is always entire, since sin(sqrt(z dot z))/sqrt(z dot z) has an entire power series and the actual source is compact. Therefore the admissible complex vectors are A_t+i A_t, with A_t the real entire-extension subspace of the cosine source. A complex continuation with the prescribed dipole first field requires the appropriate real directions; no choice in A_t at nonzero t is supplied by this proof. The plane also fixes all moments Q_l c=4pi i^l conjugate(Y_lm(e_z)), rather than a smooth angular density or a finite truncation.

# Main conclusion and reproduction

Lemmas 1--7, the complete carrying Appendix D and the signed certificate Appendix V prove all of S.md in its stated scope. For fixed original k,d use y=k O^T x, Oe_z=d: the PDE changes by k^2, the exact plane remains exp(ik x dot d), radii divide by k, and the outgoing far field transforms by F(O^T xhat)/k. No amplitude or original admissibility quantifier is changed. Original uniqueness/counterpair is not proved.

The first unresolved physical implication is globally entire incidence at a nonzero parameter, with the complete canonical first field, for the actual affine family or the new exponential-gap coupled repair. The exact pure-plane endpoint is downstream. Reproduce by running angle.py (the complete directed core and all-tail signed calculation), then b.py to materialize the exact statement/proof/request bytes. The new source estimates and the global nonintersection identity are analytic proofs, not numerical extrapolations.

Primary grounding: paper_id=StefanovScatteringNotes2023, arXiv id=not applicable, Plamen Stefanov, Scattering and Inverse Scattering in R^n, author PDF last updated March 29, 2023, https://www.math.purdue.edu/~stefanop/publications/SCATTERING.pdf, Appendix V, Theorem 1.1, pp.69--70. Exact used background: in n>=3 a Helmholtz solution in a centered ball has a regular spherical-Bessel expansion; in a concentric annulus it has both spherical-Hankel expansions; on an exterior annulus outgoingness eliminates the incoming coefficients. The proof projects onto each harmonic, solves its radial ODE, uses regularity at zero or the radiation asymptotic, and reconstructs in L2 on each sphere. We downloaded SP.pdf, extracted SP.txt and read this carrying proof and its warning that fixed-order far-radius asymptotics cannot control high degree. Our estimates above explicitly control high degree before summation and prove the enlarged domains directly. The theorem alone would not give inward continuation. The complete first-field and fixed-domain source references, definitions and applicability checks are retained in Appendix D.
'''
V='''# Appendix V. Complete signed crossing coefficient and uniform tail certificate

This appendix uses the canonical F/core quantities explicitly provided in Appendix D. It does not infer any coefficient from an old verdict. The actual selected W=-u_0+A+B exp(2i phi) has A(R)=f_R=(1-mu^2) conjugate(K_R), K_a=G'', K_b=(T_0G)'', and v_R=-(Psi K_R+Psi_- K_R#)/kappa_R.

Write phi_t=u_0+tW+t^2 u_2+... and the AFFINE outer radius b+t v_b+t^2 f_2+..., with f_2=theta^T C_{A,2}theta. Its exact boundary coefficient is
 u_2(R)=F_R-kappa_R Psi f_{R,2},
 F_R=-v_R W'_R+(kappa_R/R)Psi v_R^2,
 f_{a,2}=0.
This uses u_0''(R)=-2 kappa_R Psi/R. Green compatibility against each e_j gives integral theta_j Psi f_2=c_j, where
 c=(b^2 kappa_b^2)^(-1) integral theta [b^2 kappa_b F_b-a^2 kappa_a F_a]dOmega.
If D_2 is the coefficient of Psi^2 in the real quadratic f_2, then c_x+i c_y=(32pi/15) conjugate(D_2), because integral(Psi Psi_-)^2 dOmega=32pi/15 and all other azimuthal terms vanish. Therefore, regardless of the remaining m=0 control,

 D_2=15/(16 b^2 kappa_b^2) conjugate(J_b-J_a),
 J_R=integral_(-1)^1 [R^2 f_R A'_R+R f_R^2]dmu
    =sum_(l>=0) 2/(2l+1)[R^2 f_{R,l} A'_{R,l}+R f_{R,l}^2].          (V1)

To check signs and conjugations, the order -1 part of -v_R W'_R comes from A'_R, with sign +Psi_- K_R#/kappa_R; after multiplication by Psi and R^2 kappa_R it is R^2 f_R A'_R. The order -1 part of (kappa_R/R)Psi v_R^2 gives R f_R^2. The -u_0 and order-2 parts of W' have no contribution to this azimuthal integral. Both products in (V1) are BILINEAR. The full derivative is

 A'_{R,l}=(2l+1)i^l j_l'(R)+(f_{a,l}-(2l+1)i^l j_l(a))h_l'(R)/h_l(a). (V2)

The regular plane derivative in degree one is retained. Its two individual J contributions cancel in their difference because f_{b,1}=t_1 f_{a,1} and b^2 kappa_b t_1=a^2 kappa_a; this does not justify omitting any other signed term.

Here are all omitted-tail bounds used by angle.py. The complete F inverse and directed core give |H_l|_1<=X w_l, w_l=16^l/l!, l>=66, with 10^-12<X<2*10^-12. Thus |G_l|_1<=2X w_l. The F tail estimates imply |t_l|_1<3 for l>=66: use its eta=99/100,U=8/5 and the bound (U/eta)(a/b)^(l+1)(1+epsilon_l)^2<3. Consequently every parity sum of t_l G_l beyond degree65 is at most E_t=9X w_66. This is inserted into EVERY finite outer tail H_l^b, including low rows. G_64,G_65 use enclosed H_66,H_67, not zero terminal values.

For m=2,3,
 P_l^(m)(0)=0 if l-m is odd or negative, and otherwise
 (-1)^((l-m)/2)(l+m)!/[2^l((l-m)/2)!((l+m)/2)!].
Its modulus is <=(l+3)^6. The consecutive ratio of w_l(l+3)^6 for l>=66 is <=(16/67)(70/69)^6<1/3. Since |R kappa_R|>.9, each missing alpha_R or alpha'_R component is bounded by
 E_v=20X w_66 69^6 <1.176*10^-13.                    (V3)

For the complete J sums use |f_{R,l}|_1<=12X(l+1)^2w_l and |A'_{R,l}|_1<=100X(l+1)^3w_l for l>=66. The first follows by inserting G and the full parity-tail bound in f_{R,l}=conjugate[-l(l-1)G_{R,l}+2(2l+1)H_{R,l+2}]. For the second use h_l'=h_{l-1}-(l+1)h_l/R and the F radial estimates: |h_l'/h_l|_1<l+1, |h_l(R)/h_l(a)|_1<=3. The first of those follows from |h_{l-1}/h_l|<=4R/(2l-1) and twice the sum with (l+1)/R being <l+1 for 4<R<8,l>=66. Also |(2l+1)i^l j_l(a)|_1<10^-30 w_l and |(2l+1)i^l j_l'(R)|_1<10^-30(l+1)w_l, since j_l(R)<=8^l/(2l+1)!!, (2l+1)!!>=2^l l!, j_l'=l j_l/R-j_{l+1}, and 133*4^-66<10^-30. Inserting these into (V2), with X>10^-12, gives the stated bound.

Each omitted summand in J_R has modulus <=80000 X^2(l+1)^5w_l^2. Its consecutive ratio is <=(16/67)^2(68/67)^5<1/4, so the full omitted J_R tail is bounded by
 E_J=110000 X^2 67^5 w_66^2 <4.405*10^-37.          (V4)

These bounds keep both high tails and the effects of high outer modes on low rows. No numerical residual is a premise. The finite complex interval arithmetic uses directed Decimal endpoints and exact Fraction constants. Every division excludes zero. Square-root enclosures are checked by directed squaring of both endpoints. angle.py computes D_2=b beta with beta=D_2/b, the roots of (5), and all Gram entries (6). It proves D_2 and the discriminant nonzero, both roots/radii nonzero, AC(AC-B^2)!=0 and Im K<0 at both roots. The values of Im K lie strictly around -0.0244754888848 and -0.000151237624644. Thus the actual limit inequalities, with positive margins, are exact consequences of the infinite inverse and these finite interval operations. The earlier cross.py and v.py outputs are retained as executed intermediate calculations; the load-bearing final computation is angle.py/angle.json.

## Complete executed source and output
'''
put('S.md',S);put('P0.md',P);put('V0.md',V)
D=(p.parent/'phase_006/P.md').read_text(encoding='utf-8')
put('D.md',D)
Vfull=V+'\n```python\n'+(p/'angle.py').read_text(encoding='utf-8')+'\n```\n\n```json\n'+(p/'angle.json').read_text(encoding='utf-8')+'\n```\n'
put('V.md',Vfull)
full='# Complete carrying proof packet for phase007\n\nAppendix D is reproduced in full; its arithmetic was freshly replayed with identical core.py. No previous response is a premise. Appendix V supplies the new signed certificate. The new proof and main conclusion follow both appendices.\n\n# Appendix D\n\n'+D+'\n\n'+Vfull+'\n\n'+P
put('P.md',full)
put('req1.json',json.dumps({'statement':S,'proof':full},ensure_ascii=False,indent=2))
put('DEPS.json',json.dumps({'new_statement':'S.md','new_proof':'P0.md','complete_proof':'P.md','carrying':['D.md','V.md','core.py','core.json','angle.py','angle.json'],'request':'req1.json','original':'UNRESOLVED','source_dependencies':{'D.md':'phase_006/P.md complete carrying proofs, not prior verdict','core.py':'phase_006/core.py exact bytes, freshly replayed','angle.py':'phase004 signed moment prefix plus NEW affine quadratic crossing and Gram calculation','SP.txt':'Stefanov author notes, Appendix V Theorem1.1 proof read; high-degree domain estimate proved here'}},indent=2))
print(json.dumps({'statement_chars':len(S),'proof_chars':len(full),'core_equal':(p/'core.json').read_bytes()==(p.parent/'phase_006/core.json').read_bytes()}))
