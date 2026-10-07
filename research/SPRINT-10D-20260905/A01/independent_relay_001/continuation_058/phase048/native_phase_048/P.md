# Complete proof and dependency boundary

The exact statement is S.md. All normals, sources and domains have the meanings stated there. The result is a scoped test of an attempted original uniqueness argument, not a proof of that original target. No historical PASS, numerical candidate or uninspected theorem is a premise. We work with the actual physical field and Green function specified in the statement, not an arbitrarily chosen homogeneous replacement kernel. Elementary Green identities, spherical harmonic completeness, basic smooth elliptic regularity, and compactness/density facts are used below with their needed consequences explicitly derived. No theorem from the withdrawn paper is imported.

## 1. Radiation, uniqueness, smoothness and normalization

Let L=Delta+k^2 and Phi(x,y)=exp(ik|x-y|)/(4pi|x-y|), so L_x Phi=-delta_y. The actual Green kernel has this singular part and a smooth homogeneous scattered part near every pair of exterior points; it is zero on the whole old wall and outgoing in its first variable. Its symmetry G_D(x,y)=G_D(y,x) follows by applying the bilinear second Green identity to G_D(.,x),G_D(.,y) on a truncated exterior, excising their two distinct poles. The whole old-wall contribution is zero, the two pole limits give the difference of the Green values, and the outer term tends to zero. Indeed outgoing fields a,b satisfy a,b=O(r^-1), partial_r a=ik a+O(r^-2) and likewise for b, so the leading products cancel and the bilinear outer integral is O(r^-1). The same conclusions hold for fixed derivatives and for boundary-normal derivatives with source points in compact sets separated from the evaluated points.

Here are the exact elementary outgoing facts required for these arguments. Outside an enclosing sphere, expand a smooth homogeneous solution in spherical harmonics. Each coefficient solves the radial Bessel equation. Uniform Sommerfeld excludes the incoming Hankel term, leaving a_lm h_l^(1)(kr). Smooth fixed-sphere data give convergence on every more distant sphere. Equivalently, second Green identity gives, for x outside a fixed enclosing sphere S_R,

s(x)=integral_S_R [s(w) partial_n Phi(x,w)-Phi(x,w) partial_n s(w)]dS_w.

The outer integral in its derivation vanishes by Sommerfeld and the preceding outgoing radial expansion. The fixed-sphere formula gives all stated differentiated O(r^-1) and O(r^-2) bounds. Its far field is the corresponding integral with Phi replaced by exp(-ik theta.w)/(4pi). Zero far field forces every fixed spherical coefficient a_lm to vanish, because h_l^(1)(kr) has leading coefficient (-i)^(l+1) exp(ikr)/(kr). Completeness gives zero beyond that sphere. Interior analyticity and unique continuation give zero throughout a connected exterior. Analyticity follows, for example, from local constant-coefficient elliptic power expansions, or from the harmonic lift exp(kt)u(x).

An outgoing homogeneous field with zero WHOLE Dirichlet trace is zero: integrate its equation times its conjugate in the truncated exterior. The imaginary part of the old-wall term vanishes, and the outer flux tends to k times the squared L2 norm of the far field. This is zero, so the preceding argument applies. Smoothness up to a C-infinity wall for a smooth trace follows by flattening the boundary, tangential difference quotients for the uniformly elliptic equation, solving for the second normal derivative, and iterating. These facts justify the traces and ordinary boundary integrations used below. The argument does not assume analytic walls.

Existence of the actual scattering field/Green function is part of the physical setup in the statement, not a conclusion drawn from an auxiliary model. In particular all identities below hold for those actual solutions. For the ball test there is also the direct standard separated construction: expand the plane in spherical harmonics and in each degree subtract j_l(1)h_l^(1)(r)/h_l^(1)(1) times its incoming angular coefficient. The real Wronskian j_l y_l'-j_l' y_l=1/r^2 ensures h_l^(1)(1)!=0. The convergent series for j_l and the elementary finite expression for h_l give j_l(1)=O(1/(2l+1)!!), h_l^(1)(1) of size (2l-1)!!, and on each fixed 1<=r<=R the large-order quotient h_l^(1)(r)/h_l^(1)(1)=O_R(r^(-l-1)). Polynomial derivative factors are absorbed by the factorial incoming coefficients, giving convergence of all fixed derivatives up to the sphere. The far-field coefficients decay as O(poly(l)/((2l-1)!!(2l+1)!!)). Thus this is the actual outgoing whole-boundary solution, by uniqueness. The Green construction follows the same separated radial construction for a point source outside the ball. We will use exact angular projections, not truncate either series.

