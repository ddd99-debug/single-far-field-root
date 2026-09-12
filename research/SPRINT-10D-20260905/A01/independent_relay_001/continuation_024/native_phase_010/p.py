from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
S=r'''# Exact physical test of automatic angular regularity

Fix any k>0 and d in S^2. For every real t with 0<|t|<=1/1000, there are two explicitly defined distinct nested bounded open one-sided real-analytic (hence C-infinity) obstacles D_1(t) and D_2(t) in R^3, each with connected exterior, with the following properties.

Write r=k|x|, z=k d dot x, j0(r)=sin(r)/r with its entire removable value. Set

 q_t(x)=(1-it) j0(k|x|)+t cos(k d dot x),
 s_t(x)=t exp(ik|x|)/(k|x|),
 V_t(x)=q_t(x)+s_t(x)=j0(r)+t cos(z)+t cos(r)/r.

The walls are the unique radial roots r=rho_n(t,theta) in |r-n*pi|<1/10, n=1,2, of V_t(r theta/k)=0, and D_n(t) consists of the origin and all x!=0 with k|x|<rho_n(t,x/|x|). The field q_t is globally entire, including holomorphic extension to C^3. The same s_t is the actual outgoing sound-soft scattered field for q_t on BOTH obstacles, the whole boundary traces vanish, and its common far field is the nonzero constant t/k. Its only real singularity is the origin, strictly inside both obstacles.

In the connected shell D_2(t) minus closure(D_1(t)), k^2 is the first Dirichlet eigenvalue and its entire complex eigenspace is exactly span_C(V_t). More strongly, the COMPLETE vector space of globally entire Helmholtz incidences q for which these two fixed obstacles have the same full complex scattered far field is exactly span_C(q_t). Here the far field may depend on q; no prescribed-value fiber is substituted.

No nonzero member of this one-dimensional incidence space has an L2(S^2) Herglotz angular density. In particular there is no nonzero L2-density incidence shared by the pair, even though their entire-incidence ambiguity space is nonzero. The unique finite-measure density of q_t is

 mu_t=(1-it)/(4*pi) dOmega + (t/2)(delta_d+delta_{-d}).

The original coefficient-one traveling plane exp(ik d dot x) does NOT belong to this space. Thus the construction refutes automatic L2 angular regularity under actual whole zero walls, globally entire incidence, nonzero outgoing scattering and a finite (indeed one-dimensional) shell kernel. It does not construct a same-single-plane counterpair or prove full-class uniqueness. It does not classify the prior canonical six-control families or their prescribed first field.
'''
P=r'''# Complete proof and dependency closure

## Scope, definitions and dependencies

An entire Helmholtz incidence here is a complex C-infinity function on all of real R^3 satisfying (Delta+k^2)q=0. The constructed q_t has the stronger holomorphic C^3 extension. The physical scattered field is smooth on the connected obstacle exterior, has the Sommerfeld outgoing condition, and has expansion s(x)=exp(ik|x|)F(x/|x|)/|x|+O(|x|^-2). Equality means equality of this full complex F at every direction. Obstacles are actual bounded open one-sided smooth sets; their whole boundaries carry zero total trace. The construction uses a special allowed nested pair only to test a proposed global regularity implication. Its incidence is explicitly auxiliary and is not relabeled as the original plane.

No phase001--009 theorem or historical verifier response is a premise. All needed geometry, spectral simplicity, measure uniqueness and scattering continuation facts are proved below. Basic integration by parts, the implicit function theorem, completeness of spherical harmonics, the fundamental solution of the constant Helmholtz equation and density defining H_0^1 are used with their ordinary meanings; the necessary consequences are detailed here.

Primary grounding: J. A. Barcelo, M. Folch-Gabayet, T. Luque, S. Perez-Esteva, M. C. Vilela, The Fourier extension operator of distributions in Sobolev spaces of the sphere and the Helmholtz equation, arXiv:2004.01508v1, paper_id BF2004.01508. In that paper E f(x)=<f,exp(-ix dot .)> on S^(d-1), k=1, and a Herglotz wave has f in L2; an alpha-Herglotz wave has f in H^alpha. Corollary 1.11 states precisely: an entire solution u of (Delta+1)u=0 in R^d is E of a distribution on S^(d-1) if and only if there is alpha>=0 with sup_(R>0) R^-1 integral_(|x|<R) |u(x)|^2/(1+|x|^2)^alpha dx finite. The proof uses Propositions 1.9 and 1.10, spherical harmonic/Bessel expansions, and the union of negative Sobolev spaces; those propositions and the corollary proof were read. Their Bessel estimates invoke earlier sources, which are NOT imported here. The complete specialized finite-measure argument we need is proved in Lemma 4. The paper's minus Fourier sign changes by theta -> -theta; its k=1 changes by x -> kx. Neither operation removes atoms. The earlier Hartman--Wilcox characterization quoted on its page 2 is background only and is not used as a black box. BF.pdf/BF.txt and dl.json preserve the actual primary retrieval. Native theorem search was used first. Other retrieved medium/elastic, approximation-density and inside-outside results are not premises.

## Lemma 1: exact full zero walls and their sign

Put mu=d dot theta and

 W_t(r,mu)=r V_t(r theta/k)=sin r+t cos r+t r cos(r mu).

Let h=1/10 and I_n=[n*pi-h,n*pi+h], n=1,2. For 3<pi<4 all radii in these intervals and the interval between them lie in (0,9). For |t|<=1/1000, throughout this range,

 |t cos r+t r cos(r mu)| < 1/100,
 |partial_r W_t-cos r|
 =|t[-sin r+cos(r mu)-r mu sin(r mu)]| < 11/1000,   (1)

uniformly for -1<=mu<=1. At the endpoints of I_n, |sin r|=sin h >= h-h^3/6 =599/6000 >9/100. The perturbation in (1) is smaller, so W_t has the same opposite endpoint signs as sin r. In I_1, cos r<=-cos h and in I_2, cos r>=cos h, while cos h>=1-h^2/2=199/200. Thus partial_r W_t is negative on I_1 and positive on I_2, with absolute value greater than 199/200-11/1000=123/125. The endpoint signs and strict monotonicity give one and only one root rho_n(t,theta) in the interior of I_n.

The function W_t is real analytic in r,t,mu and its r derivative never vanishes at a root. The analytic implicit function theorem gives local analytic root functions. Their uniqueness makes these local functions agree, giving a global analytic function of t and theta, including the poles of the coordinate mu. More explicitly theta -> d dot theta is globally analytic on S^2, so there is no coordinate division at a pole. Compactness and the strict bounds also give local extensions at t=+/-1/1000. The graphs are smooth embedded spheres with positive radii. D_n is a bounded open star-shaped set containing the origin, has exactly the indicated one-sided smooth boundary, and has connected exterior: radial paths out to a sphere of radius greater than all rho_n connect its points. The bands are disjoint, so closure(D_1) is strictly inside D_2, and the two obstacles are distinct.

Between the two roots, W_t is strictly negative. On I_1 above its root this follows from its negative derivative; on I_2 below its root it follows from its positive derivative. On the intervening interval [pi+h,2*pi-h], sin r<=-sin h<-9/100, whereas the perturbation has magnitude less than 1/100. This proves the sign everywhere between the walls. In particular the shell Omega_t=D_2 minus closure(D_1) is connected and V_t<0 there. At both whole walls the radial derivative of V_t equals (partial_r W_t)/r and is nonzero. No critical zero has been discarded; these particular walls have none.

## Lemma 2: physical fields and scattering uniqueness

The functions j0(k|x|), cos(k d dot x) solve the Helmholtz equation everywhere. For j0 this follows either by the radial ODE or its power series

 j0(k|x|)=sum_(m>=0) (-1)^m k^(2m)(x dot x)^m/(2m+1)!,

which converges on every compact subset of C^3 and solves the equation term by term. The cosine is entire as well. The function exp(ik|x|)/(k|x|) solves the same equation away from 0 and is outgoing. Its radial radiation residual is exactly -exp(ik|x|)/(k|x|^2). The displayed q_t and s_t are therefore valid entire and outgoing fields, and Euler's formula proves their exact sum V_t. Since 0 lies inside both obstacles, there is no singular exterior source. Lemma 1 gives zero on each entire boundary. The far field of s_t in the stated convention is exactly t/k, which is nonzero for t!=0.

Here are the continuation and uniqueness facts used both for this assertion and below. A Helmholtz solution on a connected open set is real analytic: in a ball strictly inside that set use Green representation on a slightly larger ball with the fundamental solution exp(ik|x-y|)/(4*pi|x-y|). Source and evaluation points are separated near the ball center, so its kernel is real analytic there and the integral has convergent local differentiated power series. Covering by balls proves analyticity, and continuation of overlapping power series proves that a solution zero on one open subset is zero on the connected set.

An outgoing Helmholtz field outside a ball has spherical-harmonic coefficients satisfying the radial ODE. Its outgoing coefficient of degree l,m is a_lm h_l^(1)(kR); the incoming solution h_l^(2) is excluded by Sommerfeld. For each fixed l,m, h_l^(1)(kR)=(-i)^(l+1) exp(ikR)/(kR)+O(R^-2), so the corresponding far-field coefficient is a_lm(-i)^(l+1)/k. Consequently zero far field makes every a_lm zero and hence the field zero outside the ball. Analytic continuation proves Rellich uniqueness on any connected exterior. This argument takes the far-field coefficient at each fixed degree; it does not exchange a large-radius limit with an unbounded degree limit. Smooth compact-boundary outgoing fields have the far-field expansion with its derivative, as follows by differentiating their exterior Green representation on a fixed sphere enclosing the boundary.

If an outgoing field has zero whole Dirichlet trace on a smooth obstacle, integration of its equation times its complex conjugate over its exterior truncated by a large sphere gives zero imaginary flux on that sphere. The far-field expansion then gives k integral_(S^2)|F|^2=0; Rellich and continuation give zero field. This proves uniqueness of the actual scattered field for a specified entire incidence (the difference of two candidates is outgoing and has zero boundary). Our explicit candidate therefore is the actual s_t on each obstacle. The same argument with no inner boundary proves that an entire Helmholtz solution which is outgoing outside a ball is identically zero. All boundary terms used here are genuine physical boundary terms; the Dirichlet trace is what removes their flux, not a discarded normal-derivative source.

## Lemma 3: complete shell eigenspace by the ground-state identity

Let v=-V_t on Omega_t, so v>0, v is smooth on its closure, v=0 on its whole boundary and (Delta+k^2)v=0. For every complex f in C_c^infinity(Omega_t), direct differentiation and integration by parts give

 integral (|grad f|^2-k^2|f|^2)
       = integral v^2 |grad(f/v)|^2 >=0.                    (2)

For completeness write f=v w. Then

 |grad(vw)|^2=v^2|grad w|^2+grad v dot grad(v|w|^2).

Integrate the second term and use -Delta v=k^2 v; compact support supplies no boundary term. This proves (2), for complex f as well as real f. By density it proves nonnegativity of the form on H_0^1(Omega_t). The smooth zero-trace v lies in H_0^1; integration by parts gives its form value zero. Thus k^2 is the bottom Dirichlet eigenvalue in its variational definition, and is attained by v.

Let phi be ANY weak H_0^1 Dirichlet eigenfunction at k^2. Its weak equation tested against phi gives form value zero. Choose f_j in C_c^infinity converging to phi in H^1. Their form values converge to zero. On any compact interior set K, positivity and smoothness of v imply f_j/v -> phi/v in H^1(K). Identity (2) therefore gives

 integral_K v^2 |grad(phi/v)|^2=0.

Exhaust the connected shell by compact sets. The weak gradient of phi/v is zero everywhere, so phi/v is constant on Omega_t; for example its distributional derivatives vanish on every small ball, where convolution yields a constant, and these constants agree on overlaps. Hence phi is a complex scalar multiple of v. This proves simplicity and the ENTIRE shell eigenspace without any finite-mode truncation, spectral-gap approximation, assumed boundary regularity of an arbitrary weak eigenfunction, or black-box simplicity theorem.

## Lemma 4: finite angular measures are uniquely determined by their waves

For a finite complex Borel measure mu on S^2 define

 H mu(x)=integral_(S^2) exp(ik x dot theta) dmu(theta).

This function is entire. The integral formula and sphere area measure give H(dOmega)=4*pi*j0(k|x|): rotate x to the polar axis and integrate 2*pi integral_-1^1 exp(ik|x|s) ds. Also H delta_d=exp(ik d dot x).

The map H is injective on finite measures. To prove this, regard mu as its pushforward finite measure nu on R^3 by theta -> k theta. If H mu=0 on all real x, its ordinary Fourier transform is zero (changing the sign of x if necessary). For epsilon>0 convolve nu with the normalized Gaussian G_epsilon(y)=(4*pi*epsilon)^(-3/2)exp(-|y|^2/(4*epsilon)). The elementary Gaussian Fourier integral and Fubini give

 (G_epsilon*nu)(y)=(2*pi)^(-3) integral_R3
        exp(i y dot xi) exp(-epsilon|xi|^2) hat(nu)(xi) dxi=0.

Fubini is justified by finiteness of nu and integrability of the Gaussian multiplier. For every compactly supported continuous test function a, its convolution with this Gaussian tends uniformly to a, so integral a dnu=lim integral a(y)(G_epsilon*nu)(y)dy=0. Thus nu=0 and mu=0. This proves the asserted injectivity, including all normalizations relevant here.

Since L2(S^2) is contained in L1(S^2) on the finite-area sphere, any L2 Herglotz density defines a finite absolutely continuous measure. The exact formula for q_t now yields the unique finite-measure density

 mu_t=(1-it)/(4*pi)dOmega+(t/2)(delta_d+delta_-d).      (3)

For t!=0 this has two nonzero atoms at the distinct points d and -d. It cannot equal any absolutely continuous measure and hence cannot equal an L2-density Herglotz wave. Every nonzero scalar multiple has the same obstruction.

There is an optional exact all-degree check, not a numerical truncation. With orthonormal spherical harmonics, the atomic part of (3) has degree-l coefficients t times evaluation at d for even l, and zero for odd l. The addition identity sum_m |Y_lm(d)|^2=(2l+1)/(4*pi) follows from rotation invariance and integration of this constant over the sphere. Thus for every integer N>=1 the squared coefficient sum in positive even degrees 2 through 2N is exactly

          t^2/(4*pi) sum_(m=1)^N (4m+1)
        = t^2/(4*pi) (2N^2+3N).                       (4)

The surface-density part contributes only degree zero. Formula (4) diverges as N tends to infinity, confirming the full angular failure with no cutoff/precision inference.

## Final theorem: complete ambiguity classification and the original-plane test

All assertions about geometry, fields, whole traces, nonzero common far field and the simple shell eigenvalue follow from Lemmas 1--3. It remains to classify every globally entire incidence for the SAME two fixed obstacles.

Let q be any such incidence with actual outgoing scattered fields s_1,s_2 having the same full far field. Since the obstacles are nested, their common exterior is G_2, connected, and Lemma 2 gives s_1=s_2 there. Therefore the total U_1=q+s_1 has zero trace on the outer wall as well as on its own inner wall. It is smooth throughout a neighborhood of the closed shell from its exterior side and up to its own smooth boundary; the usual sound-soft solution has this regularity for smooth incident data. In particular its shell restriction belongs to H_0^1, solves the equation weakly, and has zero on BOTH complete walls. If desired only this H^1 trace fact is needed in what follows, not higher boundary derivatives.

Lemma 3 gives U_1=c V_t on the shell for some c in C. Both fields solve Helmholtz on connected G_1, because V_t's only singularity is 0 inside D_1. Analytic continuation gives U_1=c V_t on all G_1. Hence

          q-c q_t = c s_t-s_1 on G_1.                (5)

The left side is globally entire and the right side is outgoing outside a ball. The entire-outgoing uniqueness proved in Lemma 2 makes both sides zero. Thus q=c q_t, s_1=c s_t, and by continuation s_2=c s_t on G_2. Conversely every c q_t has precisely those outgoing scattered fields and zero whole boundaries by the explicit construction. This establishes the complete incidence ambiguity space, not only a selected eigendirection or a finite incident ansatz.

If the original exp(ik d dot x) were in this space, Lemma 4 would force delta_d=c mu_t as finite measures. At the singleton {-d}, the left side has zero mass, while the right has c t/2. Since t!=0 this gives c=0, contradicting mass one at d. Thus the prescribed coefficient-one plane is excluded for these actual obstacles. In fact no nonzero single traveling plane belongs, but only the prescribed one is needed for the downstream test.

The proposed regularity claim is therefore false in the strongest exact sense relevant to that test: the complete ambiguity space for an actual admissible pair is one-dimensional, nonzero, and consists (apart from zero) entirely of non-L2 angular incidences, even though the incidences are globally entire, bounded on real space, and have nonzero outgoing scattered fields. Restricting to L2 incident densities would erase this entire physical ambiguity space. Compact far-field smoothing and finite-dimensional interior eigenspaces cannot by themselves justify that restriction.

This does NOT give an original counterpair: q_t contains both opposite plane atoms and a smooth spherical density. The subsequent exact classification prevents extraction of just one atom within these fixed walls. It also explains why a simple shell cannot supply the required two independent real total components. No conclusion about failure of a degenerate coupled repair, the previous analytic six-control family, or physical fields without global radial complex continuation follows.

Reproducibility: p.py writes this exact proof, S.md and req1.json with write_bytes. The optional check.py verifies the rational uniform root margins and the closed-form coefficient sum using exact fractions and integers; it does not certify an original counterpair or replace this infinite argument. All source files and actual fresh verifier responses are retained. Original Goal UNRESOLVED; the new proof is a standalone physical counterattack and an executed single-plane exclusion for its own actual pair.
'''
put('S.md',S);put('P.md',P)
put('req1.json',json.dumps({'statement':S,'proof':P},ensure_ascii=False,separators=(',',':')))
print(json.dumps({'statement_bytes':len(S.encode()),'proof_bytes':len(P.encode())}))
