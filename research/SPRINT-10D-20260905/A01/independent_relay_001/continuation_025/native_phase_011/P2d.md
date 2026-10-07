# Proof of the actual azimuthal source continuation

## Proof and dependencies
The complete carrying physical construction, full canonical F/core proof and source normalization are in Appendix P below. The preceding phase011 characteristic-barrier statement and its complete proof are included as mathematics, not as an old verdict. We prove the added positive estimate here directly for the ACTUAL source; no theorem about arbitrary loads supplies a global residual solution.

# Lemma A. Complex azimuthal radius control on a fixed Sobolev space

Fix s=4. The smooth canonical velocities are exactly Psi A_R(mu)+Psi_- A_R#(mu). Thus as functions of REAL theta,
 ||v_R(R_lambda theta)||_{H^(s+2)} <= C(|lambda|+|lambda|^-1).
This is an exact two-term identity; taking two ordinary derivatives of these fixed smooth profiles does not create any extra lambda power. A quadratic form theta^T C(t)theta contains only azimuthal orders -2,...,2. Since C(t)=O(t^2) on a fixed parameter disk, its rotated H^(s+2) norm is at most C |t|^2(1+|lambda|+|lambda|^-1+|lambda|^2+|lambda|^-2). With
 tau=|t|(|lambda|+|lambda|^-1),
the two perturbations are bounded by C tau and C tau^2. The affine radii therefore differ from a,b by O(tau) in H^(s+2).

For the exponential-gap construction apply the H^(s+2) Banach-algebra power series to its exponent H=(t(v_b-v_a)+theta^T C_E(t)theta)/(b-a). Its norm is O(tau), so exp H-1=O(tau) including the first two angular derivatives. Hence the SAME radius bounds hold. Both rotated geometries are holomorphic as H^(s+2)-valued functions of lambda in C*. For tau<epsilon sufficiently small, their affine radial interpolation has alpha and alpha_r uniformly close to r and one in these fixed Sobolev norms. In particular neither vanishes on the real fixed shell. The exact pulled-back operator L_lambda differs from L_0 by O(tau) as X_s->Y_s. This follows from the displayed rational coefficient formula in the carrying proof, ordinary Sobolev multiplication, and its first two angular derivatives. Here there is no all-word analytic norm, noncommuting-word estimate or angular width loss.

# Lemma B. Identify the complemented kernel with the actual rotated field

The base complement inverse S_0:Y_s intersect E-perp -> X_s intersect E-perp is bounded by the complete radial spectral proof in Appendix P; E=span(e_x,e_y,e_z), and its L2 projection P commutes with real azimuth rotations. Shrink epsilon so ||S_0(I-P)(L_lambda-L_0)||<1/2. The complemented solutions
 f_j(t,lambda)=e_j-[(I-P)L_lambda|E-perp]^-1(I-P)L_lambda e_j
are uniformly bounded in X_s and holomorphic in lambda on the annulus tau<epsilon. This annulus is connected and contains the unit circle for sufficiently small t.

For |lambda|=1 these are the normalized eigenfields of the genuinely rotated REAL shell. Rotation covariance and the actual kernel dimension three show that their remaining E equations are zero. Their E residuals are holomorphic in lambda and vanish on the unit circle, which has accumulation points in the annulus. The one-variable identity theorem therefore makes them zero throughout the annulus. In particular the complement construction produces the full kernel there, without assuming global analytic continuation of the original field.

On the real shell at lambda=1, express the actual selected pullback field as sum c_j(t) f_j(t,1). Its coefficient vector is P applied to that field, bounded for small t; the full prescribed W and gauge were built into this actual choice. A real rotation acts on E by its three-dimensional degree-one representation M(lambda). Its norm is at most C(|lambda|+|lambda|^-1). For unit lambda, uniqueness of the complemented equation implies that the rotated ACTUAL field equals sum (M(lambda)c(t))_j f_j(t,lambda). Use this formula to define f(t,lambda) in the whole annulus. It is holomorphic there, has X_s norm <=C(|lambda|+|lambda|^-1), and agrees with actual rotation wherever the latter is initially defined. It is not a changed first field or a new eigenfield chosen for each width.

The actual normal densities are obtained from this field by the exact identities
 gamma_a(lambda)=-[rho_a(lambda)^2+grad rho_a(lambda) dot grad rho_a(lambda)] alpha_r(a,lambda)^-1 f_r(a,lambda),
 gamma_b(lambda)=+[rho_b(lambda)^2+grad rho_b(lambda) dot grad rho_b(lambda)] alpha_r(b,lambda)^-1 f_r(b,lambda).
The bilinear squares and opposite signs are essential. The one-dimensional trace estimate f_r at a,b uses f_r,f_rr in L2 H^s. The coefficient factors are uniformly bounded by Lemma A, so these are holomorphic H^s-valued functions bounded by C(|lambda|+|lambda|^-1). For unit lambda they are exactly gamma_R,t(R_lambda theta). The identity theorem identifies their Fourier components, not an assumed all-angle continuation of arbitrary data.

# Lemma C. Exact all-mode weighted moments

Choose once a scaled H^s algebra norm A with identity norm M>=1 and A(fg)<=A(f)A(g). Shrinking epsilon further ensures A(rho_a(lambda)-a)<=a/4 and A(rho_b(lambda)-b)<=b/4 uniformly in the allowed annulus. The binomial series about the CONSTANT radii gives
 A(rho_a^p)<=M a_*^p for every integer p>=0,
 A(rho_b^-p)<=M c_*^-p for every integer p>=1.
The factor M occurs only once: expand about the constant and sum its scalar binomial coefficients. It is not raised to p.

The complete j_l series in the carrying proof gives
 A(j_l(rho_a))<=C a_*^l/E_l.
The exact finite h_l formula, bounded by reversing its finite sum and summing the successive ratios <=c_*/(j+1), gives
 A(h_l(rho_b))<=C(2l-1)!! c_*^-l-1.
All constants are independent of l,t,lambda. Combining with the ACTUAL density bound in Lemma B and the L2 norm of projection yields
 ||Pi_l[j_l(rho_a(lambda))gamma_a(lambda)]||_2<=C(|lambda|+|lambda|^-1)a_*^l/E_l,
 ||Pi_l[h_l(rho_b(lambda))gamma_b(lambda)]||_2<=C(|lambda|+|lambda|^-1)(2l-1)!! c_*^-l-1.

For unit lambda, real rotation covariance identifies the (l,m) coefficient of each bracket with lambda^m times the unrotated coefficient. Both sides are holomorphic functions of lambda; coefficient extraction is a continuous linear functional on H^s. The identity theorem therefore gives this equality throughout the annulus. The harmonic coefficient conjugation in the integral is fixed on the REAL sphere and does not conjugate lambda. Multiplication by the exact Green coefficient i, and E_l=(2l+1)(2l-1)!!, prove both asserted estimates for all m and all l. The derivation estimates the complete products BEFORE projection and retains every signed low-head and high-tail contribution. No cutoff replaces an actual density.

# Lemma D. Domains and the executed limit of this improvement

For real theta the addition theorem gives sum_m |Y_lm(theta)|^2=(2l+1)/(4pi). In the complex azimuth chart Y_lm(R_lambda theta)=lambda^m Y_lm(theta). On every compact r set avoiding zero the full Hankel formula bounds |h_l(r)|<=C_r (2l-1)!! |r|^-l-1. Thus Cauchy--Schwarz over m and Lemma C give a convergent geometric sum in l whenever |r|>a_*; convergence is uniform on compact r,lambda sets and the real sphere. All terms are holomorphic in r and lambda. This continues the actual outgoing series from unit lambda and positive real exterior r to the stated radial-cover domain.

Similarly the complete regular Bessel series bounds |j_l(r)|<=C_r |r|^l/E_l on compact r sets, giving normal convergence of the actual regular series for |r|<c_*. The series is regular also at r=0. These are statements about (r,lambda) for fixed real theta, with uniform control over real theta; they do not assert a larger several-complex-variable domain beyond what the series proves. On the original real exterior the outgoing series is unchanged, so are its radiation condition and far field. Both real whole-wall zero traces and full first derivative remain those of the existing actual construction. The radial deck flip is still not identified with the outgoing sheet.

For a fixed small t, the allowed annulus has outer radius asymptotic to epsilon/|t| and reciprocal inner radius; hence its azimuthal width is log(1/|t|)+O(1). This is a useful positive actual-source estimate in a SINGLE rotation direction. It neither increases the regular radial bound c_* to all radii nor certifies the complete source moments' superexponential decay in l at nonzero t.

The accompanying complete characteristic theorem tests its proposed downstream use. For every sufficiently small real t, ANY whole-sphere rotation path to either affine crossing passes a lambda where the actual inner wall is characteristic and the complemented Sobolev estimate is false. This applies also to the exponential-gap family at that same inner characteristic circle. If a proposed fixed threshold epsilon exceeded the smaller limiting characteristic modulus 0.000448064642896, then for sufficiently small t its claimed full inverse on ALL tau<epsilon would include a characteristic parameter, a contradiction. Our small positive epsilon is not claimed to do that. Enlarging this Neumann/Fredholm Sobolev construction cannot reach the crossings. A particular moment or actual source may extend farther by a method not requiring a full inverse; this theorem does not decide it.

# Main conclusion and proof boundary

Lemmas A--D and the appended COMPLETE characteristic theorem prove the combined selected statement S2. The added estimate applies to the actual normal densities and full moment series, with the complete canonical W and all real physical conditions preserved. Its downstream crossing test fails for a proved actual PDE reason. This is not an all-radius inverse and not globally entire incidence at one nonzero parameter. The original plane remains fixed downstream. The scale/orthogonal transformation for arbitrary original k,d is the one explicitly proved in the carrying packet.

Reproduction: z.py materializes exact S2/P2/req2 with write_bytes and includes complete S/P from req1 as a proof dependency, never its verdict. The fresh core/angle/c arithmetic and logs are already embedded there. No additional finite approximation, installation, model route or external theorem is used in this added analytic proof.


# Appended complete characteristic statement

# Actual canonical inner characteristic barrier to azimuthal Sobolev continuation

## statement
Use the complete canonical F/core first field and the actual affine and exponential-gap six-control families specified and constructed in the carrying proof below. Normalize k=1,d=e_z, a,b the first two positive zeros of j_1. Both families have the SAME inner radius rho_a=a+t v_a, with v_a=Psi A(mu)+Psi_- A#(mu), A(mu)=-G''(mu)/kappa_a, Psi=theta_x+i theta_y, Psi_-=theta_x-i theta_y, mu=theta_z, and # conjugating coefficients. Set A=A(0), B=A'(0). Complex azimuthal rotation R_lambda sends (Psi,Psi_-,mu) to (lambda Psi,lambda^-1 Psi_-,mu), lambda in C*. All bilinear complex metric products below are without conjugation.

There are two nonzero simple characteristic branches w_chi,+/- (t), analytic in t^2 near zero, with limiting moduli respectively in (0.0005243,0.0005245) and (0.0004480,0.0004482). At mu=0 and t lambda exp(i phi)=w_chi(t), the rotated inner wall is smooth at a nonzero radius and its Euclidean complex normal is null. The affine shell gap is nonzero there. These claims hold for every sufficiently small real t!=0, with one common sufficiently small interval. The exponential gap is nonzero by its defining identity, so it has the same inner characteristic points with a regular local radial pullback.

The two actual affine crossing branches from the carrying full signed calculation have |w_cross(t)|>0.004 for sufficiently small t. Consequently every continuous complex-azimuth path lambda(s) starting at 1 and ending at either w_cross(t)/t crosses a circle |lambda|=|w_chi(t)|/|t| on which SOME point of the real angular parameter sphere has characteristic rotated inner wall. This statement concerns uniform continuation of the whole angular sphere, not continuation of an individual spatial germ along an arbitrary complex path.

At each such characteristic point any smooth local radial pullback T(r,theta)=alpha(r,theta)theta with alpha(a,theta)=rho_a(R_lambda theta), alpha and alpha_r nonzero, has zero coefficient of partial_r^2 in the pulled-back Helmholtz operator. It has no local estimate ||u||_{H^2}<=C(||Lu||_{L^2}+||u||_{L^2}) for all smooth functions compactly supported on the shell side near that point. More precisely, in the actual fixed-shell spaces Y_s=L^2_r H^s_theta and X_s with norm ||u_rr||_{Y_s}+||u_r||_{Y_{s+1}}+||u||_{Y_{s+2}}, for every integer s>=0 there are compactly supported smooth u_h with ||u_h||_{X_s}=1, ||Lu_h||_{Y_s}->0 and ||u_h||_{L^2}->0. Thus, whenever the pullback coefficients are defined smoothly on the whole shell, even projection off any fixed finite-dimensional space of smooth functions cannot produce a bounded inverse from Y_s to X_s. If the global pullback is undefined, that continuation method already fails at an earlier point.

Finally, if an ACTUAL holomorphic Helmholtz germ U does extend to one of these wall points and vanishes on that wall, write U=(r-rho)b_tilde and b=b_tilde|wall. Its necessary characteristic trace equation is
 -2 grad_S rho dot grad_S b+(2rho-Delta_S rho)b=0
at the characteristic locus. Its outward-shell inner normal source relative to dOmega, analytically continued from the real wall, is gamma=-(rho^2+grad_S rho dot grad_S rho)b and hence vanishes there if b is holomorphic.

This is a complete obstruction to a uniformly elliptic/Sobolev complex-azimuth inverse along those paths for the ACTUAL two families. It does not assert singularity of their selected fields, failure of their entire-incidence subspace, or original single-plane uniqueness. A special source can survive failure of a full inverse. No global complex radial extension is assumed of an original physical scattered field. The original coefficient-one-plane endpoint remains unproved.


# Appendix P: complete characteristic and carrying proof

# New proof: actual inner geometry, inverse test, and characteristic source compatibility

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


# Appendix D: complete carrying proof and certificates

# Complete carrying proof packet for phase007

Appendix D is reproduced in full; its arithmetic was freshly replayed with identical core.py. No previous response is a premise. Appendix V supplies the new signed certificate. The new proof and main conclusion follow both appendices.

# Appendix D

# Proof of the actual expanding-radius source estimate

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


# Carrying appendix F: complete canonical first-field derivation

Imported carrying derivation with artifact paths remapped to the freshly executed phase004 core. Source phase002 FIRST_ORDER_PROOF.md, through Lemma4; no historical verdict imported. The higher homogeneous-sector certificate is not used.

# Complete first-order plane insertion at two complex-dipole zero spheres

Author candidate, phase 002. RH_MODE=RETHLAS_ONLY. Effective backend identity UNVERIFIED. This is a complete selected auxiliary statement directly relevant to the physical continuation problem. It is not an original single-plane counterexample or uniqueness theorem. Independent verification is pending.

## Hypotheses, conventions, dependencies and reproducibility

Work first at k=1 with d=e_z. Write mu=cos(theta), s=(1-mu^2)^(1/2), and use P_l^m=(-1)^m(1-mu^2)^(m/2) d_mu^m P_l. The spherical Hankel function is h_l=j_l+i y_l. Let a and b be the first two positive roots of j_1, and gamma_R=j_1'(R) for R=a,b. Put q_0(r,mu,phi)=j_1(r)s exp(i phi) and p=exp(i r mu). Both balls are genuine smooth physical auxiliary obstacles with total field q_0 and zero scattered field for the same entire auxiliary incidence q_0. The outward normal is increasing r.

The finite computation in this proof is `core.py`, with actual output `core.json` and raw log `angle.log`, in this same directory. It uses Python's standard-library Decimal directed rounding and Fraction exact rational arithmetic; no numerical library or external model. Run with the already installed interpreter:

```
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe results/c018_original/C018_NATIVE_LEAD_001/phase_004/core.py
```

The source and actual output are appended to the verifier submission, so the finite certificate is part of the proof rather than an unspecified computation. Root locations are certified by interval signs, not accepted from numerical seeds. Every complex division excludes zero. All infinite-tail bounds below are uniform analytic estimates, not fitted residuals.

External formula sources (no external research theorem is imported): NIST Digital Library of Mathematical Functions, paper_id=DLMF, arXiv id=not applicable, formula_ids=10.53.1, 10.53.2, 10.49.1, 10.49.6, https://dlmf.nist.gov/10.53 and https://dlmf.nist.gov/10.49. The complete formulas used are

    j_l(z)=z^l/(2l+1)!! sum_(n>=0) (-z^2/2)^n/[n!(2l+3)(2l+5)...(2l+2n+1)],
    y_l(z)=-z^(-l-1) sum_(n=0)^l (2l-2n-1)!! (z^2/2)^n/n!
           +(-1)^(l+1)z^(-l-1) sum_(n>=l+1) (-z^2/2)^n/[n!(2n-2l-1)!!],
    h_l(z)=(-i)^(l+1)e^(iz)/z sum_(n=0)^l (l+n)!/[n!(l-n)!] (i/(2z))^n.