## 2. Pole accounting on the actual exterior

Fix y in E and x off Sigma, x!=y. On the unbounded integration domain E, set a(w)=G_D(x,w), c(w)=G_D(w,y), using the proved symmetry for a. Distributionally Lc=-delta_y, while La=-delta_x if x lies in E and has no pole in E when x lies in Q. Hence

integral_E (a Lc-c La)=(-1+1_E(x))G_D(x,y).

One can equally obtain this identity by deleting only the poles that actually lie in E and taking their small-sphere limits. The outward normal of E on Sigma is -n. The bilinear outer-sphere integral vanishes since BOTH kernels are outgoing in w. Consequently the same integral is -B(x,y), and

B(x,y)=(1-1_E(x))G_D(x,y).

This proves the first assertion of (A), with no assumption that a Green difference vanishes or that an original pair exists. In particular the integration domain contains exactly the y pole, not the x pole, when x lies in Q. Subtracting two equal Green values in this configuration discards the one surviving pole.

For the plane formula it is cleaner to use the bounded domain Q, avoiding any unstated direction-uniform limit. On Q, U is homogeneous and zero on boundary(D). For x in Q, apply the second Green identity to G_D(x,w) and U(w), excising x. It yields

U(x)=integral_boundary(Q) [G_D(x,w) partial_nQ U(w)-partial_nQ G_D(x,w) U(w)]dS_w.

On boundary(D), BOTH U and G_D are zero, so that whole contribution is zero (their normal derivatives are not declared zero). The remaining contribution is exactly V. When x lies in E, there is no pole of G_D(x,.) in Q and the same identity gives V=0. This proves V=1_Q U in G\Sigma directly for the SAME prescribed incident plane.

Finally for a compactly supported smooth test psi, distributional extension by zero gives

<LW,psi>=integral_Q U Lpsi
 =integral_boundary(Q) [U partial_nQ psi-psi partial_nQ U].

At the inner wall nQ=-nu_D and U=0; its contribution is +integral_boundary(D) psi partial_nu_D U. At Sigma nQ=n, giving the two displayed terms in (A). This derivation proves all signs without silently erasing either the Dirichlet trace layer or the normal layer. It holds whether or not Sigma is an additional zero wall.

## 3. Exact actual-plane ball countertest, retaining all modes

Work at k=1,d=e3,D=B_1. Angular brackets below mean unnormalized-area mean divided by 4pi. Averaging the Helmholtz equation over a sphere kills the spherical Laplacian, so the mean of the actual total field solves the degree-zero radial equation. The incident mean is j0(r)=sin(r)/r; the scattered mean is outgoing and therefore a multiple of h0(r)=-i exp(ir)/r. The WHOLE zero trace at r=1 fixes that coefficient. Thus

m(r):=<U(r)>=j0(r)-[j0(1)/h0(1)]h0(r)
 =[sin r-sin(1) exp(i(r-1))]/r.                         (3.1)

This uses an exact projection of the full physical problem; all other modes may be present. At r_*=1+pi/2, sin(r_*)=cos(1) and exp(i(r_*-1))=i. Hence m(r_*)=exp(-i)/r_*. By (A), V agrees with U there. Cauchy--Schwarz in angular measure gives

integral_|x|=r_* |V|^2 dS >=4pi r_*^2 |m(r_*)|^2=4pi.

For the Green test, let y=R eta with R>b. The angular mean in x of the free Phi(r omega,y), for 0<=r<R, is exp(iR)j0(r)/(4pi R). This follows from the radial mean equation, regularity at r=0 and the value Phi(0,y)=exp(iR)/(4pi R); it also follows by direct angular integration. The mean of G_D-Phi is an outgoing homogeneous radial field for r>1. Setting the total Green mean to zero at r=1 therefore gives

<G_D(r omega,R eta)>=[exp(iR)/(4pi R)]m(r),  1<r<R.    (3.2)

At r=r_*, the first identity in (A) supplies the claimed nonzero mean of B for EVERY R>b, independent of eta. Thus a claimed zero of that complete bounded-side Green integral fails for the actual nonempty Dirichlet background, before any passage to an incident plane.

We next check the full target trace, including an exact mode which does NOT vanish at b=1+pi. Let mu=omega.e3 and t(r)=<mu U(r)>. Integration by parts on S^2 uses Delta_S2 mu=-2mu and yields the degree-one radial equation. The incident projection is <mu exp(ir mu)>=i j1(r), with

j1(r)=sin(r)/r^2-cos(r)/r,
h1(r)=j1(r)+i y1(r)=-exp(ir)(r+i)/r^2.

