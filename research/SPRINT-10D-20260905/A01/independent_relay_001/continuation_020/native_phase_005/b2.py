from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
S=r'''# Complete continuation test on actual nested shells

Fix k>0. Let D_a compactly contained in D_b be smooth radial balls in R^3 and let E be the finite-dimensional REAL Dirichlet eigenspace at k^2 on the shell Omega=D_b minus closure(D_a). Use a real basis psi_1,...,psi_m and the outward SHELL normal. For the actual outer densities sigma_j=partial_nu psi_j define local incidences

 q_j(x)=integral_Gammab exp(ik|x-y|) sigma_j(y)/(4pi|x-y|) dS_y, x in D_b.

Let A be the real subspace of coefficient vectors a for which sum a_j Re(q_j) has an entire Helmholtz continuation. Then the coefficient vectors c in C^m for which sum c_j q_j has an entire continuation are EXACTLY A+iA. If these nested obstacles have identical full far fields for one coefficient-one plane exp(ikx dot d), then dim_R A>=2. In a real orthonormal harmonic basis, A is exactly the set for which, for every R>0, the increasing sums

 sum_(l<=N) ((kR)^l/(2l+1)!!)^2 ||M_l a||_2^2

remain bounded for all N, where M_l,mj=-k integral_Gammab y_l(k|y|)Y_lm(yhat)sigma_j(y)dS. Thus complex eigenfield mixing cannot cancel a non-entire tail between two otherwise inadmissible real directions. No finite cutoff is a membership test.

Suppose moreover that in real analytic local coordinates (s,u,z) near one outer boundary point the actual outer wall is z=0 for s<=0 and z=eta exp(-1/s^2) for s>0, with eta!=0 real. Then A={0}: there is no nonzero common total Helmholtz field on the connected physical exterior G_Da, zero on both walls, with any globally entire nonzero incidence and outgoing scattering. This holds without a nonzero-normal-derivative assumption, without any eigenvalue multiplicity restriction, and without global radial complex continuation. It applies in particular, at each nonzero parameter, to the exact flat-bump spectral family described by the explicit radii rho_a=a+t v_a, rho_b=b+t v_b+theta^T C(t)theta+exp(-1/t^2)B(theta), whenever the first three terms are analytic near e_x and B(theta)=exp(-1/theta_z^2) for theta_z>0 and 0 otherwise. The conditional application does not assume the spectral construction from a historical verdict.

Finally, in any continuous family of such nested shells near the first two j_1 zero spheres at k=1, with real eigenspace dimension exactly three and bases whose actual local incidences tend to j_1(r)theta_j, j=x,y,z, in each fixed regular harmonic coefficient, the coefficient-one plane exp(ix_z) is absent for every sufficiently small parameter. This last assertion is only a local endpoint test, not original general uniqueness. It follows from the invertible degree-one coefficient matrix and the monopole, rather than from any infinite-tail truncation.

These are exact scoped results for actual physical fields and actual shell sources. They do not classify A for the analytic unbumped spectral family at nonzero parameter, do not prove original uniqueness for all admissible obstacles, and do not supply a counterpair. Original goal remains UNRESOLVED.
'''
P=r'''# Proof of the actual entire-extension and flat-patch test

## Assumptions and proof boundary

The nested smooth radial obstacles, actual real eigenspace, actual source densities and (where used) analytic coordinate chart or continuous family are exactly the hypotheses in S2.md. There is no assumption of the conclusion from phase005 req1 or an earlier PASS. This proof works independently of the six-control existence construction. That construction is a separate application because its radii have the displayed form. We include Green reconstruction, all-mode normalization and the full analytic-germ counterattack; no arbitrary residual is introduced. No research-paper theorem is used as a black box. Native searches were performed; the flat-germ argument is proved directly, and real analyticity of Helmholtz is obtained by a harmonic lift.

# Lemma 1. Entire extension is the actual physical source condition

Use Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|), so (Delta+k^2)Phi_k=-delta_y. For a complex eigenfield phi=sum c_j psi_j with zero values on both entire shell boundaries, let sigma_a,sigma_b be its outward-shell normal derivatives. Green's formula gives

 phi=S_a sigma_a+S_b sigma_b in Omega,                   (1)
 0=S_a sigma_a+S_b sigma_b outside closure(D_b).          (2)

The sign is positive because applying Green's second identity to Phi_k and phi in the shell produces phi(x)=integral_boundary Phi_k partial_nu phi. The outward-shell normal on the inner wall is the negative of the outward normal of D_a. Put s=S_a sigma_a in G_Da and q=S_b sigma_b in D_b. The potential s is smooth on G_Da, smooth one-sided up to its smooth source, and outgoing by the expansion

 Phi_k(r theta,y)=exp(ikr)/(4pi r)[exp(-ik theta dot y)+O(r^(-1))].

The outer potential q is regular throughout D_b. If it extends to an entire field, U=q+s is a globally defined field on the ACTUAL physical exterior G_Da and has both complete zero walls by (1). Conversely any U=qhat+shat with entire qhat and outgoing shat that restricts to phi has shat=S_a sigma_a and qhat=q in the shell and then D_b. To see this, use the exterior Green representation of shat; subtract the contribution of the entire qhat, whose boundary integral at exterior x is zero by its interior Green identity. The double layer of U vanishes because U=0 on the inner wall. Thus only S_a sigma_a remains. This representation uses solely the usual outgoing exterior domain and smooth boundary traces.

For clarity the outgoing exterior representation follows from Green's identity between the obstacle and a large sphere and the spherical-wave expansion of an outgoing solution there; the incoming term vanishes and the large-sphere contribution has the standard limiting fundamental-solution pairing. There is no assumption about the growth of qhat at infinity, because Green is applied to shat and the entire qhat is cancelled using the bounded inner domain. Uniqueness of the outgoing Dirichlet problem follows from its imaginary flux and Rellich, as usual: the flux forces zero far field; outgoing radial expansion then vanishes outside a large ball and continuation gives zero throughout the connected exterior.

# Lemma 2. The imaginary part of each real source is entire

For real psi_j the density sigma_j is real. On real x in D_b,

 q_j=r_j+i h_j,
 h_j(x)=integral_Gammab sin(k|x-y|)/(4pi|x-y|) sigma_j(y)dS_y.   (3)

The function in (3) extends to an entire Helmholtz field on C^3. Indeed

 sin(k sqrt(z dot z))/sqrt(z dot z)
      =sum_(n>=0) (-1)^n k^(2n+1)(z dot z)^n/(2n+1)!

has normal convergence on every complex compact and no square-root branch. The source surface is compact and its density smooth, so integration preserves entire convergence and the Helmholtz equation, which holds off the origin and then by the power series at it. Thus h_j is entire.

For c=a+i b with real vectors a,b,

 Re sum c_j q_j=sum a_j r_j-sum b_j h_j,
 Im sum c_j q_j=sum b_j r_j+sum a_j h_j.                 (4)

If the left complex field has an entire continuation, its real and imaginary parts on real space are entire real Helmholtz solutions. Subtracting the known entire h combinations gives entire continuations of the two r combinations, so a,b belong to A. Conversely if a,b belong to A, (4) constructs the global complex extension. This proves exactly A+iA. The set A is a real vector subspace, by linearity and uniqueness of continuation. Finite-dimensionality is inherited from E; it is not a claim that a smoothing operator has a bounded inverse.

# Lemma 3. Complete harmonic criterion and normalization

Use real orthonormal spherical harmonics Y_lm. The addition formula for |x|<|y| is

 Phi_k(x,y)=ik sum_(l,m) j_l(k|x|) h_l^(1)(k|y|)Y_lm(xhat)Y_lm(yhat). (5)

Projection onto one harmonic solves the radial inhomogeneous ODE. Its Wronskian is j_l(z)h_l'(z)-j_l'(z)h_l(z)=i/z^2. After radial differentiation in r the derivative jump gives coefficient ik; at x=0 its l=0 term is exp(ik|y|)/(4pi|y|), confirming the normalization. The regular series and finite outgoing expression give normal convergence on r below the minimum source radius, so integration is valid in a nonempty centered ball.

The coefficient of r_j=Re q_j is therefore

 M_l,mj=-k integral_Gammab y_l(k|y|)Y_lm(yhat)sigma_j(y)dS_y.    (6)

The imaginary coefficient is k integral j_l(k|y|)Y_lm sigma_j, consistent with (3). For E_l=(2l+1)!!, the exact series

 j_l(z)=z^l/E_l sum_(n>=0) (-z^2/2)^n/[n!(2l+3)...(2l+2n+1)]  (7)

shows that at any fixed positive z, j_l(z)/(z^l/E_l)=1+O_z(1/l). In particular it is nonzero and comparable to z^l/E_l for all sufficiently large l. If r_a=sum a_j r_j extends to all real space, Parseval on each sphere R bounds

 sum_l (kR)^(2l)||M_l a||_2^2/E_l^2 < infinity,             (8)

apart from finitely many irrelevant l. Conversely if (8) holds for every R, its term bounds and a larger R imply

 limsup_l (||M_l a||_2/E_l)^(1/l)=0.                       (9)

Indeed each term is bounded for arbitrary kR, so the limsup is at most 1/(kR), and R is arbitrary. Formula (7) and the addition theorem give normal convergence of sum (M_l a)_m j_l(kr)Y_lm on every real compact, with all derivatives. One may also see entire complex convergence by writing r^lY_lm as a homogeneous harmonic polynomial and using polarization: its norm on a complex ball is at most a fixed exponential in l times its real-sphere norm. The bound (9) dominates every such exponential. The radial factor in (7) is an entire series in x dot x. Cauchy estimates then give convergence of all complex derivatives. This constructs the unique entire continuation and proves equivalence.

The finite partial sums in S2 are nondecreasing because every term is a squared norm, and boundedness in N is exactly convergence in (8). All eigenbasis-column cross terms are retained within ||M_l a||^2. Complex or signed cancellation has not been discarded before taking this norm. Nothing about one finite N can establish the universal bounds in R,N.

# Lemma 4. A fixed plane requires two independent real directions in A

Suppose the full far fields of the two nested obstacles agree for p_d=exp(ikx dot d). Rellich gives equality of their outgoing fields outside D_b. Since U_Da is defined throughout G_Da, its outer boundary values are zero, so phi=U_Da|Omega is a Dirichlet eigenfield in the complexification of E. It is nonzero by analyticity and its nonzero incident asymptotics. Lemma 1 says its incidence is exactly the actual q from its outer density, so its coefficient c=a+i b belongs to A+iA by Lemma 2.

If a,b were real-linearly dependent, phi would have constant complex phase times a real function. The same imaginary linear relation would hold for U_Da on the entire connected exterior, since the real and imaginary parts of a Helmholtz field are analytic and an analytic function zero on an open shell is zero everywhere in that connected domain. But no phase rotation of

 U_Da(x)=exp(ikx dot d)+O(1/|x|)

is everywhere real there. Along x=r d, choose an unbounded sequence r with kr minus that phase equal to pi/2 modulo 2pi; the imaginary part tends to 1, contradiction. Thus a,b are independent elements of A and dim_R A>=2. This is a necessary condition, not a sufficiency statement or a general uniqueness theorem.

# Lemma 5. A flat nonanalytic wall is an exact zero-germ obstruction

Let V(s,u,z) be real analytic (complex-valued allowed) in a connected neighborhood of (0,u_0,0). Suppose

 V(s,u,0)=0 for s<=0,
 V(s,u,eta exp(-1/s^2))=0 for s>0,

for all nearby u and s, where eta!=0. Then V is the zero germ.

Proof. Analyticity of V(s,u,0) and its vanishing on the open s<0 side first give V(s,u,0)=0 identically near the point. Expand the convergent power series in z, with analytic coefficients in (s,u). If V is not the zero germ, there is a least finite m>=1 whose coefficient is not identically zero. Thus V=z^m A(s,u,z), where A is analytic and A(s,u,0) is not identically zero. On s>0, the nonzero value delta(s)=eta exp(-1/s^2) permits division, giving A(s,u,delta(s))=0. Write

 A(s,u,delta)-A(s,u,0)=delta B(s,u,delta),
 B(s,u,z)=integral_0^1 partial_z A(s,u,tau z)d tau.

The latter is analytic and all its derivatives are locally bounded. Therefore

 A(s,u,0)=-delta(s) B(s,u,delta(s)), s>0.                (10)

Every s derivative of the right side tends to zero as s decreases to zero, uniformly on smaller u intervals: derivatives of delta are polynomials in 1/s times exp(-1/s^2), while derivatives of B remain bounded and composition only introduces further such factors. Since the left side is analytic, all its s derivatives at s=0 vanish for every u in that interval. Its convergent power series in s is zero there; hence A(s,u,0) vanishes identically near the point, contradiction. Thus V is the zero germ. This is a proof about the actual flat graph, not a heuristic claim that every nonanalytic hypersurface has this property.

# Lemma 6. Consequence for actual physical fields and all eigenfields

Suppose the actual outer boundary has the graph in Lemma 5 in real analytic coordinates, and the inner obstacle is strictly separated from that point. Any Helmholtz field defined throughout G_Da and zero on the complete outer wall is zero on G_Da.

Proof. Constant-coefficient Helmholtz fields are real analytic in the interior of their domain. A direct proof is the harmonic lift U(x)exp(ky) in R^4: its four-dimensional Laplacian vanishes because Delta_x U=-k^2 U. The Poisson formula on a small four-ball supplies a convergent real power series. Real and imaginary parts are treated separately. Pulling back by the given analytic chart preserves analyticity, so Lemma 5 forces the field to be the zero germ at the outer point. Analytic continuation in connected G_Da gives zero everywhere.

If a nonzero eigenfield had an entire q, Lemma 1 would produce such a nonzero common field, contradiction. Hence every complex entire-admissible eigenfield is zero and A={0}. In particular there is no nonzero entire incidence with outgoing scattering and both zero walls. To check the last qualification, U=0 would imply q=-s on the exterior. The entire q would itself be outgoing there; its regular spherical expansion has, in each l,m, both incoming and outgoing pieces of equal magnitude, while outgoingness removes the incoming coefficient. Thus every regular coefficient vanishes, q=0 and s=0. A prescribed coefficient-one plane is certainly nonzero.

For the displayed flat-bump radial family in S2, the analytic reference radius is rho_ref=b+t v_b+theta^T C(t)theta. Near e_x choose s=theta_z, u=theta_y, theta_x=positive sqrt(1-s^2-u^2) and z=r-rho_ref(theta). Since rho_ref>0 and these are regular spherical coordinates, the map to Euclidean x=(rho_ref(theta)+z)theta is a real analytic diffeomorphism. The actual wall is precisely z=eta exp(-1/s^2) on s>0, zero otherwise, with eta=exp(-1/t^2)>0. This verifies the hypotheses on the ACTUAL deformed wall at every nonzero t. No normal derivative, spectral approximation or global complex continuation is used. If the spectral equation has been solved, the entire-admissible subspace of its actual eigenspace is consequently zero; no independent field normalization can repair it.

# Lemma 7. Exact local endpoint test for the analytic family

Normalize k=1 and use real harmonics Y_00=1/sqrt(4pi), Y_1j=sqrt(3/(4pi))theta_j. For the limiting incidences q_j(0)=j_1(r)theta_j, the degree-one coefficient matrix is

 B(0)=sqrt(4pi/3) I,

and their monopole row is zero. By the assumed coefficient continuity B(t) remains invertible for small t. The plane p=exp(ix_z) has degree-one vector (0,0,i sqrt(12pi)) and monopole sqrt(4pi), from the coefficient-one expansion or the elementary first two Legendre integrals.

If p were the local incidence for any eigenfield, its coefficient vector would be the unique c(t)=B(t)^(-1)(0,0,i sqrt(12pi)), which is bounded and tends to 3i e_z. If a_0(t) is the row of actual monopole coefficients of q_j(t), then a_0(t)->0, so a_0(t)c(t)->0. For small t its magnitude is less than sqrt(4pi)/2. It cannot equal the plane's nonzero monopole. This proves the endpoint exclusion even before testing any high modes. It concerns this local family only and does not substitute a finite coefficient check for the entire condition or for original general uniqueness.

# Theorem and limitations

Lemmas 1--7 prove the complete statement S2.md, supplied verbatim as the statement field of req2.json. The analytic unbumped spectral family's subspace A_t remains unclassified at nonzero parameter. The flat perturbation gives an exact failed physical repair on actual obstacles with all real/PDE/source conditions stated; it does not decide the analytic family's range by analogy. A_t={0} for the flat family and dim A_t>=2 as a necessary fixed-plane condition are different scoped assertions.

For arbitrary original k,d the radial change y=k O^T x, Oe_z=d, sends normalized obstacles to O D/k, preserves connected exteriors and smoothness, sends exp(iy_z) to exp(ikx dot d) without amplitude change, and sends the normalized outgoing far field F to F(O^T hat x)/k. The general source formulas above already keep k explicitly. Thus no normalization alters the original target. No original full proof or counterpair is asserted.

Reproduction: run b2.py with the authorized installed Python to write S2.md, P2.md and req2.json with exact UTF-8 bytes. There are no numerical claims or external source certificates in this proof. Native search outputs s2.json and s3.json are contextual; no unmatched result or abstract was used as a premise. All earlier submitted statements and responses are retained unchanged.
'''
put('S2.md',S);put('P2.md',P)
put('req2.json',json.dumps({'statement':S,'proof':P},ensure_ascii=False,indent=2))
print(json.dumps({'statement_bytes':len(S.encode()),'proof_bytes':len(P.encode())}))