Negative odd double factorials are defined by (-1)!!=1 and m!!=m(m-2)!!; equivalently (-2v-1)!!=(-1)^v/(2v-1)!!. The formulas concern the same spherical Bessel functions solving z^2 u''+2z u'+[z^2-l(l+1)]u=0, with j_0=sin(z)/z, y_0=-cos(z)/z, and recurrence u_(l+1)=(2l+1)u_l/z-u_(l-1). They follow also by substitution and this recurrence. There is no cylindrical/spherical normalization change. The finite h_l identity follows from the same recurrence and h_0=-i e^(iz)/z. We use these formulas only for positive real z. Thus no complex-sector asymptotic assumption is involved.

# Lemma 1: exact range reduction, including the endpoints

## statement

Let T_m denote outgoing continuation from r=a to r=b in azimuthal order m, so T_m P_l^m=t_l P_l^m, t_l=h_l(b)/h_l(a). Set I_l=Im(t_l). A function W with only orders 0,1,2, order-1 part -q_0, and W-(p-q_0) outgoing satisfies both first-order wall conditions W(R)=-v_R gamma_R s e^(i phi), with smooth real velocities of orders +/-1, if and only if its order-0 inner trace f has the form f=(1-mu^2)g, g smooth on [-1,1], and

    (T_2-conjugate(T_0)) conjugate(f)
       =conjugate(p_b)-conjugate(T_0)conjugate(p_a).                 (1)

Here conjugate(T_0) conjugates the multipliers; it is not T_0. For G smooth modulo degree 0 and 1, put conjugate(f)=K G, K=(1-mu^2)d_mu^2. The complete equation (1) is equivalent, subject to rapid decay, to

    -i c_j I_j H_j + D_j H_(j+2)
       -i(2+c_(j+2))I_(j+2)H_(j+4)=F_j-F_(j+2), j>=0,           (2)
    c_j=j(j-1)/(2j+1),
    D_j=t_(j+2)-conjugate(t_j)+i c_j I_j+i c_(j+2)I_(j+2),
    F_j=(i/2)(-i)^j I_j h_j(a),
    H_j=sum_(l>=j,l=j mod 2)G_l.

The gauge is G_0=G_1=0, or H_0=H_2,H_1=H_3.

## proof

Write the order-0 and order-2 amplitudes as A and B. The wall quotient (A+B e^(2i phi))/(s e^(i phi)) is real exactly when B=conjugate(A). Smooth real velocities of these azimuthal orders have the form s times a smooth function of mu, so A must vanish as s^2 at each pole. Conversely this divisibility makes the velocity smooth as a function of the Cartesian unit vector. At r=b, outgoing propagation gives A_b=p_b+T_0(f-p_a) and B_b=T_2 conjugate(f), which proves (1). There is no gamma_b/gamma_a factor: realness pairs the amplitudes separately on each sphere, and gamma_R is real and nonzero.

Every smooth g has a smooth twice antiderivative G with KG=conjugate(f), unique modulo linear polynomials. KP_l=P_l^2, hence T_2K=KT_0. The Legendre differential equation and the derivative expansion give

    K P_l=-l(l-1)P_l+2 sum_(j<l,l-j even)(2j+1)P_j.              (3)

For completeness, P_l'=sum_(j<l,l-j odd)(2j+1)P_j follows by telescoping P_(j+1)'-P_(j-1)'=(2j+1)P_j. Using mu P_j=[(j+1)P_(j+1)+jP_(j-1)]/(2j+1) yields mu P_l'=l P_l+sum_(j<l,l-j even)(2j+1)P_j. Substitute into KP_l=2mu P_l'-l(l+1)P_l. All operations extend termwise to smooth functions by rapid coefficient decay.

The coefficient-one plane is p_R=sum_(j>=0)(2j+1)i^j j_j(R)P_j, with every j retained. This expansion follows by integrating exp(iR mu) against Rodrigues' formula for P_j and the above convergent j_j series. Direct multiplication gives

    j_j(b)-conjugate(t_j)j_j(a)=i I_j h_j(a).

Indeed multiplying both sides by conjugate(h_j(a)) reduces both to i[y_j(b)j_j(a)-j_j(b)y_j(a)]. Expanding (1) using (3) and dividing by 2(2j+1) gives

    sum_(l>=j+2,l=j mod2)(t_l-conjugate(t_j))G_l
           -i c_j I_j G_j=F_j.                                 (4)

Subtract row j+2 from row j and set G_j=H_j-H_(j+2), obtaining (2). Conversely a rapidly decreasing solution of (2) defines a smooth G this way. The residual of (4) is constant on each parity. It tends to zero because H,G,F tend rapidly to zero and t_j is bounded and tends to zero. Thus both constants vanish. This last step excludes formal nondecaying solutions of the recurrence.

# Lemma 2: complete analytic tail estimates

## statement

For j>=64, the diagonal D_j is nonzero. After setting w_l=16^l/l!, x_j=H_(j+2)/w_(j+2), and dividing row (2) by D_j w_(j+2), the sum of the complex L1 norms of its two offdiagonal coefficients is less than 4*10^(-96). The L1 norm of its right side is less than 10^(-12). These bounds apply to every tail row, without a terminal truncation.

## proof

The bracket signs in the finite certificate give 4<a<4.5 and 7.7<b<8. The roots are uniquely the first two: F(z)=sin(z)-z cos(z) has derivative z sin(z), is positive on (0,pi], is strictly decreasing between pi and 2pi with one zero, and strictly increasing between 2pi and 3pi with one zero. The displayed brackets locate these zeros before 3pi/2 and 5pi/2, respectively. In particular rho=a/b<45/77 and rho>1/2.

Put eta=99/100, U=8/5. For l>=64 and 0<z<=8, the j_l series is alternating with term ratios at most 32/(2l+3)<1, hence

    0<j_l(z)<=z^l/(2l+1)!!.

Normalize -y_l(z) by (2l-1)!! z^(-l-1). Its terms through n=l are positive. The first is 1, the next is at most 32/(2l-1), and all subsequent ratios in this finite part are at most 32/l<=1/2: n(2l+1-2n)>=l for 1<=n<=l. Thus their sum is at most 1+64/(2l-1). The absolute value of the remaining tail is at most

    delta_l = [32^(l+1)/((l+1)!(2l-1)!!)]/[1-64/(6(l+2))].

This follows by bounding its first term and the ratios from the next term onward by 64/[6(l+2)]. Both factors decrease with l, and the certificate verifies delta_64<1/100 by exact fractions. Consequently

    eta(2l-1)!! z^(-l-1) <= N_l(z):=-y_l(z)
                              <= U(2l-1)!! z^(-l-1).            (5)

The upper constant is valid since 1+64/127+1/100<8/5.

Let epsilon_l=(100/99)8^(2l+1)/[(2l-1)!!(2l+1)!!]. Then 0<j_l(z)/N_l(z)<=epsilon_l and epsilon_(l+1)/epsilon_l=64/[(2l+1)(2l+3)]. The exact fraction check gives epsilon_64<10^(-90) and, more sharply, 40000 epsilon_64<4*10^(-96).

Writing u=j_l(a)/N_l(a), v=j_l(b)/N_l(b) yields

    t_l=[N_l(b)/N_l(a)] [(1+uv)+i(v-u)]/(1+u^2).

Thus R_l=Re(t_l)>0, |I_l|<=epsilon_l R_l, and

    R_(l+2)/R_l <= (U/eta)^2 (45/77)^2(1+epsilon_64^2)^2<9/10.

The last strict rational inequality is checked in the script. Also R_l>rho^(l+1)/2. Since the real part of D_l is R_(l+2)-R_l, we have |D_l|>=R_l/10>rho^(l+1)/20. For a complex number |z|_1<=2|z|. Therefore the lower and upper weighted offdiagonal coefficients have L1 norms bounded respectively by

    10 l(l+1)(l+2)epsilon_l/256,
    10(l+6)256 epsilon_(l+2)/[(l+3)(l+4)].                       (6)

Each bound decreases for l>=64, as follows directly on dividing the expression at l+1 by that at l and using the epsilon ratio. Their sum at 64 is less than 40000 epsilon_64. This proves the asserted all-row tail norm bound.

For the forcing, |I_l h_l(a)|<=j_l(b)+[N_l(b)/N_l(a)]j_l(a)<4 b^l/(2l+1)!!, and hence |F_l|<=2b^l/(2l+1)!!. Using (5), rho>1/2, b^2/a<16, and (2l+1)!!>=2^l l! gives

    |(F_l-F_(l+2))/D_l| <=160*8^l/l!.

Convert to complex L1 norm and divide by w_(l+2). The resulting bound is (5/4)(l+1)(l+2)2^(-l), decreasing for l>=64 and less than 10^(-12) there. This proves the lemma.

# Lemma 3: finite core certificate and infinite inverse

## statement

Equation (2) has a solution with sup_(j>=0)|H_(j+2)/w_(j+2)|_1 finite. It is unique in that weighted space. All coefficients in Lemma 1 therefore solve the complete range equation.

## proof

Use the complex L1 norm and the supremum norm on sequences. Split rows and unknowns at J=64. Let B be the normalized finite tridiagonal block on rows 0,...,63, separately on the two parities; C its coupling to the tail; L the tail coupling to this core; and E the offdiagonal operator within the tail. The first lower coefficients vanish because c_0=c_1=0. The normalized operator is

    [ B  C ]
    [ L I+E].

The certificate isolates a,b with signed interval endpoints of width 2*10^(-75). Approximate Newton values are used only to select the intervals; acceptance uses interval evaluation of sin(z)-z cos(z). The sin/cos Taylor polynomials have 180 terms and remainder intervals +/-10^(-250), justified by 8^361/361! and 8^360/360! <10^(-250). The j_l series has 300 terms and relative remainder +/-10^(-280), justified by 2(32/3)^300/300!<10^(-280). The y_l values use the exact three-term recurrence from y_0,y_1. At l=1 the exact root condition sets j_1=0. All other arithmetic is directed interval arithmetic. For complex reciprocal z^-1=conjugate(z)/(Re(z)^2+Im(z)^2), the squared modulus interval must have positive lower endpoint.

The Thomas elimination is performed on each parity block. If ell_j,u_j are the normalized offdiagonals, the pivot is 1-ell_j c_previous, c_j=u_j/pivot. Every pivot excludes zero. For arbitrary unit sup-norm right side, a forward upper bound obeys beta_j=|pivot^-1|_1(1+|ell_j|_1 beta_previous), and backward bounds obey xi_j=beta_j+|c_j|_1 xi_next. Taking the largest xi gives a rigorous operator norm bound for B^-1. The script applies these inequalities with outward rounding; it does not infer invertibility from a residual.

The actual output certifies

    ||B^-1|| <20324,
    ||C|| <7*10^(-103),
    ||L|| <5*10^(-100),
    ||E|| <=40000 epsilon_64 <4*10^(-96),
    max(||B^-1||||C||, ||L||+40000 epsilon_64) <4*10^(-96).

The last bound is also computed with exact fraction/interval values, so it is not a sum of rounded displayed caps. Preconditioning by diag(B^-1,I) produces identity plus an operator of norm less than 4*10^(-96), invertible by the convergent geometric series in the bounded-sequence Banach space. Lemma 2 places the full forcing in that space, and the finite forcing is finite. Thus the solution exists and is unique.

The actual solution of the finite block is interval enclosed as well. If M=||B^-1||, C0=||C||, L0=||L||, q=40000 epsilon_64, and z0 is the finite solution, then

    ||x_core|| <=[||z0||+M C0*10^(-12)/(1-q)]/[1-M C0 L0/(1-q)],
    ||x_tail|| <=[10^(-12)+L0||x_core||]/(1-q),
    ||x_core-z0|| <=M C0||x_tail||.

The output includes enclosures for every H_2 through H_65 with this last correction. Their detailed values are not needed for existence. Factorial decay gives rapid decay of H,G and of all differentiated angular expansions. Lemma 1 then recovers the original infinite equations, not merely the differenced ones.

# Lemma 4: reconstruction of both whole physical boundary traces

## statement

The solution of Lemma 3 reconstructs smooth real velocities on both complete spheres and a Helmholtz field W with W-(p-q_0) outgoing, satisfying both full first-order wall equations including the two critical poles on each sphere.

## proof

Set G_j=H_j-H_(j+2) for j>=2, G_0=G_1=0, G=sum G_j P_j, and f=conjugate(KG). Define

    A(r,mu)=p(r,mu)+sum_(l>=0) [(f_l-(2l+1)i^l j_l(a))/h_l(a)] h_l(r)P_l(mu),
    B(r,mu)=sum_(l>=2) G_l [h_l(r)/h_l(a)]P_l^2(mu),
    W=-q_0+A+B exp(2i phi).                                    (7)

Here f_l=conjugate(-l(l-1)(H_l-H_(l+2))+2(2l+1)H_(l+2)). The formulas retain the full coefficient-one plane. By the exact range equation, A_a=f, B_a=conjugate(f) and A_b=conjugate(B_b). Let f_R=A_R. At a, f_a=s^2 conjugate(G''); at b, B_b=K(T_0G), so f_b=s^2 conjugate((T_0G)''). Both g_R=f_R/s^2 extend smoothly to the endpoints.

The required real velocities are

    v_R=-2 Re(f_R exp(-i phi))/(gamma_R s)
       =-2[theta_1 Re(g_R)+theta_2 Im(g_R)]/gamma_R.             (8)

The second expression is a smooth function of the Cartesian unit vector and proves pole regularity without deleting the critical poles. It gives W_R=-v_R gamma_R s exp(i phi) on the whole sphere. Both root derivatives are nonzero by the strict derivative of sin(z)-z cos(z) at the roots.

We verify the field, not just its formal trace. Lemma 3 implies |G_l| and |f_l| are bounded by a polynomial in l times 16^l/l!. The plane coefficients have factorial decay by the j_l series. The exact finite h_l polynomial gives, for fixed r>0,

    |h_l(r)|<= e^r(2l-1)!! r^(-l-1).

Indeed reverse its coefficient order: the coefficient at n-1 divided by that at n, after the factor r, is at most r/(l-n+1); summing yields e^r times the last coefficient. Divide by the lower bound (5) for |h_l(a)| to obtain |h_l(r)/h_l(a)|<=C(a/r)^(l+1) on each compact positive radial interval. Derivatives add only polynomial and fixed exponential factors. Angular polynomial derivatives likewise have at most polynomial factors of l on the sphere. Thus all series in (7) and all their derivatives converge on every compact subset of r>0, in particular up to both whole walls. Each is a Helmholtz series, hence solves the equation there.

For radiation, write h_l(r)=(-i)^(l+1)e^(ir)Q_l(r)/r. For r>=1 the same reversed-coefficient argument gives |Q_l(r)|<=e(2l-1)!! and |Q_l'(r)|<=e l(2l-1)!!/r^2. The outgoing coefficients in (7) multiplied by (2l-1)!!, any fixed exponential in l, and any polynomial in l are summable, by the factorial coefficient bounds and (5). The spherical angular harmonics and their derivatives can be bounded by such factors. We may consequently sum the r^-1 outgoing far fields uniformly, and sum (partial_r-i) of the series with bound O(r^-2). This is the outgoing Sommerfeld condition, with its usual uniform angular meaning. The outgoing correction is therefore an actual smooth Helmholtz field, not a finite expansion or formal germ.



# Carrying appendix: fresh finite-core source and complete actual output