The outgoing scattered projection and zero trace at r=1 therefore give

t(r)=i T1(r),  T1(r)=j1(r)-[j1(1)/h1(1)]h1(r).        (3.3)

Write s=sin(1), c=cos(1). At b=1+pi,

b^2(1+i)T1(b)=(-s+bc)(1+i)+(s-c)(b+i)
 =(b-1)(s+i c)=pi(s+i c).

Since |s+i c|=1 and |1+i|^2=2, |t(b)|^2=pi^2/(2b^4). Meanwhile (3.1) gives m(b)=0. Because <mu^2>=1/3, Cauchy--Schwarz gives <|U(b)|^2>>=3|t(b)|^2, whence

integral_|x|=b |U|^2 dS >=6pi^3/b^2>0.                (3.4)

No vanishing of the entire trace was inferred from its zero mean. Equations (3.1)-(3.4) also prove that the explicit outer sphere is NOT a same-plane zero wall. Scaling physical coordinates by k and rotating e3 to d gives corresponding actual tests for any fixed original k,d; the unit plane coefficient is preserved, with geometric lengths divided by k and the corresponding surface-area scaling.

## 4. The full smooth layer kernel and why the spectral repair stops

The Green correction G_D-Phi is smooth on a neighborhood of Sigma x Sigma: this compact surface is separated from boundary(D), and the free singularity has been subtracted. Thus S_D has the usual single-layer continuity and normal jump

partial_n(S_D phi)_+ - partial_n(S_D phi)_-=-phi.      (4.1)

For completeness, the leading kernel is 1/(4pi|x-w|). In a flattened tangent chart its normal derivative integrates -h/(4pi(|z|^2+h^2)^(3/2)) against the local density; integration on the plane tends to -sign(h)phi/2. Curvature and density-subtraction remainders have the same limit from both sides. The exp(ik|x-w|) correction is less singular and contributes no jump. Subtracting the two limits gives (4.1). The smooth Green correction contributes no jump. Local elliptic regularity gives smooth one-sided limits for a smooth density.

Suppose K_D phi=0. The field S_D phi is outgoing on E and has zero trace on its WHOLE boundary Sigma. By section1 it is zero on E. On Q it is a smooth eigenfunction v, zero on Sigma by continuity and zero on boundary(D) since the Green kernel is zero there. Formula (4.1) now says partial_n v=phi on Sigma. Conversely, if v is a smooth Dirichlet eigenfunction on Q, the bounded-domain identity used in section2, with v in place of U, gives

S_D(partial_n v)=v on Q, and S_D(partial_n v)=0 on E.

This proves surjectivity and injectivity of the stated correspondence: if its normal density is zero, this representation itself gives v=0. It retains the entire inner wall and the outgoing background, not a free-space replacement of the Green operator.

The eigenspace is finite-dimensional. Zero extension embeds H_0^1(Q) into H_0^1 of a fixed cube. For a normalized eigenfunction its gradient norm is k. In the cube's sine basis, the squared coefficient tail above eigenvalue Lambda is at most k^2/Lambda. A bounded family has finite-dimensional bounded heads and uniformly small tails, hence is L2 precompact. An infinite orthonormal family of eigenfunctions is impossible. Since the equation and Dirichlet form are real, real and imaginary parts remain eigenfunctions, and a real basis spans its complexification. Smoothness follows from the smooth-wall regularity already explained. No conclusion that an arbitrary complex combination is a scalar multiple of one real member follows from this.

For any actual U in (A) and any such v, apply bilinear Green identity to U,v on Q. Both solve the same homogeneous equation. Both traces vanish on boundary(D), while v is zero on Sigma. The remaining equality is exactly

integral_Sigma U partial_n v=0.                       (4.2)

This holds without imposing U|Sigma=0. Complex conjugation can be inserted on v if desired because the whole eigenspace is closed under conjugation; the bilinear formulation suffices and avoids any division by a normal trace at its zeros.

In the explicit test Q={1<r<1+pi}, v0=sin(r-1)/r is positive inside, zero on both spheres, and Lv0=0. The entire complex Dirichlet eigenspace at1 is span_C(v0). Here is the complete simplicity argument. For f smooth and compactly supported in Q, expansion of grad(v0(f/v0)) and integration by parts using -Delta v0=v0 yields

integral_Q (|grad f|^2-|f|^2)=integral_Q v0^2 |grad(f/v0)|^2.

