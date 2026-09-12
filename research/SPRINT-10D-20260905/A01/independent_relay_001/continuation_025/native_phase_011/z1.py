from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode())
S=r"""# Actual azimuthal source continuation and its Sobolev barrier

## statement
For each of the ACTUAL canonical affine and exponential-gap six-control families, take the complete prescribed selected field phi_t (including its full W and gauge) and its actual outward-shell normal densities gamma_a,t and gamma_b,t relative to dOmega. Use k=1,d=e_z, a,b the first two positive j1 zeros, E_l=(2l+1)!!, a_*=5a/4 and c_*=3b/4. Let Y_lm be the standard complex orthonormal harmonics with Y_lm(R_lambda theta)=lambda^m Y_lm(theta), where R_lambda acts by (Psi,Psi_-,mu)->(lambda Psi,lambda^-1 Psi_-,mu). Define the ACTUAL moments
 Z_lm(t)=i integral j_l(rho_a(t,theta)) conjugate(Y_lm(theta)) gamma_a,t(theta) dOmega,
 Q_lm(t)=i integral h_l^(1)(rho_b(t,theta)) conjugate(Y_lm(theta)) gamma_b,t(theta) dOmega.

There exist epsilon>0, t0>0 and C independent of small real t!=0 and lambda such that, whenever |t|<t0 and |t|(|lambda|+|lambda|^-1)<epsilon,
 (sum_m |lambda^m Z_lm(t)|^2)^(1/2) <= C(|lambda|+|lambda|^-1) a_*^l/E_l,
 (sum_m |lambda^m Q_lm(t)|^2)^(1/2)/E_l <= C(|lambda|+|lambda|^-1)c_*^(-l-1)/(2l+1)
for EVERY l>=0. The actual normal densities have holomorphic H^4-valued continuations in this lambda annulus, with the same C(|lambda|+|lambda|^-1) bound. Both complete physical wall traces, full canonical first field and real admissible walls are retained. The moment estimates come from the actual densities, not arbitrary loads or a finite section.

Consequently the SAME outgoing series continues normally on the radial cover to r R_lambda theta for theta real and |r|>a_* throughout this annulus; the SAME regular series continues there for |r|<c_*. More precisely the series are holomorphic in (r,lambda) on these domains for every fixed real theta and normally convergent uniformly on compact r,lambda sets and theta in the real sphere. No single-valued complex-Cartesian assertion across the radial deck flip is made. The outgoing branch and its real exterior far field are unchanged.

This is an azimuthal continuation of the actual source, of width log(1/|t|)+O(1), not an all-radius or globally entire-incidence statement. The complete characteristic-barrier theorem in the appended statement S.md also holds: both actual inner characteristic branches have |w_chi(t)|<0.001, both affine crossings |w_cross(t)|>0.004 for small t, and every whole-sphere complex-azimuth path to either crossing meets a characteristic rotation where the finite-complement Sobolev inverse fails. Thus enlarging the admissible annulus by that full inverse cannot reach those crossings. This does not exclude special-source or more general contour continuation beyond the proved domain.

The original fixed-k,d coefficient-one-plane uniqueness/counterpair goal remains UNRESOLVED. No full entire-incidence two-frame or plane endpoint is asserted.
"""
Z=r"""# Proof of the actual azimuthal source continuation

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

Reproduction: z1.py materializes exact S2/P2/req2 with write_bytes and includes complete S/P from req1 as a proof dependency, never its verdict. The fresh core/angle/c arithmetic and logs are already embedded there. No additional finite approximation, installation, model route or external theorem is used in this added analytic proof.
"""
put('S2.md',S);put('Z.md',Z)
P=Z+'\n\n# Appended complete characteristic statement\n\n'+(p/'S.md').read_bytes().decode()+'\n\n# Appendix P: complete characteristic and carrying proof\n\n'+(p/'Pr.md').read_bytes().decode()
put('P2.md',P);put('req2.json',json.dumps({'statement':S,'proof':P},indent=2))
put('bind2.json',json.dumps({n:{'bytes':(p/n).stat().st_size,'sha256':hashlib.sha256((p/n).read_bytes()).hexdigest()} for n in ['S2.md','P2.md','req2.json']},indent=2))
print(json.dumps({'statement_bytes':len(S.encode()),'proof_bytes':len(P.encode())}))