```python
"""Directed-rounding finite core and exact-rational tail certificate.
Python standard library only. This is NOT an original-obstacle solution.
All Decimal interval operations enclose their exact real operations.
"""
from decimal import Decimal as D, localcontext, getcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
getcontext().prec=110
BASE=Path(__file__).resolve().parent
if not str(BASE).startswith(chr(92)*2+'?'+chr(92)): BASE=Path(chr(92)*2+'?'+chr(92)+str(BASE))
def down(fn):
    with localcontext() as c:c.rounding=ROUND_FLOOR; return +fn()
def up(fn):
    with localcontext() as c:c.rounding=ROUND_CEILING; return +fn()
class R:
    def __init__(self,lo=0,hi=None):
        if isinstance(lo,R):self.lo,self.hi=lo.lo,lo.hi;return
        self.lo=D(lo);self.hi=D(lo if hi is None else hi)
        assert self.lo<=self.hi
    def __add__(self,o):
        o=R(o);return R(down(lambda:self.lo+o.lo),up(lambda:self.hi+o.hi))
    __radd__=__add__
    def __neg__(self):return R(self.hi.copy_negate(),self.lo.copy_negate())
    def __sub__(self,o):return self+-R(o)
    def __rsub__(self,o):return R(o)+-self
    def __mul__(self,o):
        o=R(o)
        return R(min(down(lambda:a*b) for a in (self.lo,self.hi) for b in (o.lo,o.hi)),
                 max(up(lambda:a*b) for a in (self.lo,self.hi) for b in (o.lo,o.hi)))
    __rmul__=__mul__
    def inv(self):
        assert self.lo>0 or self.hi<0,("division contains zero",self.ser())
        return R(down(lambda:1/self.hi),up(lambda:1/self.lo))
    def __truediv__(self,o):return self*R(o).inv()
    def __rtruediv__(self,o):return R(o)*self.inv()
    def sq(self):
        lo=D(0) if self.lo<=0<=self.hi else min(down(lambda:self.lo*self.lo),down(lambda:self.hi*self.hi))
        return R(lo,max(up(lambda:self.lo*self.lo),up(lambda:self.hi*self.hi)))
    def norm(self):return max(abs(self.lo),abs(self.hi))
    def ser(self):return [str(self.lo),str(self.hi)]
class C:
    def __init__(self,re=0,im=0):
        if isinstance(re,C):self.re,self.im=re.re,re.im;return
        self.re,self.im=R(re),R(im)
    def __add__(self,o):
        o=C(o);return C(self.re+o.re,self.im+o.im)
    __radd__=__add__
    def __neg__(self):return C(-self.re,-self.im)
    def __sub__(self,o):return self+-C(o)
    def __rsub__(self,o):return C(o)+-self
    def __mul__(self,o):
        o=C(o);return C(self.re*o.re-self.im*o.im,self.re*o.im+self.im*o.re)
    __rmul__=__mul__
    def conj(self):return C(self.re,-self.im)
    def inv(self):
        den=self.re.sq()+self.im.sq()
        assert den.lo>0,("complex zero denominator",self.ser())
        return C(self.re/den,-self.im/den)
    def __truediv__(self,o):return self*C(o).inv()
    def norm(self):return up(lambda:self.re.norm()+self.im.norm())
    def ser(self):return {"re":self.re.ser(),"im":self.im.ser()}
I=C(0,1)
def rat(f):
    f=F(f);return R(f.numerator)/f.denominator
def df(n):
    ans=1
    for j in range(n,0,-2):ans*=j
    return ans
def sincos(x):
    x=R(x);sx=st=x;cx=ct=R(1);xx=x*x
    for m in range(1,180):
        st=st*(-xx)/((2*m)*(2*m+1))
        ct=ct*(-xx)/((2*m-1)*(2*m))
        sx=sx+st;cx=cx+ct
    rem=R("-1e-250","1e-250")
    return sx+rem,cx+rem
assert F(8**361,factorial(361))<F(1,10**250)
assert F(8**360,factorial(360))<F(1,10**250)
def point_sincos(x):
    sx=st=x;cx=ct=D(1)
    for m in range(1,220):
        st*=-x*x/D(2*m*(2*m+1));ct*=-x*x/D((2*m-1)*2*m)
        sx+=st;cx+=ct
    return sx,cx
def root(seed):
    x=D(seed)
    for _ in range(15):
        s,c=point_sincos(x);x-=(s-x*c)/(x*s)
    eps=D("1e-75")
    lo=down(lambda:x-eps);hi=up(lambda:x+eps)
    def val(y):
        s,c=sincos(R(y));return s-R(y)*c
    fl,fh=val(lo),val(hi)
    assert (fl.lo>0 and fh.hi<0) or (fl.hi<0 and fh.lo>0)
    return R(lo,hi),{"bracket":[str(lo),str(hi)],"F_left":fl.ser(),"F_right":fh.ser()}
a,ar=root("4.49");b,br=root("7.725")
assert D(4)<a.lo<a.hi<D("4.5")
assert D("7.7")<b.lo<b.hi<D(8)
def jy(x,nmax):
    s,c=sincos(x)
    ys=[-c/x,-c/(x*x)-s/x]
    for n in range(1,nmax):ys.append((2*n+1)*ys[-1]/x-ys[-2])
    js=[];pref=R(1)
    for n in range(nmax+1):
        if n:pref=pref*x/(2*n+1)
        term=total=R(1)
        for m in range(1,300):
            term=term*(-x*x)/(2*m*(2*n+2*m+1));total=total+term
        js.append(pref*(total+R("-1e-280","1e-280")))
    js[1]=R(0) # exactly sin(x)-x cos(x)=0 by definition of both isolated roots
    return js,ys
assert F(32**300,factorial(300)*3**300)*2<F(1,10**280)
J=64
ja,ya=jy(a,J+5);jb,yb=jy(b,J+5)
t=[C(jb[l],yb[l])/C(ja[l],ya[l]) for l in range(J+6)]
t[1]=C(yb[1]/ya[1],0)
cj=lambda j:rat(F(j*(j-1),2*j+1))
fj=[I/2*[C(1),-I,C(-1),I][j%4]*C(t[j].im)*C(ja[j],ya[j]) for j in range(J+6)]
w=[rat(F(16**l,factorial(l))) for l in range(J+8)]
lo=[];upper=[];rhs=[];diag=[]
for j in range(J+2):
    dj=t[j+2]-t[j].conj()+I*cj(j)*C(t[j].im)+I*cj(j+2)*C(t[j+2].im)
    dj.inv() # certified nonzero
    diag.append(dj)
    lo.append((-I*cj(j)*C(t[j].im)/dj)*C(w[j]/w[j+2]))
    upper.append((-I*(2+cj(j+2))*C(t[j+2].im)/dj)*C(w[j+4]/w[j+2]))
    rhs.append((fj[j]-fj[j+2])/dj/C(w[j+2]))
core=[C() for _ in range(J)];inv_norm=D(0);pivots=[]
for parity in (0,1):
    rows=list(range(parity,J,2));cp=[];yp=[];ybounds=[]
    for n,j in enumerate(rows):
        pivot=C(1) if n==0 else C(1)-lo[j]*cp[-1]
        ip=pivot.inv()
        yp.append((rhs[j] if n==0 else rhs[j]-lo[j]*yp[-1])*ip)
        cp.append(upper[j]*ip if n+1<len(rows) else C(0))
        bound=ip.norm() if n==0 else up(lambda:(1+lo[j].norm()*ybounds[-1])*ip.norm())
        ybounds.append(bound)
        pivots.append({"row":j,"pivot":pivot.ser(),"inverse_l1_bound":str(ip.norm())})
    xx=C();xn=D(0)
    for n in range(len(rows)-1,-1,-1):
        xx=yp[n]-cp[n]*xx;core[rows[n]]=xx
        xn=up(lambda:ybounds[n]+cp[n].norm()*xn)
        inv_norm=max(inv_norm,xn)
Cnorm=max(upper[J-2].norm(),upper[J-1].norm())
Lnorm=max(lo[J].norm(),lo[J+1].norm())
# Exact all-order analytic constants, proved in the accompanying markdown.
eta,U=F(99,100),F(8,5)
deltaY=F(32**(J+1),factorial(J+1)*df(2*J-1))/(1-F(64,6*(J+2)))
eps=F(100,99)*F(8**(2*J+1),df(2*J-1)*df(2*J+1))
assert deltaY<F(1,100)
assert 1+F(64,127)+F(1,100)<U
assert eps<F(1,10**90)
rho_upper=F(45,77)
Re_ratio=(U/eta)**2*rho_upper**2*(1+eps*eps)**2
assert Re_ratio<F(9,10)
q=F(40000)*eps # L1 norm upper for every factorially weighted tail row
assert q<F(1,10**85)
Btail=F(1,10**12)
source_at_J=F(5,4)*(J+1)*(J+2)*F(1,2**J) # complex L1 norm, not just modulus
assert source_at_J<Btail
qD=rat(q).hi;Bt=rat(Btail).hi
MC=up(lambda:inv_norm*Cnorm)
block_delta=max(MC,up(lambda:Lnorm+qD))
assert block_delta<D("0.01")
x0=max(z.norm() for z in core)
den_interval=R(1)-R(MC)*R(Lnorm)/(R(1)-R(qD))
den=den_interval.lo
assert den>0
xcore=((R(x0)+R(MC)*R(Bt)/(R(1)-R(qD)))/R(den)).hi
xtail=((R(Bt)+R(Lnorm)*R(xcore))/(R(1)-R(qD))).hi
core_error=(R(MC)*R(xtail)).hi
core_exact=[]
for j,z in enumerate(core):
    err=R(-core_error,core_error)
    core_exact.append(C(z.re+err,z.im+err)*C(w[j+2]))
assert inv_norm<D(20324) and Cnorm<D('7e-103') and Lnorm<D('5e-100')
assert qD<D('4e-96') and block_delta<D('4e-96')
assert xtail<D('2e-12')
report={'scope':'Fresh finite-core and analytic-tail computation supporting the NEW nodal-angle invariant; no new first-order theorem is claimed','a':ar,'b':br,'J':J,'core_inverse_l1_bound':str(inv_norm),'core_to_tail':str(Cnorm),'tail_to_core':str(Lnorm),'tail_row_bound':str(qD),'block_bound':str(block_delta),'weighted_tail_solution_bound':str(xtail),'core_correction_bound':str(core_error),'H':[{'l':j+2,'enclosure':z.ser()} for j,z in enumerate(core_exact)],'pivots':pivots,'all_assertions_passed':True}
(BASE/'core.json').write_bytes(json.dumps(report,indent=2).encode('utf-8'))
print('fresh core and analytic tail: all assertions passed')

```