For any H_0^1 eigenfunction z at1, choose f_j converging to z in H^1. The left side tends to zero. On each compact subset of Q, division by positive smooth v0 is continuous in H^1, so grad(z/v0)=0 there. Connectedness makes z/v0 constant. Its outer derivative is v0'(b)=-1/b. Thus the full kernel compatibility (4.2) here is exactly the zero mean already proved in (3.1), whereas (3.4) proves the entire actual trace is nonzero. The repair by all eigenfunction compatibility equations therefore fails on this actual original-plane field, not merely on arbitrary loads.

Finally, in the hypothetical strict nested original-pair situation, equality of the full far fields gives equality of actual total fields on E by the radiation uniqueness and analytic continuation proved in section1. The inner total U therefore has zero trace on Sigma in addition to boundary(D). It is nonzero on Q: otherwise analyticity through the connected G would give U=0 throughout G, contrary to |U|=1+O(1/r) at infinity. Then (A) reduces to a single layer equal to that NONZERO eigenfunction on Q and zero on E. Its normal jump is exactly its nonzero normal source, not zero. The zero extension has both signed wall sources as stated in (A). This is the legitimate corrected conclusion. It does not refute the original uniqueness conjecture, because this paragraph assumes an actual pair; it does not construct one.

## 5. Exact primary comparison and first unsupported implication

Selected source: G. Liu, arXiv:1610.03237v1 and v5, 'Uniqueness of scatterer in inverse acoustic obstacle scattering with a single incident plane wave', primary URLs https://arxiv.org/pdf/1610.03237v1 and https://arxiv.org/pdf/1610.03237v5. The current primary record https://arxiv.org/abs/1610.03237 labels v8 withdrawn for a proof gap. This withdrawal is provenance, NOT a proof of an error or of the conjecture's negation. The complete accessible v1 proof and the complete v5 main argument/definitions were read through the public PDF text service; direct local PDF/source retrieval returned406 and is not claimed successful. No statement from the paper is used as a black box; the necessary kernel identities were proved above.

In v1, the continuations after (4.12) and (4.20) cross a source surface. In v5, (4.6) sets the two-Green boundary integral to the difference of equal Green values although its stated configuration has only the y pole inside the integration domain. Our (A) supplies the surviving bounded-side Green term; (B) proves it can be nonzero for an actual physical background and the SAME unit plane. Subsequent zero bounded-side plane and zero derivative-jump conclusions do not follow. This identifies a particular exact failed implication, not an audit of every version or a worldwide novelty claim.

The proposed spectral repair in NEXT_ACTION reaches the full kernel in (C). To make its multiplicity warning concrete without invoking an unproved physical pair, here is a complete elementary auxiliary test. At k=1 take the inner ball B_1 and set

R(r)=j1(r)y1(1)-y1(r)j1(1),
y1(r)=-cos(r)/r^2-sin(r)/r.

The Wronskian gives R(1)=0,R'(1)=-1. The nonzero sinusoidal leading term of R as r tends to infinity has infinitely many sign changes, so there is a first zero b1>1. It is simple by uniqueness for the second-order radial ODE. The shell 1<r<b1 has the two real independent smooth eigenfields R(r)omega_1 and R(r)omega_2. Their combination R(r)(omega_1+i omega_2) is not a complex constant times a real field: at two equatorial directions its nonzero values have ratio i. Its two whole spherical walls and a nonzero outgoing part are also real physical auxiliary data, since the full radial field decomposes as

q=[y1(1)-i j1(1)]j1(r)(omega_1+i omega_2),
s=i j1(1)h1(r)(omega_1+i omega_2).

The power series for j1(r)/r makes q entire on C^3; it solves Helmholtz, and s is outgoing and singular only at0 inside both balls. Also j1(1)=sin(1)-cos(1)>0: sin(1)>=5/6 and cos(1)<=13/24 suffice. Thus s is nonzero, and section1 uniqueness makes these actual scattering solutions for q on both balls. This is a classical separated AUXILIARY incidence example, not the unit plane and not an original counterpair. It refutes only a proposed phase argument which uses real spectral structure, both whole walls and outgoing continuation while failing to use the exact incident plane. It does not refute a fixed-plane-only rigidity conjecture.

More decisively for the separate compatibility repair, those equations hold for the actual ORIGINAL-plane field even when its whole target trace is nonzero, by (B). Source retention, Green representation, separated eigenfields and spectral simplicity are antecedents. The new work here is their complete actual-background pole test and the explicit original-plane repair test, not a new general physical exclusion. Exactly the remaining original implication is to eliminate or realize the selected actual nonzero shell field with its complete second zero boundary and the prescribed plane. Neither is achieved by this proof.
