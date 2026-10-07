from pathlib import Path
import json, hashlib, contextlib, io
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
S=r'''# Actual canonical inner characteristic barrier to azimuthal Sobolev continuation

## statement
Use the complete canonical F/core first field and the actual affine and exponential-gap six-control families specified and constructed in the carrying proof below. Normalize k=1,d=e_z, a,b the first two positive zeros of j_1. Both families have the SAME inner radius rho_a=a+t v_a, with v_a=Psi A(mu)+Psi_- A#(mu), A(mu)=-G''(mu)/kappa_a, Psi=theta_x+i theta_y, Psi_-=theta_x-i theta_y, mu=theta_z, and # conjugating coefficients. Set A=A(0), B=A'(0). Complex azimuthal rotation R_lambda sends (Psi,Psi_-,mu) to (lambda Psi,lambda^-1 Psi_-,mu), lambda in C*. All bilinear complex metric products below are without conjugation.

There are two nonzero simple characteristic branches w_chi,+/- (t), analytic in t^2 near zero, with limiting moduli respectively in (0.0005243,0.0005245) and (0.0004480,0.0004482). At mu=0 and t lambda exp(i phi)=w_chi(t), the rotated inner wall is smooth at a nonzero radius and its Euclidean complex normal is null. The affine shell gap is nonzero there. These claims hold for every sufficiently small real t!=0, with one common sufficiently small interval. The exponential gap is nonzero by its defining identity, so it has the same inner characteristic points with a regular local radial pullback.

The two actual affine crossing branches from the carrying full signed calculation have |w_cross(t)|>0.004 for sufficiently small t. Consequently every continuous complex-azimuth path lambda(s) starting at 1 and ending at either w_cross(t)/t crosses a circle |lambda|=|w_chi(t)|/|t| on which SOME point of the real angular parameter sphere has characteristic rotated inner wall. This statement concerns uniform continuation of the whole angular sphere, not continuation of an individual spatial germ along an arbitrary complex path.

At each such characteristic point any smooth local radial pullback T(r,theta)=alpha(r,theta)theta with alpha(a,theta)=rho_a(R_lambda theta), alpha and alpha_r nonzero, has zero coefficient of partial_r^2 in the pulled-back Helmholtz operator. It has no local estimate ||u||_{H^2}<=C(||Lu||_{L^2}+||u||_{L^2}) for all smooth functions compactly supported on the shell side near that point. More precisely, in the actual fixed-shell spaces Y_s=L^2_r H^s_theta and X_s with norm ||u_rr||_{Y_s}+||u_r||_{Y_{s+1}}+||u||_{Y_{s+2}}, for every integer s>=0 there are compactly supported smooth u_h with ||u_h||_{X_s}=1, ||Lu_h||_{Y_s}->0 and ||u_h||_{L^2}->0. Thus, whenever the pullback coefficients are defined smoothly on the whole shell, even projection off any fixed finite-dimensional space of smooth functions cannot produce a bounded inverse from Y_s to X_s. If the global pullback is undefined, that continuation method already fails at an earlier point.

Finally, if an ACTUAL holomorphic Helmholtz germ U does extend to one of these wall points and vanishes on that wall, write U=(r-rho)b_tilde and b=b_tilde|wall. Its necessary characteristic trace equation is
 -2 grad_S rho dot grad_S b+(2rho-Delta_S rho)b=0
at the characteristic locus. Its outward-shell inner normal source relative to dOmega, analytically continued from the real wall, is gamma=-(rho^2+grad_S rho dot grad_S rho)b and hence vanishes there if b is holomorphic.

This is a complete obstruction to a uniformly elliptic/Sobolev complex-azimuth inverse along those paths for the ACTUAL two families. It does not assert singularity of their selected fields, failure of their entire-incidence subspace, or original single-plane uniqueness. A special source can survive failure of a full inverse. No global complex radial extension is assumed of an original physical scattered field. The original coefficient-one-plane endpoint remains unproved.
'''
N=r'''# New proof: actual inner geometry, inverse test, and characteristic source compatibility

## Dependencies and exact scope
Appendix D below is the complete phase007 carrying proof, including the original F range equation, uniform infinite-tail inverse, directed finite core, full W reconstruction, actual six-control construction, and signed crossing calculation. We read the carrying derivations, not an old response. The copies core.py and angle.py are byte-identical to phase007 and have been executed here. Appendix C includes the new directed certificate c.py and its full output. No historical verifier verdict is a premise. The numerical-looking intervals below are consequences of directed arithmetic AND the analytic all-tail bounds, not finite-cutoff approximations.

The proof order is: exact local geometry; full canonical arithmetic; actual branches and whole-sphere path test; explicit inverse countersequence; actual-field trace identity. The original theorem is not claimed. The new statement is a complete physical-method obstruction for the specified actual families, and not an arbitrary residual countermodel.

# Lemma 1. Exact complex inner characteristic equation

Work on the complex sphere Q={theta dot theta=1}. On a neighborhood of its equatorial chart use mu and phi, with Psi=sqrt(1-mu^2) exp(i phi) and Psi_-=sqrt(1-mu^2) exp(-i phi). The square root is the branch equal to one at mu=0. The bilinear spherical metric is dmu^2/(1-mu^2)+(1-mu^2)dphi^2. Complex azimuthal rotation replaces exp(i phi) by lambda exp(i phi). Let t be real and nonzero for physical application; the algebraic formulas also make sense for complex t, with # still conjugating fixed coefficients only.

For the EXACT inner graph in either family, at mu=0 put w=t lambda exp(i phi). Then
 rho=a+Aw+bar(A)t^2/w,
 rho_mu=Bw+bar(B)t^2/w,
 rho_phi=i(Aw-bar(A)t^2/w).
The mu derivative of sqrt(1-mu^2) is zero at zero. In particular no endpoint issue, absolute-value square or moving-variable conjugation is suppressed.

For F(r,theta)=r-rho(theta), its ambient Euclidean complex gradient at the wall is n=theta-rho^-1 grad_S rho. Its radial component is one, so the hypersurface is smooth whenever rho!=0, even if n is null. Direct use of the bilinear metric gives
 rho^2(n dot n)=J_t(w)
 =a^2+2a(Aw+bar(A)t^2/w)+(Bw+bar(B)t^2/w)^2+4|A|^2t^2.             (1)
The last term follows from (Aw+bar(A)t^2/w)^2-(Aw-bar(A)t^2/w)^2=4|A|^2t^2. Multiplication by w^2 gives the exact polynomial
 B^2 w^4+2aAw^3+[a^2+(4|A|^2+2|B|^2)t^2]w^2+2a bar(A)t^2 w+bar(B)^2t^4. (2)
At t=0 its nonzero roots are exactly the roots of
 J_0(w)=B^2 w^2+2aAw+a^2.                                      (3)
There is no truncation of the inner geometry: its radius is exactly affine in t in BOTH actual constructions.

# Lemma 2. Obtain the constants from the complete canonical field

The carrying F derivation proves G_0=G_1=0 and determines all G_l by its infinite parity tridiagonal inverse, with H_l tail bounded by X 16^l/l!, l>=66, 10^-12<X<2*10^-12, and G_l=H_l-H_{l+2}. It reconstructs W=-u_0+A_field+B_field exp(2i phi) with coefficient-one plane in A_field, whole real wall velocities, the kernel gauge, and its full outgoing first field. Our constants are those velocities' actual derivatives A=-G''(0)/kappa_a, B=-G^(3)(0)/kappa_a. They are not freely selected coefficients.

The included angle.py keeps H_66,H_67 with their certified enclosures in G_64,G_65, keeps the entire outer parity tail in EVERY low coefficient, and bounds the omitted inner/outer profile derivatives by E_v=20X(16^66/66!)69^6. Its proof in Appendix D uses the exact Legendre derivative formula and a geometric ratio <1/3. Thus its intervals aa,ap enclose -G''(0)/(a kappa_a),-G^(3)(0)/(a kappa_a), including the full tail. The variables Aa=a aa and Aap=a ap in that actual executed source are precisely A,B above.

For clarity, directed interval enclosures imply
 A in (-707.773535679632,-707.773535679630)+i(-179.597913697934,-179.597913697931),
 B in (-1930.880517790637,-1930.880517790633)+i(9066.829791808760,9066.829791808764).
The actual finer intervals, rather than these displayed rounded supersets, are used by c.py. Its complex discriminant A^2-B^2 has strictly positive imaginary part. The chosen square root is obtained from sqrt((|disc|+Re disc)/2)+i sqrt((|disc|-Re disc)/2); each positive real square root is enclosed and checked by directed squaring. Both divisions by B^2 exclude zero. Hence
 w_chi,+/- (0)=a[-A+/-sqrt(A^2-B^2)]/B^2
are enclosures of the EXACT two roots. The simple derivative 2B^2w+2aA has modulus >83566 at both roots. Their moduli satisfy the strict intervals in the statement. Their radii have moduli >4, and the full affine gap limit
 (b-a)+(A_b-A)w+D_2 w^2
has modulus >2 at both roots. D_2 here is the full signed second-order control from Appendix D: all bilinear low-head/high-tail terms are included in its certified moment, not omitted because their norms are small. The c.py checks use weaker margins >1, which suffice for the proof. Both actual crossing limit moduli are checked >0.004 from the exact angle.py enclosure.

All computations here use standard-library Decimal intervals and exact Fraction inequalities from core.py. Running c.py executes the complete finite-core and uniform-tail assertion chain, then the signed angle calculation, then the characteristic checks. The full source and actual JSON outputs are supplied. No floating-point approximate root, residual or stability across cutoffs is used to prove existence or any strict inequality.

# Lemma 3. Exact branches, local charts and every azimuthal path

Apply the elementary holomorphic implicit-function theorem to J_t(w) at each nonzero simple root (3). On a fixed small w-neighborhood excluding zero this is a function holomorphic in (t^2,w). Thus w_chi,+/-(t) are analytic in t^2, with the certified limits. Their corresponding radii remain nonzero for all sufficiently small t. For the affine family the exact rotated gap at these points tends to the polynomial gap used in Lemma 2: C_A(t)=t^2 C_{A,2}+O(t^3), and the Psi^2 term scales by w^2/t^2, while the remaining quadratic modes contribute only terms tending to zero except the already included limit. Thus the gap is nonzero there for all sufficiently small t. For the exponential-gap family its exact complex-angular gap is (b-a) exp H and never zero. The affine interpolation in the base radial variable has alpha_r=gap/(b-a), nonzero locally at either characteristic point. Since alpha(a)=rho!=0, both alpha and alpha_r are nonzero in a local collar. This proves local regularity of the complex coordinate map needed below; it does not assert a global complex embedding.

The carrying full signed proof gives exact affine crossing branches w_cross(t), with their nonzero certified limits. Shrink the same parameter interval so both |w_chi(t)|<0.001 and both |w_cross(t)|>0.004, while |t|<|w_chi(t)|. Fix one characteristic branch. For EVERY complex lambda with |lambda|=|w_chi(t)|/|t|, choose a REAL phi satisfying exp(i phi)=w_chi(t)/(t lambda). The right side has modulus one. At that real angular parameter point mu=0 the rotated graph satisfies (1). Thus the WHOLE circle of rotation parameters has a characteristic point somewhere on the real parameter sphere.

If a continuous lambda(s) in C* starts at 1 and ends at w_cross(t)/t, its modulus starts below and ends above that circle's radius. The intermediate value theorem forces a crossing. Merely changing the phase of lambda does not avoid this obstruction: the critical real azimuth changes with it. This statement does not obstruct a more general deformation of the integration contour in two complex angular variables, nor arbitrary analytic continuation of a particular germ. It obstructs the proposed whole-angular-sphere azimuthal Sobolev construction even before either crossing can be reached. Both families have the same inner-wall obstruction.

# Lemma 4. A genuine inverse obstruction, including the finite kernel projection

Let T(r,theta)=alpha(r,theta)theta be any local radial interpolation with alpha and q=alpha_r nonzero at the point in Lemma 3. In physical radial coordinates, partial_R=q^-1 partial_r and an angular derivative at fixed R becomes its base derivative minus (angular derivative of alpha)/q times partial_r. Therefore the coefficient p of partial_r^2 in the pulled-back Helmholtz operator is
 p=q^-2[1+alpha^-2 grad_S alpha dot grad_S alpha].              (4)
At r=a it is J_t(w)/(rho^2 q^2)=0. Its coefficients in a local real chart are smooth complex functions with bounded derivatives of every fixed order on a sufficiently small closed collar. The original physical PDE has no singularity at this real shell: the degeneracy occurs in its complex-rotated operator.

Here is a direct proof that this is not just failure of a chosen Neumann smallness bound. Put real collar coordinates x=(x_1,x_2,x_3), x_1=r-a>0, centered at the characteristic boundary point. Choose a nonzero C-infinity bump chi supported where 1<x_1<3, |(x_2,x_3)|<1. For h>0 small set
 v_h(x)=chi(x/h) exp(i n_h x_1), n_h=h^-3.
Extend it by zero; its support stays strictly inside the shell, so it satisfies the whole Dirichlet condition. For any fixed integer s>=0 its X_s norm is bounded above and below by fixed positive constants times n_h^2 h^(3/2-s). This follows by differentiating twice in x_1; the leading term -n_h^2 v_h dominates the n_h/h and h^-2 cutoff derivatives. The radial-one/angular-(s+1) and angular-(s+2) terms are smaller by factors 1/(n_h h) and 1/(n_h h)^2. In a smooth angular chart, integer Sobolev norms and their standard chart derivative versions are equivalent with constants independent of h.

Since p(0)=0, |p|<=C h on the support, and derivatives of p of positive order <=s are bounded. In each of the angular derivatives of p partial_1^2 v_h of total order at most s, the term with no derivative on p carries the factor h, and the term with j>=1 derivatives on p gains h^j from the missing cutoff derivatives. Consequently its Y_s norm is <=C h n_h^2 h^(3/2-s). Every mixed second derivative has at most n_h/h+h^-2, and every purely angular or lower-order term is bounded by C(n_h/h+h^-2+n_h+1) before the common h^(3/2-s) factor. Thus
 ||L v_h||_{Y_s}/||v_h||_{X_s} <=C[h+1/(n_h h)+1/(n_h h)^2+1/n_h] ->0. (5)
Normalize u_h=v_h/||v_h||_{X_s}. Then ||u_h||_{L^2}<=C h^s/n_h^2 ->0. The same construction with s=0 gives the asserted H^2-to-L^2 failure, since on this sequence the X_0 and H^2 norms are equivalent. In particular no compact L^2 remainder repairs that estimate.

If a global smooth pullback operator is defined on the fixed shell, let P be its fixed L^2 projection onto ANY finite-dimensional smooth subspace, including the three base eigenfields. Finite dimensionality gives ||P u_h||_{X_s}+||L P u_h||_{Y_s}<=C||u_h||_{L^2}->0. Hence v_h^perp=(I-P)u_h has X_s norm tending to one and ||(I-P)L v_h^perp||_{Y_s}->0. A bounded complemented inverse Y_s->X_s would force its X_s norm to tend to zero, a contradiction. This is an explicit actual-operator high-frequency test; it does not replace the actual source by an arbitrary load when making a claim about the source. We claim failure of the full inverse only. A selected right-hand side, including the actual normal source, may still have an analytic solution.

# Lemma 5. What a surviving actual field must satisfy

Suppose the actual total field has a holomorphic Helmholtz germ at one of the characteristic points and vanishes on its smooth wall germ. With F=r-rho, holomorphic division by this coordinate gives U=F b_tilde. This follows directly by integrating the F derivative of U from F=0, so it makes no meromorphic or nonzero-normal-derivative assumption. The Helmholtz product rule, restricted to F=0, is
 2 grad F dot grad b_tilde+(Delta F)b_tilde=0.                 (6)
Here Delta F=2/r-(Delta_S rho)/r^2. At a characteristic point grad F=n is tangent to the wall. If iota(theta)=rho(theta)theta, the angular vector -grad_S rho/rho^2 maps under D iota to
 -grad_S rho/rho-theta(grad_S rho dot grad_S rho)/rho^2=n,
because grad_S rho dot grad_S rho=-rho^2 there. Therefore n dot grad b_tilde=-rho^-2 grad_S rho dot grad_S b. Multiplying (6) by rho^2 proves the exact trace equation in the statement.

On the real inner wall the outward-shell normal is the negative of the outward obstacle normal. Differentiating U(rho(theta),theta)=0 gives grad U=b[theta-rho^-1 grad_S rho], since b=partial_r U on the wall. Dotting with the inner shell normal and multiplying by the radial graph's area factor yields the actual density relative to dOmega
 gamma=-(rho^2+grad_S rho dot grad_S rho)b.                   (7)
This polynomial identity continues to any common holomorphic germ of geometry and field. It proves gamma=0 on its characteristic locus IF b is holomorphic there. It does not prove continuation of b, nor that the analytically continued source has a nonzero value there. Dividing by the characteristic factor in (7) without this information is precisely an unsupported step.

# Main conclusion, limits and reproduction

Lemmas 1--5 prove the complete selected statement. This new obstruction is stronger than saying that the old sufficient all-width norm bound is large: the ACTUAL complex-rotated principal symbol becomes characteristic on circles every azimuthal path to the affine crossings must cross, and a normalized infinite-frequency sequence refutes the required complemented Sobolev estimate there. The exponential nonzero gap repairs graph collisions but does not remove this distinct inner-wall PDE obstruction.

The first unproved physical implication remains a globally entire incident continuation at nonzero parameter for the actual family (or a justified coupled repair), retaining the prescribed complete W. The inverse obstruction does not refute that implication. A proof for special analytic data or a general angular contour deformation is not supplied. The exact coefficient-one plane remains downstream, with all its moments and the prior local endpoint exclusion retained.

For general fixed original k,d, apply y=k O^T x with O e_z=d as in the carrying construction. Complex azimuth is rotation about d; nullness of the principal symbol and failure of the scaled estimates are invariant under this orthogonal change and positive scaling. Physical radii divide by k. No new restriction on the original obstacle class or incident amplitude is imposed.

Reproduce: run c.py with the already installed interpreter; it executes exact copies of core.py and angle.py and then the new interval calculation. Run n2.py to materialize S/P/req1 with write_bytes. No package installation, model session, numerical cutoff extrapolation or formalization is required. The proof of (5) is an analytic infinite-frequency argument, not a plotted numerical sequence.
'''
put('S.md',S);put('N.md',N)
# Preserve a full raw reproduction log in addition to complete machine-readable certificates.
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
 exec(compile((p/'c.py').read_bytes(),str(p/'c.py'),'exec'),{'__file__':str(p/'c.py'),'__name__':'certificate_replay'})
put('run.log',buf.getvalue())
carrying=(p.parent/'phase_007'/'P.md').read_bytes().decode('utf-8')
put('D.md',carrying)
P=N+'\n\n# Appendix D: complete carrying proof and certificates\n\n'+carrying+'\n\n# Appendix C: new exact certificate source and output\n\n'
for name,lang in [('c.py','python'),('c.json','json')]:
 P+='## '+name+'\n\n```'+lang+'\n'+(p/name).read_bytes().decode('utf-8')+'\n```\n\n'
put('P.md',P)
put('req1.json',json.dumps({'statement':S,'proof':P},ensure_ascii=False,indent=2))
put('bind1.json',json.dumps({'statement_bytes':len(S.encode()),'proof_bytes':len(P.encode()),'S_sha256':hashlib.sha256(S.encode()).hexdigest(),'P_sha256':hashlib.sha256(P.encode()).hexdigest(),'configured_model':'gpt-6-astra','configured_effort':'ultra','backend_identity':'UNVERIFIED','timeout_seconds':3600},indent=2))
print(json.dumps({'statement_bytes':len(S.encode()),'proof_bytes':len(P.encode()),'certificate_assertions':True}))