```json
{
  "scope": "Fresh finite-core and analytic-tail computation supporting the NEW nodal-angle invariant; no new first-order theorem is claimed",
  "a": {
    "bracket": [
      "4.4934094579090641753078809272803220822155838722900408028958239619269503145961040987290578094558796915217692197",
      "4.4934094579090641753078809272803220822155838722900408028958239619269503145981040987290578094558796915217692197"
    ],
    "F_left": [
      "4.38610522054047869514830270354050274E-75",
      "4.38610522054047869514830270354059055E-75"
    ],
    "F_right": [
      "-4.38610522054047869514830270354058498E-75",
      "-4.38610522054047869514830270354050388E-75"
    ]
  },
  "b": {
    "bracket": [
      "7.7252518369377071641950689330629866263781593046107911866493282167296450016816888161845048457406957869727777167",
      "7.7252518369377071641950689330629866263781593046107911866493282167296450016836888161845048457406957869727777167"
    ],
    "F_left": [
      "-7.66133121396682554514366744402314331E-75",
      "-7.66133121396682554514366744401870014E-75"
    ],
    "F_right": [
      "7.66133121396682554514366744401925044E-75",
      "7.66133121396682554514366744402293800E-75"
    ]
  },
  "J": 64,
  "core_inverse_l1_bound": "20323.503481850152941088035726390523170813076301267735351044457990142013367881389433615322733880016016077587383",
  "core_to_tail": "6.2827967435904836294060189009475094239263146573107893628116434981347190370253853568195866914835688615515220989E-103",
  "tail_to_core": "4.9272705994499725477285507444965155598112815816844184709961787986831385088687512794419066491373569743951772432E-100",
  "tail_row_bound": "3.6374452150708317985573796657624572757839990512066769160874489070382618480708654459579241756170576926835767816E-96",
  "block_bound": "3.6379379421307767958121525208369069273399801793648453579345485249181301619217523210858683662819714283810162994E-96",
  "weighted_tail_solution_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005140843605852750469E-12",
  "core_correction_bound": "1.2768844149411799661052852222799638480607577325813222436535419190028326906059309205528500291287684751787673521E-110",
  "H": [
    {
      "l": 2,
      "enclosure": {
        "re": [
          "0.054360237142534001449678818131628253257617999649000371428914988604207761046990682994789353441988782311588938745",
          "0.054360237142534001449678818131628253257617999649000371428914988604210463742711598380049855919273245476108498791"
        ],
        "im": [
          "0.079186989935420964160924378724421955378620213739343803791559930807233999720952965398909298420064528103172686890",
          "0.079186989935420964160924378724421955378620213739343803791559930807236719004130875988780350450590682423190820116"
        ]
      }
    },
    {
      "l": 3,
      "enclosure": {
        "re": [
          "0.020710409606540376153053305111765962409224569964665045320539085753401605756227700928887212168964701689717491300",
          "0.020710409606540376153053305111765962409224569964665045320539085753402309562129178921211535178342385962515353003"
        ],
        "im": [
          "-0.024402235956030593019443066512984138638875267537310810552859016233400270222116196734710036133203683788188702089",
          "-0.024402235956030593019443066512984138638875267537310810552859016233399586494298084309348357704645964398142837557"
        ]
      }
    },
    {
      "l": 4,
      "enclosure": {
        "re": [
          "-0.036317793746471614798319608775572029465254189944460652682817906524345845236515235323470810168103392631808434020",
          "-0.036317793746471614798319608775572029465254189944460652682817906524345038546770651897940290960585085352215780979"
        ],
        "im": [
          "0.0045614718952098120501431169588965487190221798077073404311563039015250122575878302296416075149888274456243374982",
          "0.0045614718952098120501431169588965487190221798077073404311563039015258437455688750397511249375629508134002665363"
        ]
      }
    },
    {
      "l": 5,
      "enclosure": {
        "re": [
          "0.028879524156158321125005391184465740094564953389377090891424972245401413137248625498764747020991032779407260578",
          "0.028879524156158321125005391184465740094564953389377090891424972245401801589975549384130519369598243088292346610"
        ],
        "im": [
          "0.022830141190763399521392001001820809318281270635077575835290512104866310904095333611367626373276126139384053177",
          "0.022830141190763399521392001001820809318281270635077575835290512104866679648105935445394399679824857925822204868"
        ]
      }
    },
    {
      "l": 6,
      "enclosure": {
        "re": [
          "0.0027053462492322521510613780625278602130437550439274790138356272042634034144710725047371822313866433129531113191",
          "0.0027053462492322521510613780625278602130437550439274790138356272042638860632065368533763613884208906466692180367"
        ],
        "im": [
          "-0.027963190415240266158058241073083702947137914144044387825627176530107332601524106723755559507715772463719404573",
          "-0.027963190415240266158058241073083702947137914144044387825627176530106819200213027971186658846894412652314625154"
        ]
      }
    },
    {
      "l": 7,
      "enclosure": {
        "re": [
          "-0.033579087540356289234135913682055626874530891126406720851755413550738182255639982298285026257034793141466558825",
          "-0.033579087540356289234135913682055626874530891126406720851755413550737904209703633164739062551959970180276530802"
        ],
        "im": [
          "-0.013369740473515386744637274961475668843993391854384538037593116188557346265425729987482619081812425678442201606",
          "-0.013369740473515386744637274961475668843993391854384538037593116188557101487035606068175712617620682645835091143"
        ]
      }
    },
    {
      "l": 8,
      "enclosure": {
        "re": [
          "-0.025117209178905908544117359327274800059798106564968511349786531352796228194611738456159669973464811364391936615",
          "-0.025117209178905908544117359327274800059798106564968511349786531352795845479189430219843097941365820827083746116"
        ],
        "im": [
          "0.10148618328169343645594201854284740113707416787079458766631828955354322392812446963311265894801035355270455433",
          "0.10148618328169343645594201854284740113707416787079458766631828955354366838440429543879660153932245444981140097"
        ]
      }
    },
    {
      "l": 9,
      "enclosure": {
        "re": [
          "0.25566598468328865207831096785494915872062472849529740541538905611208432395476170037918369539334082990802127207",
          "0.25566598468328865207831096785494915872062472849529740541538905611208464882235777427931367213698645561577783254"
        ],
        "im": [
          "-0.041967629444938212356787134585999173898291137273390600182551691321882019864980612523538976666170135712504250256",
          "-0.041967629444938212356787134585999173898291137273390600182551691321881727046414142474261134785971118602411899232"
        ]
      }
    },
    {
      "l": 10,
      "enclosure": {
        "re": [
          "-0.31272374446275622763551344666569410827697188983231564522000022968055853806443983405028187727758090598145224077",
          "-0.31272374446275622763551344666569410827697188983231564522000022968055797809153551351720850822820058068983384401"
        ],
        "im": [
          "-0.48037594681158065469131814815704118168270952481912064131171334843132919058202371999012595230981303431733398321",
          "-0.48037594681158065469131814815704118168270952481912064131171334843132862611940846352539958396413546329941155981"
        ]
      }
    },
    {
      "l": 11,
      "enclosure": {
        "re": [
          "-0.50058041922706902173940553097895602533899135505346047184997394953780625490547928187030734293466189954460631286",
          "-0.50058041922706902173940553097895602533899135505346047184997394953780579485580067153425262591222824570218434037"
        ],
        "im": [
          "0.87057620544922318068414751152584867824816305589646296824113051991551529596949104150676554515582721357580726915",
          "0.87057620544922318068414751152584867824816305589646296824113051991551621388274925066740229879914735816274026686"
        ]
      }
    },
    {
      "l": 12,
      "enclosure": {
        "re": [
          "1.0880021811312907831724490994896722538623361279152813296274169912935691580036260776089758620873313172142952061",
          "1.0880021811312907831724490994896722538623361279152813296274169912935707007094768746787412845591192860796688935"
        ],
        "im": [
          "0.19770637910671498540082351912335091947377523636439107023389499202770183045604108986707211654009166755688971319",
          "0.19770637910671498540082351912335091947377523636439107023389499202770210178397244012759522236532937040433800416"
        ]
      }
    },
    {
      "l": 13,
      "enclosure": {
        "re": [
          "0.046825152118246039241489968559843225109420564089634656330076047155870651073342927412553259568594706435287512163",
          "0.046825152118246039241489968559843225109420564089634656330076047155870741185887259567431650537961704695572267674"
        ],
        "im": [
          "-0.90188858733697478003204212241107717154237154639111965460595622113831565360557821198141422869073783678731922992",
          "-0.90188858733697478003204212241107717154237154639111965460595622113831402601505496025550159107113138766217599640"
        ]
      }
    },
    {
      "l": 14,
      "enclosure": {
        "re": [
          "-0.60974563710384776451853530851830231367095402747374859264202507989014167547233335587270398438731248702995803053",
          "-0.60974563710384776451853530851830231367095402747374859264202507989014027307106432657032531991126238273756570337"
        ],
        "im": [
          "-0.0066070727200860974618697177626917769528113497057403868802537209707681598011874834904684617749446560272382222495",
          "-0.0066070727200860974618697177626917769528113497057403868802537209707681410129545418583789500880396951009832587086"
        ]
      }
    },
    {
      "l": 15,
      "enclosure": {
        "re": [
          "-0.00058670581579169648063301450602939719361961080072691925224237554143904141070608465416237367874260309143768989988",
          "-0.00058670581579169648063301450602939719361961080072691925224237554143903918971620520238451373154434038291928621565"
        ],
        "im": [
          "0.35956013702625004611324862637495202667254140487925725836268175410175761082000789453818371090589288904443787080",
          "0.35956013702625004611324862637495202667254140487925725836268175410175863847184590214723559421886040619633702189"
        ]
      }
    },
    {
      "l": 16,
      "enclosure": {
        "re": [
          "0.19096206453876306180530316809156136868208925820922659334939677620044261735173883911191196792652374150333711472",
          "0.19096206453876306180530316809156136868208925820922659334939677620044327280944222036374047534923525861966404744"
        ],
        "im": [
          "0.000036840646039093113620548093333321589241861131089783229719180533201912260149823379610154220731939025572839510091",
          "0.000036840646039093113620548093333321589241861131089783229719180533201912437562855658231014225455103500378140780793"
        ]
      }
    },
    {
      "l": 17,
      "enclosure": {
        "re": [
          "0.0000017358144104822916239879386624792872211011450624693970932964143436061416889108847784741516785515151666093751160",
          "0.0000017358144104822916239879386624792872211011450624693970932964143436061519504576716474202096309472553063819270261"
        ],
        "im": [
          "-0.092697738281882117940131018715881717875620425910537563436947409418610560133993295241513398624364640299095164851",
          "-0.092697738281882117940131018715881717875620425910537563436947409418610188289826608128232433920811195194642534426"
        ]
      }
    },
    {
      "l": 18,
      "enclosure": {
        "re": [
          "-0.041531372388582308536467399382568141408321948140981454168522116631143785206494002153538989111149236933929546028",
          "-0.041531372388582308536467399382568141408321948140981454168522116631143594598394396811425447676539139605303893364"
        ],
        "im": [
          "-6.3733780303889700331351895973570541483140858319046388417194096325752457636727721259698932539800779838315041031E-8",
          "-6.3733780303889700331351895973570541483140858319046388417194096325752009125074973256031007123343386918758114375E-8"
        ]
      }
    },
    {
      "l": 19,
      "enclosure": {
        "re": [
          "-1.8675101724917929342992137782902281079622056351485034034635825616130934026412130645221961941948583343414183822E-9",
          "-1.8675101724917929342992137782902281079622056351485034034635825616130781346485155440893410683950958252710763575E-9"
        ],
        "im": [
          "0.017301883947278514610161419666378994639714507585286590234599598692037173315546673651904004129170846298291142016",
          "0.017301883947278514610161419666378994639714507585286590234599598692037262638675808759477490849017246877826345042"
        ]
      }
    },
    {
      "l": 20,
      "enclosure": {
        "re": [
          "0.0067422658498856912927672069256962589872392868776443703873852596667249938708909222249924794526578143345219361507",
          "0.0067422658498856912927672069256962589872392868776443703873852596667250324873010738738516252175962224283256854353"
        ],
        "im": [
          "4.4479194131447434046287278538110092762968453236307179286307914722564664989683649058029975738940074496133577923E-11",
          "4.4479194131447434046287278538110092762968453236307179286307914722565079320601182061743027296053092466892096041E-11"
        ]
      }
    },
    {
      "l": 21,
      "enclosure": {
        "re": [
          "8.7423971488368672239389306655010928203233071030046072991869194571739616372054547103939933388118502145287722407E-13",
          "8.7423971488368672239389306655010928203233071030046072991869194571740529694262974709030683180114792682349273754E-13"
        ],
        "im": [
          "-0.0024697429709789893604937491228965700879392055481811375977356302523454650318834127682406467988054202711975670209",
          "-0.0024697429709789893604937491228965700879392055481811375977356302523454495175966962871435882660816444388623147640"
        ]
      }
    },
    {
      "l": 22,
      "enclosure": {
        "re": [
          "-0.00085396197766607470520066493950902265295996677963605747740030872167555614372563934961178328854083083018267167993",
          "-0.00085396197766607470520066493950902265295996677963605747740030872167555031666256803855847188497307970953786883022"
        ],
        "im": [
          "-1.4363573677876529659165736283324125277189548483039831250283984707192817721244887523148458483292714836982505604E-14",
          "-1.4363573677876529659165736283324125277189548483039831250283984707192651615785677264857516528479677341554550842E-14"
        ]
      }
    },
    {
      "l": 23,
      "enclosure": {
        "re": [
          "-1.9946488709727102440292178329103057971062458370733967294942224280684162716297890614363884724276457921067163682E-16",
          "-1.9946488709727102440292178329103057971062458370733967294942224280683910155098333106541436337777219863076958419E-16"
        ],
        "im": [
          "0.00027971783911038293945373691553815481160263242696938871533891984325300414508402314652858629718331403666424595157",
          "0.00027971783911038293945373691553815481160263242696938871533891984325300620150313424250376435149982620927363142470"
        ]
      }
    },
    {
      "l": 24,
      "enclosure": {
        "re": [
          "0.000087066418887715752781980222562894668577510036856555812452914735638703510765065410072890831856995268318508913301",
          "0.000087066418887715752781980222562894668577510036856555812452914735638704195590291194787945245554412738053444520664"
        ],
        "im": [
          "2.3640170438366956462463783710990052664021936614460464556492148768898821490634036121238526600181235832685140335E-18",
          "2.3640170438366956462463783710990052664021936614460464556492148768899146213145820027429076210116594019849665953E-18"
        ]
      }
    },
    {
      "l": 25,
      "enclosure": {
        "re": [
          "2.4117519291203503111229723068651348924961602028590145603181703142897123521251177838796195756885912977740139157E-20",
          "2.4117519291203503111229723068651348924961602028590145603181703142897480076007142484580045434253358539108769531E-20"
        ],
        "im": [
          "-0.000025823966931996373274116640808323553847384729328104094516214001495184735385184178038958161809107886125956979681",
          "-0.000025823966931996373274116640808323553847384729328104094516214001495184519381614096184618437823114380328743210879"
        ]
      }
    },
    {
      "l": 26,
      "enclosure": {
        "re": [
          "-0.0000073164027888954691681418852478034368838875712971315450071242056879793356455285614801088304794770099468840486037",
          "-0.0000073164027888954691681418852478034368838875712971315450071242056879792709078833613963505191304050344574154871026"
        ],
        "im": [
          "-2.1341528005796921285554409694871201520862623828332042501606821241211626016828153431901575996697913864823968437E-22",
          "-2.1341528005796921285554409694871201520862623828332042501606821241211288730755875431765258871675342702454598933E-22"
        ]
      }
    },
    {
      "l": 27,
      "enclosure": {
        "re": [
          "-1.6493141350505448792547499250750881155996157749642157954205585860119316462638692837542266400133001015873423556E-24",
          "-1.6493141350505448792547499250750881155996157749642157954205585860119039452765030303730618752856353680152500664E-24"
        ],
        "im": [
          "0.0000019843811412112461423596152357133862971639201644218045328619461386668154782020850741898202289279909150315674316",
          "0.0000019843811412112461423596152357133862971639201644218045328619461386668339667151627282440638865198626355857811063"
        ]
      }
    },
    {
      "l": 28,
      "enclosure": {
        "re": [
          "5.1625343081569018448674286736577873939104753621279374079442103582606861871513057364743318581456136951587801012E-7",
          "5.1625343081569018448674286736577873939104753621279374079442103582607366291227301392170105981602912511589889395E-7"
        ],
        "im": [
          "1.1200909939177855741515410146478346233438076813630854521167318810400657133669706759591316549706790198002320541E-26",
          "1.1200909939177855741515410146478346233438076813630854521167318810400856031112870280562686848182975521654475401E-26"
        ]
      }
    },
    {
      "l": 29,
      "enclosure": {
        "re": [
          "6.7222794216874149684164547193521235033378720029031406883473256711889012386227535000533163339793942831319349396E-29",
          "6.7222794216874149684164547193521235033378720029031406883473256711890268745526506390473601836535232022559062887E-29"
        ],
        "im": [
          "-1.2905935504896935213055624597229244674692852999872659246551885698528959566762236515496241231890372769786306180E-7",
          "-1.2905935504896935213055624597229244674692852999872659246551885698528827799637220816704114285089243510618579539E-7"
        ]
      }
    },
    {
      "l": 30,
      "enclosure": {
        "re": [
          "-3.1053803650092560035065505765304013480302608973412183225924361251412072255125929866541996153463699608590824392E-8",
          "-3.1053803650092560035065505765304013480302608973412183225924361251411742015637609522711488759840563267639200848E-8"
        ],
        "im": [
          "-3.5836213660999022356381137838073062769712045394709380453032743630524048194396025910444689807358254711501769624E-31",
          "-3.5836213660999022356381137838073062769712045394709380453032743630523346079952859689166726720170177607875891300E-31"
        ]
      }
    },
    {
      "l": 31,
      "enclosure": {
        "re": [
          "-1.7049596776795104457360944513284179549801462728769486270377480472982806296148844502439545063995709593182393891E-33",
          "-1.7049596776795104457360944513284179549801462728769486270377480472982457355611152954693977496343058007429648859E-33"
        ],
        "im": [
          "7.2026078035861159321792292634109819824646114237762000963642193570881364882814752893825561033364182149580282938E-9",
          "7.2026078035861159321792292634109819824646114237762000963642193570882160412070971608289106934765337181679443460E-9"
        ]
      }
    },
    {
      "l": 32,
      "enclosure": {
        "re": [
          "1.6125510799966735080775994886149818742155354974720522331885165052411931998453998531421833258403410649315304143E-9",
          "1.6125510799966735080775994886149818742155354974720522331885165052412116506299960061938406401326260933111371608E-9"
        ],
        "im": [
          "7.2706735456744258393614063649624325788272541844833411630964059413780623246915474233548928482116349187202355625E-36",
          "7.2706735456744258393614063649624325788272541844833411630964059413782173074886287139049145934147100127273450124E-36"
        ]
      }
    },
    {
      "l": 33,
      "enclosure": {
        "re": [
          "2.7902484384950347274058108778040024599489791694032906076020875613096807288852596493984506157390223940911559940E-38",
          "2.7902484384950347274058108778040024599489791694032906076020875613097440765171004944814390195614247242462596588E-38"
        ],
        "im": [
          "-3.4893091716617292230834890174315402839391415634482127474026591382182546338871327175211799590189905172267927795E-10",
          "-3.4893091716617292230834890174315402839391415634482127474026591382182133701145434674518921957779495325569370964E-10"
        ]
      }
    },
    {
      "l": 34,
      "enclosure": {
        "re": [
          "-7.3060193793235774942544195606144512066116465297217358274433652264198678036245256126109462394850175836346662672E-11",
          "-7.3060193793235774942544195606144512066116465297217358274433652264197786933435323600198830708685076516681120872E-11"
        ],
        "im": [
          "-9.6723310217133012409575761112744833496347924129408458277802091891397495081737057220709139071828298767066280500E-41",
          "-9.6723310217133012409575761112744833496347924129408458277802091891387742938374265417515285829700393343461947272E-41"
        ]
      }
    },
    {
      "l": 35,
      "enclosure": {
        "re": [
          "-3.0390564409764526104014553941566360803283068740251997540639716239923194337604660478910679245404244722946790677E-43",
          "-3.0390564409764526104014553941566360803283068740251997540639716239578006981187463562255394091401702891637047910E-43"
        ],
        "im": [
          "1.4818859341929085956058673723505847602288509188116973571058650491002342684124071780053611414216485430824726858E-11",
          "1.4818859341929085956058673723505847602288509188116973571058650491002528744112701002671389081527025922814615671E-11"
        ]
      }
    },
    {
      "l": 36,
      "enclosure": {
        "re": [
          "2.9146495793385425264938507960792679346199356358033389657586690282914350937325997731971880570610371950309990698E-12",
          "2.9146495793385425264938507960792679346199356358033389657586690282914727002985385842038775193537644675510789471E-12"
        ],
        "im": [
          "8.6828784695707723510678117030663545839300282942708849744444377566824646288907957742661832641354445924206984204E-46",
          "8.6828784695707723510678117030663545839300282942708849744444377719923459556150973273650851314639439405725799540E-46"
        ]
      }
    },
    {
      "l": 37,
      "enclosure": {
        "re": [
          "2.2626267058833889649920249612866842693177562350896549339039814356772294671403287126538001467989658873003577162E-48",
          "2.2626267058833889649920249612866842693177562350896549339039820977170377880219536487709063054240293252833851786E-48"
        ],
        "im": [
          "-5.5643143504000693591943806363231120195457743444058870685507335249820183249541871702956232319121084111088534209E-13",
          "-5.5643143504000693591943806363231120195457743444058870685507335249819446632881980118798535770572983765557919071E-13"
        ]
      }
    },
    {
      "l": 38,
      "enclosure": {
        "re": [
          "-1.0320024616763205831189227243513741567077866997724226351866955160553126160118890475719322108374048969295162997E-13",
          "-1.0320024616763205831189227243513741567077866997724226351866955160552986190195933967996903511929285320749796631E-13"
        ],
        "im": [
          "-5.3927578424934063376369169945382569538040540244283062381507445470846755894596402289862241607720691861007591209E-51",
          "-5.3927578424934063376369169945382569538040540244283062381504657935049829701245394654942168825791761385418334896E-51"
        ]
      }
    },
    {
      "l": 39,
      "enclosure": {
        "re": [
          "-1.1787121295634774494887723731623211986482936441355219503457258959528846015641190561625102246775680737451211365E-53",
          "-1.1787121295634774494887723731623211986482936441355219503342898516634865441599392073680539983136771408168502552E-53"
        ],
        "im": [
          "1.8610582752569923985683689929646441644476280715764750026397536927703403436098726950862070248838665246397949973E-14",
          "1.8610582752569923985683689929646441644476280715764750026397536927703661698606042293113231657719026406177784367E-14"
        ]
      }
    },
    {
      "l": 40,
      "enclosure": {
        "re": [
          "3.2658353337740060674100177775272809040410175760209091917887588217158104585877444196061066667438005668687699042E-15",
          "3.2658353337740060674100177775272809040410175760209091917887588217158567726162283359969004720771811620468304052E-15"
        ],
        "im": [
          "2.3685664056596948551365848392357877301511392296803696769672369409302964172989248134972310061567159711504751421E-56",
          "2.3685664056596948551365848392357877301511392296803696815416546566770889608758172311910017382372537796696779996E-56"
        ]
      }
    },
    {
      "l": 41,
      "enclosure": {
        "re": [
          "4.3859594782498027203215441177670618275957653765084747801406041292117806556834498714096300113098906014532548801E-59",
          "4.3859594782498027203215441177670618275957653765084765652792249084229232643240602255812048318062553183107761194E-59"
        ],
        "im": [
          "-5.5809608750994059383732437321724464716987762675956518086487355239508490405362743769791767549178510692240454826E-16",
          "-5.5809608750994059383732437321724464716987762675956518086487355239507682510210064152634953496251888423256590386E-16"
        ]
      }
    },
    {
      "l": 42,
      "enclosure": {
        "re": [
          "-9.2941877016284395172358650133943791010502699830976226460511197838232730437042123970955715500266904971247846078E-17",
          "-9.2941877016284395172358650133943791010502699830976226460511197838231358502917738656444818855912642274368567761E-17"
        ],
        "im": [
          "-7.5008161848963730495668560285394729295197490410662174928807523605451276316268271055715951518625524466702532721E-62",
          "-7.5008161848963730495668560285394729295197490410655374400728364706322337340933726188383173693921751196915263663E-62"
        ]
      }
    },
    {
      "l": 43,
      "enclosure": {
        "re": [
          "-1.1872138208724534144172283787511549981341556642512982710401494945415445057818289234512816752474041288597112353E-64",
          "-1.1872138208724534144172283787511549981341556642259939805130466140696586166033636115471192998324240629564030227E-64"
        ],
        "im": [
          "1.5093591862125421615112108931958579233450972226433837637894478565466495122695038878966257011697104736568300215E-17",
          "1.5093591862125421615112108931958579233450972226433837637894478565466722094422300950287642609316843398285112746E-17"
        ]
      }
    },
    {
      "l": 44,
      "enclosure": {
        "re": [
          "2.3918187919249782752170757066072641594801270477542013863067449504955553043950253705744202820424562833065459251E-18",
          "2.3918187919249782752170757066072641594801270477542013863067449504955919124442253570153888752689785319859964747E-18"
        ],
        "im": [
          "1.7425679854682520504913286919959391935118877460620465152774735067217518258982327238391669888847433891063859701E-67",
          "1.7425679854682520504913286919959391935118877552636067069512482237587109108017330132553819782328930063665406397E-67"
        ]
      }
    },
    {
      "l": 45,
      "enclosure": {
        "re": [
          "2.3763513857150846553128326376577060487035252034208836654141446273401881764315312119591757196732359940767316861E-70",
          "2.3763513857150846553128326376577060487035284750867295938673773515740770064714081486680185514962675419247323972E-70"
        ],
        "im": [
          "-3.7006695644962646981809648731444933510491894931961131780050465462380994618562476166884456808358877963582040471E-19",
          "-3.7006695644962646981809648731444933510491894931961131780050465462380418599312365594769782880827606594563554488E-19"
        ]
      }
    },
    {
      "l": 46,
      "enclosure": {
        "re": [
          "-5.5936806289605806132960624120869489930549754871994976244502423350490637194139503125140493108143458791312464580E-20",
          "-5.5936806289605806132960624120869489930549754871994976244502423350489752431359537272581578546647126966749696080E-20"
        ],
        "im": [
          "-3.0162738419217927432949823091561812135177752156480772953806439043769388329010268675468478391243522059956155377E-73",
          "-3.0162738419217927432949823091561812135166372449190587029518702578316902067011011390414209236200958782791943309E-73"
        ]
      }
    },
    {
      "l": 47,
      "enclosure": {
        "re": [
          "-3.5695327231551815781474769437395693005145671811446506247909061354720756828219434551141245500091483456464063555E-76",
          "-3.5695327231551815781474769437395693001271728904149170320168988009506872347272370613838892790120998136578662008E-76"
        ],
        "im": [
          "8.2645148655461658214888445743007031674580172435367434641301254420159869256938407081052500725047145010383247616E-21",
          "8.2645148655461658214888445743007031674580172435367434641301254420161196669101358593210377499068911569364129430E-21"
        ]
      }
    },
    {
      "l": 48,
      "enclosure": {
        "re": [
          "1.1941677369108170544642932539862993125224915480327682868182329163703203068589481795191644073610026554132728400E-21",
          "1.1941677369108170544642932539862993125224915480327682868182329163703397703360019616594195457583012323760446337E-21"
        ],
        "im": [
          "3.9449250540772774143735851104147257423894119168158783704872271896372036405415957089900845211983512035214661001E-79",
          "3.9449250540772774143735851104147258715208421600604092951563386967297550335727407415166411728947279489264976301E-79"
        ]
      }
    },
    {
      "l": 49,
      "enclosure": {
        "re": [
          "4.0778071041340730451879637523482550031902405988019797028473904492758990023281042089446134068931297027897457593E-82",
          "4.0778071041340730451879637523482971685552179847712612274552294998642912011766675376778940931422807658996114475E-82"
        ],
        "im": [
          "-1.6883294304364096676576697393756094461085003567086718409235294903618730920605204680635874118921829423507083296E-22",
          "-1.6883294304364096676576697393756094461085003567086718409235294903618451855686314568966975657513937122296648558E-22"
        ]
      }
    },
    {
      "l": 50,
      "enclosure": {
        "re": [
          "-2.3366784311624875722043193477485928877965285905105421002142110501392762062093583532429005892557723136061417179E-23",
          "-2.3366784311624875722043193477485928877965285905105421002142110501392370605561719603994457899373347262401285633E-23"
        ],
        "im": [
          "-3.9483764124318393067516106410731287310292778531094968452147895584945455008865967864401596020283540630609725312E-85",
          "-3.9483764124318393067516106410596358142365143429394089707062933702508452755405931260292988135303330834928416812E-85"
        ]
      }
    },
    {
      "l": 51,
      "enclosure": {
        "re": [
          "-3.5861585733453336744779034399286064384518326117734953779936827597865048564574082748391756672970231761511121513E-88",
          "-3.5861585733453336744779034356955345034672019701772994537595844872933739189320697369810457130044717806137911899E-88"
        ],
        "im": [
          "3.1672887301503052846070413610646743184029213265054327818150356489755166978027374717705462984702608222727734357E-24",
          "3.1672887301503052846070413610646743184029213265054327818150356489755704465356248582349867876433539106859219425E-24"
        ]
      }
    },
    {
      "l": 52,
      "enclosure": {
        "re": [
          "4.2064135765985191685899623168193286074990477093659442522487864011430306977816319336655919522087601116322612176E-25",
          "4.2064135765985191685899623168193286074990477093659442522487864011431029685286380032483003309372567789417482061E-25"
        ],
        "im": [
          "3.0594839084164275985537185439454588076622047276747770394781683615770510081759543923378299722934097871663038186E-91",
          "3.0594839084164275985537198464291311106254790649658306499699445132732616974387314391099878475749552670143477740E-91"
        ]
      }
    },
    {
      "l": 53,
      "enclosure": {
        "re": [
          "2.4549266309870793818188933112368112251406445957011557038287312933559024378074102781756249133564450003924334282E-94",
          "2.4549266309870793818192865138548649499027086835663966070064374657659942424675639588610347808429454345897602358E-94"
        ],
        "im": [
          "-5.4758646808240037151698444584429316427001255673268085240738217382986097575601079762184894451969903496156715903E-26",
          "-5.4758646808240037151698444584429316427001255673268085240738217382985145523492380098270400716484313217003685994E-26"
        ]
      }
    },
    {
      "l": 54,
      "enclosure": {
        "re": [
          "-6.9900988415786891832699044875934559967225407569564500796120284105892156535170824053128703352607132804122589186E-27",
          "-6.9900988415786891832699044875934559967225407569564500796120284105890927261478019018808310784111712533249028250E-27"
        ],
        "im": [
          "-1.8549885266410410239660101145012773269817763987693877714768322900000154423274986618880273520310946327653058008E-97",
          "-1.8549885266410410238495056350779514715553799942535646077120404648122584346016529108411244737412300853466783123E-97"
        ]
      }
    },
    {
      "l": 55,
      "enclosure": {
        "re": [
          "-1.3215245117163770585593148444099263938118664115176599872197095972174358437136738778544141733359719936707984248E-100",
          "-1.3215245117163770246671026485333139061329123705509214374620877244338982630967493674918890744272344389549565289E-100"
        ],
        "im": [
          "8.7532702254196588522574230120955125897254545914014310071288797535401846491314539898168081644607108579519209764E-28",
          "8.7532702254196588522574230120955125897254545914014310071288797535403402830032495461586736477658484624311850273E-28"
        ]
      }
    },
    {
      "l": 56,
      "enclosure": {
        "re": [
          "1.0756569802235054846560227532153451486157595328493825720060705090718547511837773724877354561597807701758573445E-28",
          "1.0756569802235054846560227532153451486157595328493825720060705090718740796742737594151924410069774543593465144E-28"
        ],
        "im": [
          "8.8866675965373491714780027119569807445612246013604571712776738142902347112606434672297553798517534584548047683E-104",
          "8.8866675965374460063699909308498026844299130777563136216258817671237434294161764780770464563001577478046978166E-104"
        ]
      }
    },
    {
      "l": 57,
      "enclosure": {
        "re": [
          "5.6469184772442097209957087644265587965562023808836547045642193604474531727575501666596880187698768084433780479E-107",
          "5.6469184772713914450625772255695594614512132990187986619559254188886650815072607135176733997511926398554828561E-107"
        ],
        "im": [
          "-1.2976202697014378837530172933341019064668016851420217092411232556422815615445606716111622915224901139865616477E-29",
          "-1.2976202697014378837530172933341019064668016851420217092411232556422580059672096567121701590752700771895476449E-29"
        ]
      }
    },
    {
      "l": 58,
      "enclosure": {
        "re": [
          "-1.5372338492914095091234920199063855067956891452005262435537831820557745072122249929112219883224123782248346349E-30",
          "-1.5372338492914095091234920199063855067956891452005262435537831820557463267050581367439096858420247068827710309E-30"
        ],
        "im": [
          "-3.3943291072866777264032195271414306296949497858975414444590962068474453565354037112866624169869357778190493871E-110",
          "-3.3943290997882710872670923152791782448643516796509325088160456024304761371122301877222790231959706180594933200E-110"
        ]
      }
    },
    {
      "l": 59,
      "enclosure": {
        "re": [
          "-1.9320140660875108295797440402801449783169768563014529494374875125530043341403330412098864013219291198327332113E-113",
          "-1.9320120326213036062232120098388202784937616029837754869152897045943670344367685302645116460992343258145676983E-113"
        ],
        "im": [
          "1.7889304000362281413979514535701607651906102360613103840898183926752142752202238435448313609217993203732710757E-31",
          "1.7889304000362281413979514535701607651906102360613103840898183926752473817939364484347103225510731432133444564E-31"
        ]
      }
    },
    {
      "l": 60,
      "enclosure": {
        "re": [
          "2.0457175813535655301869211548555629414360089130237005982586773837799037322563070273961999037661349336407020291E-32",
          "2.0457175813535655301869211548555629414360089130237005982586773837799419385979773676310810357506125245065445385E-32"
        ],
        "im": [
          "1.0420642314556978087141442985184762116921414618518672506254662674129320627981597603472591557233585943165816258E-116",
          "1.0426064891109573704560190828717294978828756798991905898782150563642095732069419200466600280242178574930361660E-116"
        ]
      }
    },
    {
      "l": 61,
      "enclosure": {
        "re": [
          "4.6241382423461472619691250134130176728161404701411798512618175570481810814479562213222917900064481822237565199E-120",
          "6.0464534036827026504931495465363912878567123975466598584717557898071717677482510283045484109394627517476327100E-120"
        ],
        "im": [
          "-2.2994782556740173696007180434457279106374592724898896268470471710473316402920514105437607030071729049147949618E-33",
          "-2.2994782556740173696007180434457279106374592724898896268470471710472883139069059709822918677236574737584641409E-33"
        ]
      }
    },
    {
      "l": 62,
      "enclosure": {
        "re": [
          "-2.5413962610709861466856241606252723357688706226995934049975557827100462766645579966340731776616838795920719982E-34",
          "-2.5413962610709861466856241606252723357688706226995934049975557827099979818916533320572972103344931281941378747E-34"
        ],
        "im": [
          "-1.8611788591825775633357590775667935880992610615686576577355934201072192174257835226624499751871387268955803326E-121",
          "1.8093118797504686005972074595257834829731826220583875221610213741090222478066912437488752714467444275081524799E-121"
        ]
      }
    },
    {
      "l": 63,
      "enclosure": {
        "re": [
          "-4.6610604324764304106413913331951313021336969320529542920374353128365475849101207853774760083382366933561626406E-122",
          "4.6608208092582900056963014594209374497963187723966842600809514661253330455459478337542264887716076317090384039E-122"
        ],
        "im": [
          "2.7624765171990035919652450160380332836148356364679740493583970837704831068859361058321601647629854855274570286E-35",
          "2.7624765171990035919652450160380332836148356364679740493583970837705360376951974250164289569538040846264549388E-35"
        ]
      }
    },
    {
      "l": 64,
      "enclosure": {
        "re": [
          "2.9541154168939723698388894459197410769829988391120281194028145678519555828995376464630717084625513066199716173E-36",
          "2.9541154168939723698388894459197410769829988391120281194028145678520126391422038113821298387587566938024042918E-36"
        ],
        "im": [
          "-1.1652351025613882260414714705399509813388439098319026524453883472644468467989015823927443813547438379066956886E-122",
          "1.1652352078722918780429517276140662066436600162805069855842083474760233096882926968578580533811704072293026632E-122"
        ]
      }
    },
    {
      "l": 65,
      "enclosure": {
        "re": [
          "-2.8682711510826714009204555763610155886123209272357804507120028587099466591198698251449987565177783727898513630E-123",
          "2.8682711515233103937488938344796421048830733524255355813608505437281337260744595871208018495297053428762175033E-123"
        ],
        "im": [
          "-3.1086695753370443599241387757028801732451499528399371106150175155524612375239454758316889368862788887655094078E-37",
          "-3.1086695753370443599241387757028801732451499528399371106150175155524007305822985077657596201888737094017241205E-37"
        ]
      }
    }
  ],
  "pivots": [
    {
      "row": 0,
      "pivot": {
        "re": [
          "1",
          "1"
        ],
        "im": [
          "0",
          "0"
        ]
      },
      "inverse_l1_bound": "1"
    },
    {
      "row": 2,
      "pivot": {
        "re": [
          "0.91847481491083348186082296250589574961607791370305490386214537267386315522662721997021684760414170093073258205",
          "0.91847481491083348186082296250589574961607791370305490386214537267386317772701875218944768755065213148756530662"
        ],
        "im": [
          "-0.063428112405649003277774267485386916260272807832354712223168304903778877528048694754296670708671270894551562664",
          "-0.063428112405649003277774267485386916260272807832354712223168304903778862487929796937754372770206981585134460795"
        ]
      },
      "inverse_l1_bound": "1.1584247151746252865727539371660945234794746510645873287077897357199675767468921562403604490818605493748023170"
    },
    {
      "row": 4,
      "pivot": {
        "re": [
          "0.66738549813273751685305124062639099632291631480760622825402237718385436950466669454368518182657138689575679485",
          "0.66738549813273751685305124062639099632291631480760622825402237718385442599626121250729030346223466441560854700"
        ],
        "im": [
          "-0.22369081448404507317585723278856902483467518944296819009392289447649776941016860957010629792189283124527880967",
          "-0.22369081448404507317585723278856902483467518944296819009392289447649773196202289655254958346199493627851660790"
        ]
      },
      "inverse_l1_bound": "1.7985518802615955040802716207110451930062982428633175921661563972192313608787235104881501529145904488700264122"
    },
    {
      "row": 6,
      "pivot": {
        "re": [
          "0.56683450566540572984322424842562984067218438279367999951953233922890205263172770972269350872158748061922436409",
          "0.56683450566540572984322424842562984067218438279367999951953233922890221906486754158134544189701713237781881306"
        ],
        "im": [
          "-0.23959257290294450507419189736260527174439110924553467685445707941185556384703085146735602190773705459127815452",
          "-0.23959257290294450507419189736260527174439110924553467685445707941185544964076215206599245912701254137204734368"
        ]
      },
      "inverse_l1_bound": "2.1294280217989774981131773233043142725067948197740713983140454660908412720459927683028485657204352235986888459"
    },
    {
      "row": 8,
      "pivot": {
        "re": [
          "0.90661226801383545267136725979082132436617496318489702751966920734055846529970044259375985436705278511113870048",
          "0.90661226801383545267136725979082132436617496318489702751966920734055857997389054323977644043988800162945392659"
        ],
        "im": [
          "0.024329434237605158645127824650122980149498697111722576942299170883908252034104524552167754180446020513661394883",
          "0.024329434237605158645127824650122980149498697111722576942299170883908358824179349743658267836366757086066185120"
        ]
      },
      "inverse_l1_bound": "1.1317921026071941842538862191113014787168374284583281468469452730290032285897019423160465274351585789135775009"
    },
    {
      "row": 10,
      "pivot": {
        "re": [
          "1.0010813185887926719378830570294977309386311279948405841549539510410390443036666316073980352817686102580131654",
          "1.0010813185887926719378830570294977309386311279948405841549539510410390474736715124813590899560195221653316799"
        ],
        "im": [
          "0.0021485422900017708011070592912902623380960969471526606338332669764029686411082021243763435511395953865922506131",
          "0.0021485422900017708011070592912902623380960969471526606338332669764029724941099548096260405748325232428457021081"
        ]
      },
      "inverse_l1_bound": "1.0010591415508062550495717502199380493158542774575796481723919615325397637600471249497187813561717860758791400"
    },
    {
      "row": 12,
      "pivot": {
        "re": [
          "1.0000042899418518670518755561706544038716146096204243581510839462534591469118152846085764201810142843513781054",
          "1.0000042899418518670518755561706544038716146096204243581510839462534591469268847832638133056757354575679564722"
        ],
        "im": [
          "6.4031413479871514176381002396147950225819682705138772189154482533474960506131345195500399672632527894314730985E-7",
          "6.4031413479871514176381002396147950225819682705138772189154482533475162609119921112299756224490051013419547686E-7"
        ]
      },
      "inverse_l1_bound": "0.99999635038478267117011513367897097693093980554825925001909887841970982676063615981505244853384974262856164685"
    },
    {
      "row": 14,
      "pivot": {
        "re": [
          "1.0000000007231869125671668586186968051169632152019841625085305906176379224157829054928230093989343255464946720",
          "1.0000000007231869125671668586186968051169632152019841625085305906176379224157870415562895381843204624684628299"
        ],
        "im": [
          "3.1757350057119912544804410180505949635729659352798003592213438614403652861648275268134787310688394352213718556E-12",
          "3.1757350057119912544804410180505949635729659352798003592213438614403810571921778930859407698556472362643283350E-12"
        ]
      },
      "inverse_l1_bound": "0.99999999927998882295694105749034182981014870919425869004796591841765265910244752264357417620827093037573214901"
    },
    {
      "row": 16,
      "pivot": {
        "re": [
          "1.0000000000000271855113923037693076639232400271011150167174416971970721595806754601422758865518455788210125048",
          "1.0000000000000271855113923037693076639232400271011150167174416971970721595806754603601641708981202013902036063"
        ],
        "im": [
          "1.4069525601947633257946684258364652770544914307875701868837495013396737042001833670204895982362059181037674125E-18",
          "1.4069525601947633257946684258364652770544914307875701868837495013396833911438036272106903731480511964680209910E-18"
        ]
      },
      "inverse_l1_bound": "0.99999999999997281589556025716443119210326361793486698999247144040698413696437630010053210577367069959050602176"
    },
    {
      "row": 18,
      "pivot": {
        "re": [
          "1.0000000000000000003145325711564198909617041603798526310620105883998863198337651345016160904433074694730034318",
          "1.0000000000000000003145325711564198909617041603798526310620105883998863198337651345016193330067974182291664608"
        ],
        "im": [
          "9.6122833697288289288188642552595030505264465874152891560722070108227657496448081287798565002640279738733170673E-26",
          "9.6122833697288289288188642552595030505264465874152891560722070108228503022077731979785174767808543119094993277E-26"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999968546752496641380642551580565952496454857208813102835312017871903796130969042776206640202674"
    },
    {
      "row": 20,
      "pivot": {
        "re": [
          "1.0000000000000000000000013380827503442382621661822965338033159697027669895200770463057318405515535304841382616",
          "1.0000000000000000000000013380827503442382621661822965338033159697027669895200770463057318405683364313690198935"
        ],
        "im": [
          "1.3625220844363696016064695510746542767663234322362446808057293191937055912602060711039321858752022154091639968E-33",
          "1.3625220844363696016064695510746542767663234322362446808057293191937201051669341292419685766779472753038703333E-33"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999866191725101828382227018909553810935757141446613654473434689659202543352958756509715922"
    },
    {
      "row": 22,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000023701288025115185587339545396644985749379915263356318370715056883758959363754884",
          "1.0000000000000000000000000000023701288025115185587339545396644985749379915263356318370715056883759307296868382"
        ],
        "im": [
          "4.9139430766532051336994271427379527266860807530838979837208060933420158952752533431348667540612184054007358298E-42",
          "4.9139430766532051336994271427379527266860807530838979837208060933420769549126123072412539965126054038892110932E-42"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999762987119749339538434269866547481836274521781797690186373362602464539751773501593"
    },
    {
      "row": 24,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000019204334736517578556116436436324301224421267805667258118214901310500875205",
          "1.0000000000000000000000000000000000019204334736517578556116436436324301224421267805667258118214901310501195997"
        ],
        "im": [
          "5.2531177767966727371271304529674977410827653544274998417653146528189012332390403351157134363179127832859919888E-51",
          "5.2531177767966727371271304529674977410827653544274998417653146528189753224681641851600315508296599294694417424E-51"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999807956652634824739750613315304030700837639091365315202825681609146484965363"
    },
    {
      "row": 26,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000007668507186949267839128643749557838097245102656071041957097423649665",
          "1.0000000000000000000000000000000000000000007668507186949267839128643749557838097245102656071041957097423649666"
        ],
        "im": [
          "1.8765265745023953786648366144185338451211986174388866715080630423895515593565438994964532534829435141191416890E-60",
          "1.8765265745023953786648366144185338451211986174388866715080630423895809871290083947688966584677680524556764845E-60"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999923314928130507321796366219954661156894032693687145441233718425938605"
    },
    {
      "row": 28,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000001603581438202769906151731171915462305542111538938343657415707",
          "1.0000000000000000000000000000000000000000000000001603581438202769906151731171915462305542111538938343657415708"
        ],
        "im": [
          "2.4683534733795904713260295228975824496879341173802175486387280186353443752691267623033561448590873318495808184E-70",
          "2.4683534733795904713260295228975824496879341173802175486387280186353867350193235708980274823546932703673729339E-70"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999983964185617972300938507371815579172849292144905848110723768778"
    },
    {
      "row": 30,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000184733758890719688239385015034092208430577707614988786",
          "1.0000000000000000000000000000000000000000000000000000000184733758890719688239385015034092208430577707614988787"
        ],
        "im": [
          "1.2958189217983738651196323109160953743736771368399231894160507186825519950356797412174884769851392736941205309E-80",
          "1.2958189217983738651196323109160953743736771368399231894160507186825760257914075016142132862908069108457898407E-80"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999998152662411092803117606151145477999714068088043482423068"
    },
    {
      "row": 32,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000012239196720943556618525282843847353355771107816",
          "1.0000000000000000000000000000000000000000000000000000000000000012239196720943556618525282843847353355771107817"
        ],
        "im": [
          "2.9060502128190944055248196717916186734660224040513906124038739323744610997377101669650046456704691163308844935E-91",
          "2.9060502128190944055248196717916186734660224040513906124038739323745187510888076238917044774774729756603039409E-91"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999877608032790564433814747171590586968570479865907"
    },
    {
      "row": 34,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000483932586119276725681233717776629809627",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000483932586119276725681233717776629809628"
        ],
        "im": [
          "2.9512340079666608665751460416712028464191964030156644700908497094844952956626738428022723325535674945777738968E-102",
          "2.9512340079666608665751460416712028464191964030156644700908497094845574122971950092574904282489609356875379694E-102"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999995160674138807232743187662822233997027142"
    },
    {
      "row": 36,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000011793365537559223544430897736267",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000011793365537559223544430897736268"
        ],
        "im": [
          "1.4276324770865986116896237912192581514795421311404052280294651136050182282478694825298374605130824629948148066E-113",
          "1.4276324770865986116896237912192581514795421311404052280294651136050498914195877184491127151723442053938248675E-113"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999999882066344624407764555691022637342"
    },
    {
      "row": 38,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000182229123801511651742494",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000182229123801511651742495"
        ],
        "im": [
          "3.4387634458772431163377068203940988818281053715079855954867988587579299600508519030204578726143659880224657227E-125",
          "3.4387634458772431163377068203940988818281053715079855954867988587580098689566757580827028174812905606288663430E-125"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999999999999998177708761984883482575072"
    },
    {
      "row": 40,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001830783948132101",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001830783948132102"
        ],
        "im": [
          "4.2893922330426912611532108004973751805000207376622191853052693417427726390356274219810465540115072184490437921E-137",
          "4.2893922330426912611532108004973751805000207376622191853052693417428765710710755916208202627273059769920127403E-137"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999981692160518679002"
    },
    {
      "row": 42,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000012230459",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000012230460"
        ],
        "im": [
          "2.8693101022670620449231119680318632774840424236934807627353883563378091101528369799224544546939456998637949776E-149",
          "2.8693101022670620449231119680318632774840424236934807627353883563378813051033775927662551033561269670022649967E-149"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999877695422"
    },
    {
      "row": 44,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "1.0621035053411683536771745899546030183217286008359576994241019599036443021025705740361567567976798949458794302E-161",
          "1.0621035053411683536771745899546030183217286008359576994241019599036719548134602173403482424485697413675687451E-161"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 46,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "2.2379733297517878806744301682550365714130089837714530957627511343163498181353233565383537244895229155315344977E-174",
          "2.2379733297517878806744301682550365714130089837714530957627511343164099270941526242595789818551391704776730843E-174"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 48,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "2.7541822979274685704115020891362529712878186620109790073228533225565677863204758297240002916441064610490063322E-187",
          "2.7541822979274685704115020891362529712878186620109790073228533225566438947915825575617032751097080129810015961E-187"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 50,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "2.0264919005217081372513586229391834571101959599625937159891111486140024888966913399830472556523727317781992626E-200",
          "2.0264919005217081372513586229391834571101959599625937159891111486140599701762188474909150572296151115017033090E-200"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 52,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "9.1078706471700480705196409437445668745283837125580080628742856068890422029886724920890634966841541156213243557E-214",
          "9.1078706471700480705196409437445668745283837125580080628742856068893068365893041784994822608286896660030071264E-214"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 54,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "2.5501193787487600081912072258576939914206983849868640688990917471960981502051026789669695819562868962011553254E-227",
          "2.5501193787487600081912072258576939914206983849868640688990917471961739106350858422410474300098882856568295178E-227"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 56,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "4.5296347966430341863529503936106457755120269907949318399878329262402360374451141301808848504752857504147624881E-241",
          "4.5296347966430341863529503936106457755120269907949318399878329262403734078166646428239182780919423073944256289E-241"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 58,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "5.1906653705379505654139744241574095731794332789691687515895373855534300945119023756369352151277648594007517202E-255",
          "5.1906653705379505654139744241574095731794332789691687515895373855535905556074680566003085686804939804667039584E-255"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 60,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "3.8977435303700654365445981807898300430815182857851866805216743041660490008579929374998701836952797713062990748E-269",
          "3.8977435303700654365445981807898300430815182857851866805216743041661716629026675890234739706640678720008310677E-269"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 62,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "1.9459753011561429426828310239902591021958021272732321990137033942216022028474154323456881853307301314251781080E-283",
          "1.9459753011561429426828310239902591021958021272732321990137033942216644721316189310027557189552507654702922818E-283"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 1,
      "pivot": {
        "re": [
          "1",
          "1"
        ],
        "im": [
          "0",
          "0"
        ]
      },
      "inverse_l1_bound": "1"
    },
    {
      "row": 3,
      "pivot": {
        "re": [
          "0.82066956100048955226303904556382695561779149637199410929040321438895099238045253486252504289787272647003971931",
          "0.82066956100048955226303904556382695561779149637199410929040321438895100772916029787186158810244743367938523769"
        ],
        "im": [
          "-0.11014628412823903387319305485344275712431158480113211666087112102563609862014029285783339219464062472662876051",
          "-0.11014628412823903387319305485344275712431158480113211666087112102563608956553436810872803321236035603305938421"
        ]
      },
      "inverse_l1_bound": "1.3576051966931931765641531046751666264472971431866633334890648514597204443094014465853458147320840018463378064"
    },
    {
      "row": 5,
      "pivot": {
        "re": [
          "0.52428240385825105773452619014473852458936700729602493163789528896895181034580642714867271649498020895667110396",
          "0.52428240385825105773452619014473852458936700729602493163789528896895187069799294796524025188392984737545331824"
        ],
        "im": [
          "-0.28025638361331218024521740400987338103003356681873213968510315393188544013599865201574301333749990274102827752",
          "-0.28025638361331218024521740400987338103003356681873213968510315393188540218794256081017133365256151578365620696"
        ]
      },
      "inverse_l1_bound": "2.2764660257654381923429916056687819372539459799400804586216175475464696750565444355953584181859623374878117927"
    },
    {
      "row": 7,
      "pivot": {
        "re": [
          "0.73650604534437150252442167914209023855474606759586634741605553416010261704049391849792453469277554987385445847",
          "0.73650604534437150252442167914209023855474606759586634741605553416010274245306271369285015079935151511254291348"
        ],
        "im": [
          "-0.090551075039891133254829668017273802893024039353028968209445547270590877915776541712655769498313599687020828444",
          "-0.090551075039891133254829668017273802893024039353028968209445547270590776578090583101397510703665127492880955416"
        ]
      },
      "inverse_l1_bound": "1.5019906673267111751501824973348058502199679316197797585157737960315744579942893170880669170502394287323095411"
    },
    {
      "row": 9,
      "pivot": {
        "re": [
          "0.99282931953709632003283699394643892871150251556878065637710404408475888001688885613115907665026983911553544750",
          "0.99282931953709632003283699394643892871150251556878065637710404408475889847932803533353333229379563747196401018"
        ],
        "im": [
          "0.019478601375544545541034680119858864159809913541236759815900194655662631693998070031964542398463528636449652674",
          "0.019478601375544545541034680119858864159809913541236759815900194655662658913131061257411719098556238139360721219"
        ]
      },
      "inverse_l1_bound": "1.0265883045802232500483828587096219315631694244278469047820199477542301571962811004705704983552645965374989866"
    },
    {
      "row": 11,
      "pivot": {
        "re": [
          "1.0001309726180418004443799623183390693129899566619384061486543706136019338293757743493946758590332186801130071",
          "1.0001309726180418004443799623183390693129899566619384061486543706136019341622893159771556375616567247032268342"
        ],
        "im": [
          "0.000073217877830015718084759678839783116963381319259673412620888104670885726848634052266856255998334715521368237810",
          "0.000073217877830015718084759678839783116963381319259673412620888104670885894480591503300295793281851318044772387752"
        ]
      },
      "inverse_l1_bound": "0.99994223787691736815557576720069530385930280657567756900236887966025582970726827139527739117677022639470737040"
    },
    {
      "row": 13,
      "pivot": {
        "re": [
          "1.0000000695587226131226396537265650057160533675808778054323400220953598319550569589948639669559060011346182130",
          "1.0000000695587226131226396537265650057160533675808778054323400220953598319553767223392169629803845231613354389"
        ],
        "im": [
          "2.0411368204955683184468320291320876625481909165039573093443755420987530650242978203645459545432610666130777623E-9",
          "2.0411368204955683184468320291320876625481909165039573093443755420987613014628345777020282419140431802925809585E-9"
        ]
      },
      "inverse_l1_bound": "0.99999993248241875766453482400087907370257224901638537782347485116614707626473901745460451107868618118663765755"
    },
    {
      "row": 15,
      "pivot": {
        "re": [
          "1.0000000000052126500714837407571912086188581121860566250737442098446577873000361764024136240425501398510692399",
          "1.0000000000052126500714837407571912086188581121860566250737442098446577873000362121740575790135146330797497479"
        ],
        "im": [
          "2.7364330294997200180071780930637163284597031198118789865507843289453214039574234126765272736268838689620230486E-15",
          "2.7364330294997200180071780930637163284597031198118789865507843289453376103565849136896368206626746852465665413E-15"
        ]
      },
      "inverse_l1_bound": "0.99999999999479008636157290214797067720405980107034349407082898175421462627051952404404026727550578519785423211"
    },
    {
      "row": 17,
      "pivot": {
        "re": [
          "1.0000000000000001057807514341542891720080387942324243515474852979549436114887807719218504185060360991263639466",
          "1.0000000000000001057807514341542891720080387942324243515474852979549436114887807719228200612532068022856145815"
        ],
        "im": [
          "4.5467255692478279598086295808377961208867747202836604887801171273690036815284287366832992416119839511644253310E-22",
          "4.5467255692478279598086295808377961208867747202836604887801171273690393514346699871350191147054138390151419415E-22"
        ]
      },
      "inverse_l1_bound": "0.99999999999999989421970323840264680025912462687606361340952449629216606763851949765370568158695092616390115211"
    },
    {
      "row": 19,
      "pivot": {
        "re": [
          "1.0000000000000000000007288372422357176882877092493883858376563998232045898475783347945047871716731508659451436",
          "1.0000000000000000000007288372422357176882877092493883858376563998232045898475783347945047955067531875219268840"
        ],
        "im": [
          "1.3733175664680200668126341751268404279957816002041758074792139971147833638216258996448957490649898029480833701E-29",
          "1.3733175664680200668126341751268404279957816002041758074792139971147967306990518389259964687525570739839210154E-29"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999927116277149745797639302262244360717988993560463245862609269429860469797523201860931979988"
    },
    {
      "row": 21,
      "pivot": {
        "re": [
          "1.0000000000000000000000000019742393772221339504007164578635736974311493685282058130748983383615340505648993093",
          "1.0000000000000000000000000019742393772221339504007164578635736974311493685282058130748983383615609488061443604"
        ],
        "im": [
          "9.6081880040367433137998561715988132797535342608501495764600460021169390427751603563392955382782982641207292473E-38",
          "9.6081880040367433137998561715988132797535342608501495764600460021170500210749210696050027073024248027187725583E-38"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999802576062287394792963965097917204598247990081498230643909026743818448757474407361492"
    },
    {
      "row": 23,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000023407676850348724049864058318119062223821582685804500760951018915963249340808",
          "1.0000000000000000000000000000000023407676850348724049864058318119062223821582685804500760951018915963616999652"
        ],
        "im": [
          "1.8552858999217429828536137287743099549895859691773274759338560839652333585302039464568111273510916468642435166E-46",
          "1.8552858999217429828536137287743099549895859691773274759338560839652579915164640687744263735718975281415322329E-46"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999765923231496531312360358634248638461818407446506211260833360519464546723774042"
    },
    {
      "row": 25,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000013203913565938862233951915846546867706937281654991286121892540790063143",
          "1.0000000000000000000000000000000000000013203913565938862233951915846546867706937281654991286121892540790063377"
        ],
        "im": [
          "1.1312601037953795093289599362951822822030894795076376677604895255388559723975980019688028595026486948403170937E-55",
          "1.1312601037953795093289599362951822822030894795076376677604895255388728343688407958760398894945615101717829569E-55"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999867960864340611388973081879488326416220400889735366745102894235186231422"
    },
    {
      "row": 27,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000003789252630081619416631155280191086989099106030630252622389738500",
          "1.0000000000000000000000000000000000000000000003789252630081619416631155280191086989099106030630252622389738501"
        ],
        "im": [
          "2.4254171756477548795765161597710066024962514649845756263251424170304091217312556639300275771905305417990464671E-65",
          "2.4254171756477548795765161597710066024962514649845756263251424170304489805374402259920453224619093165665625195E-65"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999962107473699183805836113864373736884988585455867826915873179336562"
    },
    {
      "row": 29,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000584720981713875375822571174417956079140327252778381356503",
          "1.0000000000000000000000000000000000000000000000000000584720981713875375822571174417956079140327252778381356504"
        ],
        "im": [
          "1.9970235409066200013814092194936449690177995255169539234534714052077175499959306111806422483627084452320843141E-75",
          "1.9970235409066200013814092194936449690177995255169539234534714052077532260402978766309347742304642865829364058E-75"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999994152790182861246241774487958174529870596865613138136141385"
    },
    {
      "row": 31,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000050830219621349817012867030193355126010008000120220",
          "1.0000000000000000000000000000000000000000000000000000000000050830219621349817012867030193355126010008000120221"
        ],
        "im": [
          "6.7987043556314170569858717586047024400354461243409150580896888263919384500022176932808208085181612981915199927E-86",
          "6.7987043556314170569858717586047024400354461243409150580896888263920690022831686363495336024497643378802197140E-86"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999491697803786501829871329704865153095531337055783683"
    },
    {
      "row": 33,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000002590433132280980805746191331029844665310546",
          "1.0000000000000000000000000000000000000000000000000000000000000000002590433132280980805746191331029844665310547"
        ],
        "im": [
          "1.0191014212545202667015943730767238483543410684623690950336549640411270990765441386273845107856916662525106058E-96",
          "1.0191014212545202667015943730767238483543410684623690950336549640411479429480060193565427562946059862712501413E-96"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999974095668677190191942538086689803463489020004"
    },
    {
      "row": 35,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000080108537328735176782614791796793046",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000080108537328735176782614791796793047"
        ],
        "im": [
          "7.1008442336203994816890396621045692328806662239564431680497302098344582949999025333280526930883670678018013923E-108",
          "7.1008442336203994816890396621045692328806662239564431680497302098346118339614719922956043880645820476073750684E-108"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999198914626712648232173852082032070262"
    },
    {
      "row": 37,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000001549352209284864703672535274",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000001549352209284864703672535275"
        ],
        "im": [
          "2.4112970002123758019424843116582978409736582698223125167381901604003324948866563747223003580305607330810502770E-119",
          "2.4112970002123758019424843116582978409736582698223125167381901604003872720992087453116670610793094480674411788E-119"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999999999984506477907151352963274647272"
    },
    {
      "row": 39,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000019247013459151661021",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000019247013459151661022"
        ],
        "im": [
          "4.1603953565569903876365217334941588171508086133879091743545617338238596906369951829796230366297048147722755474E-131",
          "4.1603953565569903876365217334941588171508086133879091743545617338239584660358090029943777912386552529143500537E-131"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999807529865408483389802"
    },
    {
      "row": 41,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000157261619868",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000157261619869"
        ],
        "im": [
          "3.7846721762276986211734615219837959176486574906655140948556229339268410196158025327979758612092318140915219578E-143",
          "3.7846721762276986211734615219837959176486574906655140948556229339269345119574373847734608082496651004857922660E-143"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999998427383801332"
    },
    {
      "row": 43,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000863",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000864"
        ],
        "im": [
          "1.8762870560870315074037195833692068484105173814601475561903363186439614773445033649690444024963414238162744713E-155",
          "1.8762870560870315074037195833692068484105173814601475561903363186440095200380277202648669377916948720600362473E-155"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999991382"
    },
    {
      "row": 45,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "5.2224804946349473620428407573563376530561343029694363658510339480379444984369640921872681978850655180061650602E-168",
          "5.2224804946349473620428407573563376530561343029694363658510339480380826510244564628051429302130963233409860757E-168"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 47,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "8.3841834776057472158108767863355201293119073437089609358908835758787502471655189550074009804860233666153939311E-181",
          "8.3841834776057472158108767863355201293119073437089609358908835758789787324616549705386084202392450297367325872E-181"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 49,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "7.9559414973225283823263797912769386078908026324494258234243621059671746616999985417247601284380937696063782488E-194",
          "7.9559414973225283823263797912769386078908026324494258234243621059673974648791176271659695001329315939630777332E-194"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 51,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "4.5634138098171121357699318548415705276523670523501004457883951051966159439604524026124457503455927424061567646E-207",
          "4.5634138098171121357699318548415705276523670523501004457883951051967469827210760244608654880888223206081790526E-207"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 53,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "1.6149985312984713158828464385267500158348007190043483480138180314405504606607827766678288925187141637374027410E-220",
          "1.6149985312984713158828464385267500158348007190043483480138180314405979198708181971039328501850107260133952552E-220"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 55,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "3.5937497421525033583509740802794739423819523447391034472680776094470897837614704939350238140673768341823435772E-234",
          "3.5937497421525033583509740802794739423819523447391034472680776094471976752118661386383163611496177989674205752E-234"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 57,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "5.1168303941851659175572003484396451150804559365926428215333923838139452152694074830427017196628104005901275628E-248",
          "5.1168303941851659175572003484396451150804559365926428215333923838141019134545747156837292146140839105741514945E-248"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 59,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "4.7376171630986642804073771354545070519795861454122768703041442063908405011356788340847323668702318263442298207E-262",
          "4.7376171630986642804073771354545070519795861454122768703041442063909882924593475848232832037882035081277792462E-262"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 61,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "2.8957202162664806845071837496256666090925068012224917356147580683051649015607642419105523515873458268837113138E-276",
          "2.8957202162664806845071837496256666090925068012224917356147580683052568054651687110031423825484458569184606744E-276"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 63,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "1.1848893043433028193459781292547166595255355056597190015233998227797371721846368799395615048213150293820210602E-290",
          "1.1848893043433028193459781292547166595255355056597190015233998227797753893235750099831477112794015791478779466E-290"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    }
  ],
  "all_assertions_passed": true
}
```


# Appendix V. Complete signed crossing coefficient and uniform tail certificate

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

```python
"""Signed interval certificate for ALL logarithmic cutoff orders N>=1.
Finite orders 1..2047 are checked; N>=2048 has an analytic geometric bound.
The first-field harmonic tail l>=66 is enclosed analytically in every input.
"""
from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
ns={'__file__':str(p/'core.py'),'__name__':'core_for_alln'}
exec(compile((p/'core.py').read_text(),str(p/'core.py'),'exec'),ns)
R,C,F,rat,D=map(ns.get,['R','C','F','rat','D'])
fact=ns['factorial'];a,b=ns['a'],ns['b'];X=ns['xtail'];T=ns['t'];up=ns['up'];down=ns['down']
def sqrtR(x):
 x=R(x);assert x.lo>=0
 lo=x.lo.sqrt().next_minus();hi=x.hi.sqrt().next_plus()
 if x.lo==0:lo=D(0)
 assert lo>=0 and R(lo).sq().hi<=x.lo and R(hi).sq().lo>=x.hi
 return R(lo,hi)
def absR(z):return sqrtR(z.re.sq()+z.im.sq())
H={l:ns['core_exact'][l-2] for l in range(2,66)}
for l in [66,67]:
 e=(R(X)*rat(F(16**l,fact(l)))).hi;H[l]=C(R(-e,e),R(-e,e))
G={l:H[l]-H[l+2] for l in range(2,66)}
w66=rat(F(16**66,fact(66)))
# The tail of sum_(j>=66) t_j G_j in either parity has L1 bound 9 X w66.
Et=(9*R(X)*w66).hi
gr={l:T[l]*G[l] for l in G}
Hb={}
for l in range(2,68):
 z=sum((gr[j] for j in range(l,66,2)),C())
 Hb[l]=C(z.re+R(-Et,Et),z.im+R(-Et,Et))
fa=[(-l*(l-1)*G.get(l,C())+2*(2*l+1)*H[l+2]).conj() for l in range(66)]
fb=[(-l*(l-1)*gr.get(l,C())+2*(2*l+1)*Hb[l+2]).conj() for l in range(66)]
ha=[C(ns['ja'][l],ns['ya'][l]) for l in range(70)]
hb=[C(ns['jb'][l],ns['yb'][l]) for l in range(70)]
J=[]
# For l>=66, |f_R,l|_1<=12 X(l+1)^2 w_l and |A'_R,l|_1<=100 X(l+1)^3 w_l.
# Each J_R tail is bounded by 110000 X^2*67^5*w66^2.
assert F(16,67)**2*F(68,67)**5<F(1,4)
assert F(133,4**66)<F(1,10**30)
assert D('1e-12')<X<D('2e-12')
EJ=(110000*R(X)*R(X)*67**5*w66*w66).hi
for r,hs,ff in [(a,ha,fa),(b,hb,fb)]:
 hp=[-hs[1]]+[hs[l-1]-C((l+1)/r)*hs[l] for l in range(1,66)]
 ap=[(2*l+1)*[C(1),C(0,1),C(-1),C(0,-1)][l%4]*C(hp[l].re)+(fa[l]-(2*l+1)*[C(1),C(0,1),C(-1),C(0,-1)][l%4]*C(ha[l].re))*hp[l]/ha[l] for l in range(66)]
 jj=sum((C(rat(F(2,2*l+1)))*(C(r*r)*ff[l]*ap[l]+C(r)*ff[l]*ff[l]) for l in range(66)),C())
 J.append(C(jj.re+R(-EJ,EJ),jj.im+R(-EJ,EJ)))
sa,ca=ns['sincos'](a);sb,cb=ns['sincos'](b)
beta=(C(15/(16*b*b*b*cb*cb))*(J[1]-J[0])).conj()
def deriv(l,m):
 if l<m or (l-m)%2:return F(0)
 return F((-1)**((l-m)//2)*fact(l+m),2**l*fact((l-m)//2)*fact((l+m)//2))
assert F(16,67)*F(70,69)**6<F(1,3)
Ev=(20*R(X)*rat(F(16**66*69**6,fact(66)))).hi
vals={}
for label,den,tt in [('a',a*ca,[C(1)]*70),('b',b*cb,T)]:
 assert den.sq().lo>D('.81')
 for m in [2,3]:
  z=-sum((tt[l]*G[l]*C(rat(deriv(l,m))) for l in G),C())/C(den)
  vals[label+str(m)]=C(z.re+R(-Ev,Ev),z.im+R(-Ev,Ev))
aa,ap,bb,bp=[vals[k] for k in ['a2','a3','b2','b3']]


Aa=C(a)*aa;Ab=C(b)*bb;Aap=C(a)*ap;Abp=C(b)*bp
d=C(b-a);gap=Ab-Aa;D2=C(b)*beta
disc=gap*gap-4*d*D2
assert disc.im.lo>0
mag=absR(disc)
root=C(sqrtR((mag+disc.re)/2),sqrtR((mag-disc.re)/2))
rows=[]
for sign in [1,-1]:
 w=(-gap+sign*root)/(2*D2);r=C(a)+Aa*w
 assert absR(w).lo>0 and absR(r).lo>0
 ax=Aap*w;ay=Aa*w;bx=Abp*w;by=Ab*w+2*D2*w*w
 A=1+(ax*ax-ay*ay)/(r*r)
 B=1+(ax*bx-ay*by)/(r*r)
 Cn=1+(bx*bx-by*by)/(r*r)
 det=A*Cn-B*B;K=B*B/(A*Cn)
 assert absR(det).lo>0
 assert K.im.lo>0 or K.im.hi<0
 rows.append({'sign':sign,'w':w.ser(),'r':r.ser(),'A':A.ser(),'B':B.ser(),'C':Cn.ser(),'det':det.ser(),'K':K.ser()})
out={'scope':'Actual affine six-control complex latitude crossing limits, including complete signed second-control moment and infinite harmonic tails. These points are not proved to lie in the physical outgoing continuation domain.', 'D2':D2.ser(),'gap':gap.ser(),'disc':disc.ser(),'rows':rows,'all_assertions_passed':True}
(p/'angle.json').write_bytes(json.dumps(out,indent=2).encode('utf-8'))
print(json.dumps(out,indent=2))

```

```json
{
  "scope": "Actual affine six-control complex latitude crossing limits, including complete signed second-control moment and infinite harmonic tails. These points are not proved to lie in the physical outgoing continuation domain.",
  "D2": {
    "re": [
      "5950.6068686230146260938392876796536471603543237847631979203463896610063140063387968684658887760105308125762758",
      "5950.6068686230146260938437380455566108767781559165889687426570041265020755620649291847863672998924078043629138"
    ],
    "im": [
      "-23985.852017502103779281113916671477580133924965879680435451618514395752024116777092854866497533785967970148015",
      "-23985.852017502103779281109466305574616417501133715594541084699844348888492368725893034498593439319978441740737"
    ]
  },
  "gap": {
    "re": [
      "711.08580777105056824925451214430334102754169529603837901300745599042744435741378998313618146155524378197927333",
      "711.08580777105344050315412006489931830968483738705328691077833432099901273201010640743510942300233234010216568"
    ],
    "im": [
      "185.53090483356733603366991112970872278064105590081067173884441220933550089702743685405897997513023650871646217",
      "185.53090483357020828756951905030470006278419799182557963661529053990578354288823458560471875368534210814340242"
    ]
  },
  "disc": {
    "re": [
      "394295.61552922504660118933262527138356530187904222351401091543208955996211405325468801005639100120657498173020",
      "394295.61552923019722288785466927012128036149196582320978197840012537933708516503065180522997191442280097605235"
    ],
    "im": [
      "573930.75884923417969742080800565421400499371798648169042445090556106506637580602599032037783741554958469780364",
      "573930.75884923933031911933004965295172005333091049842473321052974621444735779217810924063716840902178308315727"
    ]
  },
  "rows": [
    {
      "sign": 1,
      "w": {
        "re": [
          "-0.0038544490040495226013995917514768247432091502810432607798448866136712092810858596577326298264074983462498946482",
          "-0.0038544490040492763552774399345656913703136399654504201498105857004353995259372588299185562549998259280378805727"
        ],
        "im": [
          "0.0015266788263454719595342611127130409217536019648758512760099436272727871787363374094042304034229825965255867464",
          "0.0015266788263456627973232331684821484677084315054565701219358374599873010105944076708384019780388889622320149766"
        ]
      },
      "r": {
        "re": [
          "7.4956747897003052186435580255912452784167345395283783294732917499426783097831401109894735446697899940980383933",
          "7.4956747897005194631280197728437161364590664397804298961807866584063996394574019218225064733485207578572425586"
        ],
        "im": [
          "-0.38829187118757942457318188803800381359624828796601991853744604734971859232407058677198847492867125455533537195",
          "-0.38829187118739444541956033033253623636385011145867698066917631813654237523575385276707088535870029554186190884"
        ]
      },
      "A": {
        "re": [
          "-24.681967398101215120713528171964956193508621784387394080205403464170038119239723529133003835828320241423896699",
          "-24.681967398091575230572125886101404497079989609316890539469109844515006023480420630810959281569850209865480729"
        ],
        "im": [
          "6.0297321258318577709220826772806328886298697026844962633851962084789308213955785237532325715787866730506328168",
          "6.0297321258391063714735727841694051838200876374120772898434535891530734729463656085098461769015370954788161741"
        ]
      },
      "B": {
        "re": [
          "1.1807521951004612613987614708530263781103731844485444384744574392615334731157683257484575419466412027855738374",
          "1.1807521951005592395066000776827642567887962821822975027186422611008056640780365846886804606616133170123729814"
        ],
        "im": [
          "0.12386895043100441072796415178798829495693416878802872791511300646918877622142820106746549626823159843879786316",
          "0.12386895043109217855368821899590992759525464181849768840941332645495379057763117863266027575956738394348958903"
        ]
      },
      "C": {
        "re": [
          "1.0075877506684534699806179049420886247059267944156291041977911395603753425558946061556793320607471012557157587",
          "1.0075877506684621533920424588224390291873595785479480769255827656623256257327091911470699864127887523188037330"
        ],
        "im": [
          "-0.012135338858445856297185322996976099842011339304568657375377999696305700245701176346484279503503122320458658228",
          "-0.012135338858436514374479011112623626295282465983828392721145714790892336043957591852198203037006737788740218161"
        ]
      },
      "det": {
        "re": [
          "-26.174907399506458821473425866230678366098065869240040746373884844471775667500898509861198486146338564498155851",
          "-26.174907399496134049907360492053814819104195371010083862811657229204239459916011742726803795523102468997883087"
        ],
        "im": [
          "6.0824911976163287867301300281564139966028733046623055740258082536783538164667731505407539694275783735382362308",
          "6.0824911976242638438617575161339497410937817575677661776971562409548065707125780403030727728570595401080021220"
        ]
      },
      "K": {
        "re": [
          "-0.049314287723492025555119416679541636740626395074368430476142583016149092826917852553366204166483090180848890508",
          "-0.049314287723405420180912071260420736409725143711575247828692867743782637510156656657506151026614380093410457101"
        ],
        "im": [
          "-0.024475488884833031694557587786530953001743947810014859874326283899605567476668456372766079248351442706210939514",
          "-0.024475488884778794519951810658761450473462173434710998230631825568065089243999673094796144308361623369281686828"
        ]
      }
    },
    {
      "sign": -1,
      "w": {
        "re": [
          "0.0042125850752353887679679002077156153101803558274028464688529405787278289053342334709691232463321536607006798477",
          "0.0042125850752356350140900647600854237148140087821768751255546906892823313590897376324891055103542197924190680968"
        ],
        "im": [
          "-0.031261579809463978667140011189505163601966959621759973584323976539412092142383351687834197156588180848315031652",
          "-0.031261579809463787829351019627062250737890461424333768576551714676763337510620578672577267748536525288474839965"
        ]
      },
      "r": {
        "re": [
          "-4.1026612878228577884074793218884168562046140504582481342872630600935262567944711966048532756237524530734002394",
          "-4.1026612878226117575323488994307431213496819796261640182408020200383468952902792134249138272891213728666469361"
        ],
        "im": [
          "21.369547381887769902280063973496427127189297985503473963899817008085769207474617462705154334915436592688387603",
          "21.369547381887986667824357782797860592135445137951503851136888297444069436337659327061367979007213555060678832"
        ]
      },
      "A": {
        "re": [
          "-172.12243738776781293440032732714818207339197273512521409313302973216518820866342283629823147428497197949080810",
          "-172.12243738774551515776578724443587916406137812556766207215647469477129841290201241822263292514473806476006067"
        ],
        "im": [
          "-55.201037886675227410396206242162603087353023695389880834874098588511409684245869949577883649956984545669617955",
          "-55.201037886653596733249730611239276446342112106884707997619354175180324468901759982301768956081589052963216146"
        ]
      },
      "B": {
        "re": [
          "-0.4519457330867286246065359454962725953059845391248471262187904266135985145747437950665672528239238648842856723",
          "-0.4519457330863632809399075175759060696873733926071672556982934679571605925355618847447345807265254507805454434"
        ],
        "im": [
          "-0.11959170700741799852519083529537724026835305517433315200764942645512023969961879821077541251969049495687552820",
          "-0.11959170700707282596229807445915277333570449317573616009092775847765559764817496575195400161193592267629798467"
        ]
      },
      "C": {
        "re": [
          "-3.0765322522753779029474791366620017163245483226481935454225673482581259537103153687661183586641029695706140248",
          "-3.0765322522745884058026692585851249183344955305868057791840362064718250025429483070574248568506497380158008061"
        ],
        "im": [
          "-3.0270214020485235577853975519490236638111481661994925522941450727910284614472950058125216699326091019456777371",
          "-3.0270214020476742819400191493131809394477453113572948848041798169221515132165174105646231173787387255945320905"
        ]
      },
      "det": {
        "re": [
          "362.25555409598478288921080393334854731983466143961792674600761662603856046830605307831761796407488492446067510",
          "362.25555409630204311241098015538817768999848347893133272780924998876832219366982110823960196443031706436639748"
        ],
        "im": [
          "690.73797723924861463780478941142081529091564639347531129026383665042370148087603845769587950396667792208279244",
          "690.73797723957281783377788024937974817211937875817414833416561613553740627921424183557512090259345586279749982"
        ]
      },
      "K": {
        "re": [
          "0.00023581710422425505490577245617392053037554121358235452368027401903860291344197881525906417559187385139491060788",
          "0.00023581710422537293493256202470511987860716701423618580529249254291864346017163087401029262053362480639885823451"
        ],
        "im": [
          "-0.00015123762464412398282276439347551175040483894693893252486234314684361337175297001414597173382882570568049038120",
          "-0.00015123762464294879984553357750389902550966308835654673858624235206257267211245225019055106543537376605081892325"
        ]
      }
    }
  ],
  "all_assertions_passed": true
}
```


# Proof of the new source-domain and coupled-geometry statement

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


# Appendix C: new exact certificate source and output

## c.py

```python
from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
ns={'__file__':str(p/'angle.py'),'__name__':'angle_for_characteristics'}
exec(compile((p/'angle.py').read_bytes(),str(p/'angle.py'),'exec'),ns)
C,R,D=ns['C'],ns['R'],ns['D'];a,b=ns['a'],ns['b']
A,B=ns['Aa'],ns['Aap'];absR=ns['absR'];sqrtR=ns['sqrtR']
disc=A*A-B*B
mag=absR(disc)
assert disc.im.lo>0 or disc.im.hi<0
sgn=1 if disc.im.lo>0 else -1
sq=C(sqrtR((mag+disc.re)/2),sgn*sqrtR((mag-disc.re)/2))
rows=[]
for sgn in [1,-1]:
 w=C(a)*(-A+sgn*sq)/(B*B)
 r=C(a)+A*w
 gap=C(b-a)+ns['gap']*w+ns['D2']*w*w
 rows.append({'sign':sgn,'w':w.ser(),'abs_w':absR(w).ser(),'r':r.ser(),'abs_r':absR(r).ser(),'affine_gap':gap.ser(),'abs_affine_gap':absR(gap).ser(),'simple_derivative_abs':absR(2*B*B*w+2*C(a)*A).ser()})
 assert absR(w).lo>0 and absR(w).hi<D('.001')
 assert absR(r).lo>1 and absR(gap).lo>1
 assert absR(2*B*B*w+2*C(a)*A).lo>0
for row in ns['rows']:
 wr=row['w'];w=C(R(*wr['re']),R(*wr['im']))
 assert absR(w).lo>D('.004')
out={'scope':'Full canonical inner characteristic limits and strict separation from both affine crossing limits; no field singularity assertion.','A':A.ser(),'B':B.ser(),'disc':disc.ser(),'rows':rows,'all_assertions_passed':True}
(p/'c.json').write_bytes(json.dumps(out,indent=2).encode('utf-8'))
print(json.dumps(out,indent=2))

```

## c.json

```json
{
  "scope": "Full canonical inner characteristic limits and strict separation from both affine crossing limits; no field singularity assertion.",
  "A": {
    "re": [
      "-707.77353567963169794157099245263519384643971563530924060314433379249483662288266704338376689250471135216084008",
      "-707.77353567963064167095932910157523489211011739439015559590507076195982270088874828817027266186118248087461062"
    ],
    "im": [
      "-179.59791369793277179540544346269207499324625521631823303654086241826596435809915629917144220044174849337006232",
      "-179.59791369793171552479378011163211603891665697539914802930159938773223084508116810786101126869076741878073102"
    ]
  },
  "B": {
    "re": [
      "-1930.8805177906353000787712234202140516795866242428337059695668537011009992520860661181100943949759257681337991",
      "-1930.8805177906342438081564520343316059716065291118182660693631538770717699882424778219526839703066368687378690"
    ],
    "im": [
      "9066.8297918087613347525928502511994671500837976901931652984675828981049758929472784554257995187280095703621537",
      "9066.8297918087623910232076216370819128580638928212086051986712827221518180291653007151805539836043170191203961"
    ]
  },
  "disc": {
    "re": [
      "78947790.866851269806584173692239295426948159054155079106026011984270986607885963334500945234157639581945942209",
      "78947790.866851294914309400501832330448413408884149528729098198658018978544134808266060529750094862745856759860"
    ],
    "im": [
      "35268159.307011839730351139491950892352887399678116082622560738527193927590449569290683511938873964260050218492",
      "35268159.307011864838076366301543927374352649508110532245632925200941666805009132284153912828139670942786641361"
    ]
  },
  "rows": [
    {
      "sign": 1,
      "w": {
        "re": [
          "-0.00051319815813297622506478070389263293240995898210559098543035362292642989412616414745793538076296619206545416537",
          "-0.00051319815813297538057595901846311494019042905925808192245886346469249067889880911065546232183443374866606064545"
        ],
        "im": [
          "0.00010766316109018979399246389425272893328432356703956535485587773505487852399096402319506656643562206062030035004",
          "0.00010766316109019064970821660341236722379173416131546716352033840379980264397769677083075831057625681789022110908"
        ]
      },
      "abs_w": [
        "0.00052436981774984967415443303226486912547930327729042549704930805522842281835315908446594050144329627067797529154",
        "0.00052436981774985067634630791795331061141423528235051737193654481963717189028002323077647424737727423611303484237"
      ],
      "r": {
        "re": [
          "4.8759736119090367804958111338278025881992449639691984969286777571421622428878923663344999016377298326632944245",
          "4.8759736119090381876849796190392549732601927905869373343773055209763007720908739507705235780599224767543595876"
        ],
        "im": [
          "0.015968182327053638796320549764721200195050227632778377901277084279734719739613977429149753545928849536436931606",
          "0.015968182327055051915280311380461740121834811891854755081839615912439691946266444380169262665448287411102468422"
        ]
      },
      "abs_r": [
        "4.8759997587038586784673470338384888959636960605766626562153481635250474087711178241132768019565494229501217705",
        "4.8759997587038600902767265173407436767110432324718461968268839961743318442400515916851374741911361905663373853"
      ],
      "affine_gap": {
        "re": [
          "2.8457872999168373449984151890454149611531712320846826795247593972159214496072601811053326917640538286090560138",
          "2.8457872999168399148566679119568255998153794964920707580905293630788809495815487561300129083700257107366544335"
        ],
        "im": [
          "-0.025353126651474963356682965155891298974435275902739178075170239454224118195045657946881155174811318994496084913",
          "-0.025353126651472387820272106136004393202627676241449995740260850825846859244963146741700730827829786075932939724"
        ]
      },
      "abs_affine_gap": [
        "2.8459002332125012749135343434554381946775089419891590473097784373248204710696276467125486536946423244268578139",
        "2.8459002332125038676143581092525220193175515105573688199951589691667982213608061045367341553355419981565899794"
      ],
      "simple_derivative_abs": [
        "83566.455165328633188854439899534594648810066895731785770477414757660533685994343345593754430240047130885126716",
        "83566.455165328907263715550006607678555335688336425501579278738763090098561607531741365021154527569127458790565"
      ]
    },
    {
      "sign": -1,
      "w": {
        "re": [
          "0.00043795186727199155335371314813684188113808915729108933856822975825805772287620998522897312296567717478083657237",
          "0.00043795186727199231902078788871690700205527308265588673234705019187496159202899171580690696776241927368870458432"
        ],
        "im": [
          "-0.000094657731674415622440528076331091561716664430594196976528130353403945812301680981562525652636114865715405228226",
          "-0.000094657731674414825596751784478325363486322067507528835189853774018871430472673099602504616391713228840894380824"
        ]
      },
      "abs_w": [
        "0.00044806464289516264174888259303154089622271031922862667687578995872615772971537437635355852764944455459797609898",
        "0.00044806464289516355847542187073475674475033075441346518473873238880823702989003814490258857405530297705491149393"
      ],
      "r": {
        "re": [
          "4.1664383852283656196866390207948948213147999704937722094969186022207745271324502379551763211348949733000744238",
          "4.1664383852283668672968782855078548678599961481089123803450804821013913915809624561386483858473216701786714466"
        ],
        "im": [
          "-0.011659004235549439400257283160371958001212480956800385438041812226023574593358036284966219049401936962365769891",
          "-0.011659004235548175323244285266155245934865555371765083608770924143832880754197118129928116097354221562886686618"
        ]
      },
      "abs_r": [
        "4.1664546979757400600803396810454392023859252096526054042051007236827062569641160799260246736812003952004520525",
        "4.1664546979757413112229651985353481167779810185549384182635144843299673881540625744277232185445731710811214152"
      ],
      "affine_gap": {
        "re": [
          "3.5599249978922353866994626286067401494710557123920558619470211540156378447729533136943214321921095738756436423",
          "3.5599249978922376304131814330058483215769522812478371248662087919042990610701744941565704132995742605714484595"
        ],
        "im": [
          "0.0090648502886504447985484957066077683433185193949338608053541318270635146443979664948700491323177203408015592812",
          "0.0090648502886527043697111224507489510078926706037957515139055431855595702949511590138216332528306232287544806766"
        ]
      },
      "abs_affine_gap": [
        "3.5599365390591989833057694663708495257134856788781518251324760049680623508335749135933961567842280091820678935",
        "3.5599365390592012327658770073862506513639107673884396879743325960633198016524168821348005069248481274732256390"
      ],
      "simple_derivative_abs": [
        "83566.455165328645226514507305438871689096456700262876762439708305889916302500576456522528074161978857547691008",
        "83566.455165328895226055482600681573693992927479725670199942897615868342438535206220707374115409861804331473767"
      ]
    }
  ],
  "all_assertions_passed": true
}
```

