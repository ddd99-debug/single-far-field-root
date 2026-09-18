Run_id: 20260918T002304Z_a5b57fced903. Statement: # Critical zero-wall analyticity and its two-wall contact boundary

This is a standalone scoped statement, not the original uniqueness alternative. Fix k>0. In (B), d in S2 is fixed and every physical field uses the SAME coefficient-one plane exp(ik x dot d).

(A) Let M be an embedded C-infinity hypersurface in an open subset of R^n. If a real-analytic function f, nonzero as a germ at each point in question, vanishes on M, then M is real analytic there, including points where every first derivative of f vanishes. Consequently a smooth zero-wall patch of a nontrivial analytic complex Helmholtz field on a FULL neighborhood is real analytic at every point. This is the classical smooth analytic-root theorem, reconstructed in the proof; no novelty is claimed for (A).

(B) Let D1,D2 be any actual original-admissible same-plane same-full-far-field pair, and Omega the unbounded common exterior. A relatively open patch of boundary(D1) lying strictly in G2, whose local D1-exterior half-neighborhood lies in Omega, is real analytic at EVERY point, even at critical zeros of U2. Interchange the indices for the same conclusion. In particular, if closure(D1) is compactly contained in D2, the WHOLE boundary of D2 is real analytic. More generally the same conclusion holds on any complete boundary component covered by the stated full-neighborhood/exposure condition. No equality in a buried common-exterior component, no extension through either solid, and no general reduction to strict nesting is asserted.

(C) The full-neighborhood hypothesis cannot be supplied just by the local homogeneous Helmholtz equations and both smooth zero walls, even with accessible orthogonal contact, a finite nonzero leading jet, independent real/imaginary field parts, and equality of the fields throughout their common local exterior. Precisely, for every k>0 there are a cylinder Q=B_rho^2 times(-1,1), two C-infinity one-sided local solids D1loc,D2loc in Q with transverse boundary sheets Sigma1,Sigma2 meeting along L={x=y=0}, and fields Uj on Gjloc=Q minus closure_Q(Djloc), such that:

1. Uj is analytic in Gjloc and C-infinity up to its entire internal sheet Sigmaj, satisfies (Delta+k^2)Uj=0 and Uj=0 on Sigmaj. U1=U2 on Gjloc intersection G2loc. Their real and imaginary parts are linearly independent over R on each local exterior.
2. Every point of L is accessible from the common local exterior. The sheets meet orthogonally, are analytic away from L and nonanalytic at EVERY point of L. The common field has vanishing order exactly two there and the complete boundary Taylor jet of exp(ik s)xy, where s is the third coordinate. It has no analytic continuation to any full neighborhood of a point of L.
3. With uj the zero extension of Uj into Djloc, uj is locally H1 and, as a distribution on Q, (Delta+k^2)uj=(partial_nu_j Uj)dS_Sigmaj. Each surface distribution is nonzero, though its density vanishes on L. Therefore the difference retains the signed difference of these two sources; equality in the common local exterior does not remove them.

The example in (C) is LOCAL. Its solids are not bounded original obstacles with globally prescribed incident plane/outgoing scattering; no far-field equality or original counterpair is claimed. It refutes only the local-PDE/contact-to-full-neighborhood transfer, not a claim using the complete original global radiation and incidence conditions. Parts(A)-(C) leave both the general transverse-contact alternative and separated nested ambiguity unresolved.
. Proof:
# Complete proof and executed physical-domain test

## 1. Dependency and scope boundary

The appended F is the complete fixed-domain outgoing argument actually read from phase044/F. Only its interior analyticity, smooth boundary regularity, outgoing O(1/r) behavior and Rellich implication are used. It is copied verbatim, not imported by verdict. No phase033 topology theorem, phase044 density theorem or old verification is a premise. Sections2-5 give an independent proof of the classical smooth analytic-root fact, so neither Malgrange's algebraic ideal machinery nor Lebl's referenced auxiliary theorems are uninspected black boxes here. Sections7-11 construct and test the full local fields, not a finite jet or truncated modal residual.

## 2. Reduction to a monic analytic root equation

At a point of M use linear coordinates (x,y) in R^m times R, m=n-1, in which M is y=g(x), g smooth, g(0)=0. We may choose the y-axis both transverse to M and outside the zero set of the first nonzero homogeneous Taylor polynomial of f. Indeed both choices are open dense conditions on a direction. Thus f(0,y) is not identically zero and has finite order q at y=0. Complexify the convergent power series of f on a small polydisk. Choose a circle |y|=b on which f(0,y) has no zeros and with no zeros other than 0 in its interior. For complex x small, f(x,.) has q zeros inside the circle, counting multiplicity, and none on it, by the argument principle and its integer-valued continuity (equivalently Rouche's theorem).

The functions

 s_j(x)=(1/(2pi i)) integral_(|y|=b) y^j f_y(x,y)/f(x,y) dy, 1<=j<=q,

are holomorphic in x and are the power sums of those q roots, by the residue formula. Newton's finite identities give holomorphic elementary symmetric functions and hence a monic polynomial P(x,y) of degree q whose multiset of roots is exactly that multiset. For real x the roots are conjugation invariant; the coefficients are real analytic. P(0,y)=y^q. After reducing the real neighborhood, g(x) lies in |y|<b, and f(x,g(x))=0 implies P(x,g(x))=0. This supplies the only preparation fact needed below, with its contour proof.

## 3. One real variable: smooth roots cannot switch infinitely flat branches

Let P(t,y) be monic in y with coefficients analytic for real t near t0, and let a smooth real function h satisfy P(t,h(t))=0. We prove h analytic at t0. Translate t0 and h(t0) to zero; the roots relevant near zero are bounded, whether or not all roots tend to zero.

Over the field of convergent meromorphic germs in t, divide P by its greatest common divisor with P_y. The resulting monic square-free polynomial has the SAME distinct roots and a nonzero meromorphic discriminant. The Euclidean algorithm uses finitely many sums, products and divisions of meromorphic germs, so all coefficients obtained are convergent meromorphic germs. After shrinking a punctured complex disk, its coefficients have no poles there and the discriminant has no zeros there. Its distinct roots are locally holomorphic there, by the complex implicit function theorem. Continuing them around the puncture permutes finitely many roots. With N a positive multiple of the order of that permutation, substitution t=z^N makes every branch single-valued holomorphic on the punctured z-disk. These branches are bounded because they remain roots of the original monic P with bounded coefficients: if P=y^q+sum_(j<q)b_j y^j, every root has modulus at most 1+max_j |b_j|. A bounded holomorphic function on a punctured disk extends holomorphically over its center: its negative Laurent coefficients vanish by the Cauchy coefficient estimate on shrinking circles. Write the branches as a_j(z).

For real t>0 sufficiently small, continuity of h and distinctness of the roots force h(z^N) to follow one fixed branch a_j(z) for z>0. More explicitly the branch index is locally constant on the connected interval z>0, hence constant. Its Taylor series at zero is the smooth Taylor series of h(z^N). The latter has only powers divisible by N. All other Taylor coefficients of the analytic a_j are therefore zero. The convergent series of a_j is a convergent series in z^N, proving h(t) equals a convergent integer-power series for t>=0 near zero. Repeating with P(-t,y), the negative side has the same series, because the derivatives of h at zero agree. Thus h is analytic at t0. This proof works at every interior point of the interval of definition, not merely at the initially selected origin.

## 4. From line analyticity to a convergent multivariable Taylor series

Write the formal Taylor series of g at zero as sum_(j>=0) a_j(x), each a_j a homogeneous polynomial of degree j. For every fixed real v the preceding section applied to P(tv,y) shows that t -> g(tv) is analytic at every point of its interval in the graph domain. In particular sum_j a_j(v)t^j converges near zero. On the complete cube K=[-1,1]^m define

 E_N={v in K: |a_j(v)|<=N^(j+1) for every j>=0}, N=1,2,... .

These sets are closed and their union is K: convergence of each single-variable series bounds its coefficients exponentially, and a sufficiently large integer N absorbs its prefactor and finitely many small indices. The elementary Baire argument (nested closed balls with radii tending to zero in a complete space) implies that some E_N contains a nonempty relatively open set of K. It contains a real cube v0+[-b,b]^m of positive side lying in the interior of K. On that cube |a_j|<=N^(j+1).

Here is the quantitative polynomial fact making this a genuine uniform convergence conclusion. If a polynomial p of total degree at most j is bounded by M on v0+[-b,b]^m, expand p(v0+b u) in products of Chebyshev polynomials T_l(u_i), 0<=l<=j. The coefficients have absolute value <=2^m M: substitute u_i=cos(theta_i) and use the finite cosine Fourier coefficient integrals. There are at most (j+1)^m products. The sum of absolute monomial coefficients of T_l is at most 3^l, by T_(l+1)=2u T_l-T_(l-1), starting with 1,u. After substituting u_i=(x_i-v0_i)/b, that coefficient sum is at most [3 max(1,(1+|v0_i|)/b)]^l. Consequently the sum of absolute monomial coefficients of p(x) is at most

 2^m M (j+1)^m C^(mj),

where C depends only on v0,b. Applying this to a_j, the harmless polynomial factor is absorbed into an exponential, yielding a constant L with coefficient sum(a_j)<=L^(j+1) for every j. Thus sum a_j(x) converges absolutely on a fixed complex polydisk of positive radius, defining an analytic G there.

It remains to prove equality with g, not merely convergence of its formal series. Shrink to a real ball contained in both the graph domain and that polydisk. For each line through zero, g and G restricted to the whole line segment in this ball are real analytic: for g this was proved at EVERY point in Section3. Their Taylor series at zero coincide, so the one-variable identity principle makes them equal on the connected segment. Every point of the ball lies on one of these segments. Hence g=G throughout the ball. This also rules out a smooth flat error living on a sequence of changing directions. It proves(A).

## 5. Complex fields and critical points

For a nontrivial analytic complex field U near a point, at least one of its real or imaginary parts is a nonzero real-analytic germ there. Apply(A) to that real component. No nonzero gradient is required. For a homogeneous Helmholtz field on a connected open set, vanishing on an open neighborhood would imply vanishing everywhere by analytic continuation. Interior analyticity can also be seen directly: exp(kt)U(x) is harmonic in one additional real variable; the harmonic mean-value estimates give convergent interior Taylor series. Thus the condition of a nonzero germ is automatic for an actual physical total field on its connected exterior. That field is nontrivial since U(x)=exp(ik x dot d)+O(1/|x|) at infinity, and the incident factor has modulus one.

## 6. Actual original-pair application and the precise failed transfer

Suppose D1,D2 satisfy all original physical hypotheses and have the same complete far field. Their outgoing difference vanishes on the unbounded common exterior Omega, by the full spherical expansion and Rellich argument in F. Consider a smooth D1-wall patch strictly inside G2 whose exterior half-neighborhood lies in Omega. U2 is analytic on a FULL neighborhood of each point of this patch. On its outside half it agrees with U1; continuity to the wall and the whole sound-soft trace give U2=0 on the patch. Section5 and(A) give analyticity of the patch at all points, including critical zeros. Covering a complete component by such neighborhoods gives the component assertion.

If closure(D1) is compactly contained in D2, then G2 is contained in G1 and is connected, so Omega=G2. Every point of boundary(D2) has a full neighborhood inside G1, and U1=0 on boundary(D2) by equality on G2 and continuity. Thus its whole boundary is analytic. This deduction retains the SAME plane, the actual outgoing field and all original sources. It adds no premise about the inner wall being analytic and gives no contradiction merely from the outer wall being analytic.

Attempted further claim: analytic exposed patches should continue analytically through an accessible transverse contact, because both actual fields are smooth up to their own zero wall, agree on their common exterior, and have matching finite nonzero Taylor jets there. The FIRST unsupported line is that their union supplies an analytic FULL neighborhood at the contact. The common solid leaves an angular sector missing. The following complete two-wall test disproves this local implication while retaining both PDEs, both zero traces, both sources and all orders of the jets. It does not assume or purport to realize original global scattering.

## 7. A flat analytic sector field, with explicit domains

Use planar coordinates z=x+i y, set delta=pi/48, and for j=1,2,3 let S_j be the punctured sector

 -pi/2-j delta < arg z < pi+j delta.

Use the indicated continuous argument, of total width less than 2pi, and put w=exp(-i pi/4)z. In S3 choose the holomorphic square-root branch with

 |arg w|<3pi/4+3delta=13pi/16.

Define H(z)=exp(-w^(-1/2)). In S3,

 |H(z)|<=exp(-c |z|^(-1/2)), c=cos(13pi/32)>0.

Every fixed order l of complex differentiation is a finite sum of H times powers of w^(-1/2) and w^(-1). For 0<|z|<1 it is bounded by C_l |z|^(-3l/2) exp(-c |z|^(-1/2)). Thus all derivatives tend to zero faster than every positive power of |z|, uniformly on these sectors. The same assertion holds for real derivatives of Re H.

Choose a smooth angular cutoff chi equal to one on the closed angular interval of S1 and with support inside S2; it is zero on a neighborhood of the omitted negative-quadrant ray. Such a cutoff is an ordinary smooth periodic function of angle. Put h(z)=chi(arg z) Re H(z) on S3, put it zero outside the support of chi, and h(0)=0. Angular derivatives cost only powers of |z|^-1. The preceding exponential estimate implies that this is a globally C-infinity real function in a small planar disk, flat at zero, and equals Re H throughout S1. It is harmonic in S1. No harmonicity is asserted in the hidden angular transition region.

Set v(x,y)=xy+h(x,y). This is the COMPLETE function used below, with no finite-series replacement. On S1 it is harmonic. Its Taylor series at zero is exactly xy, although v is not analytic at zero.

## 8. Two complete local smooth nodal sheets, not just formal graphs

For |t|<1/4 write

 v(x,xt)/x^2=t+h(x,xt)/x^2, x!=0.

Flatness of h and its derivatives implies that h(x,xt)/x^2 extends to a smooth function of (x,t), flat in x at x=0, uniformly for t in this interval. To check this directly, each derivative is a finite sum of powers of x^-1 times derivatives of h at (x,xt); the flat estimates bound it by any prescribed positive power of |x|. Set its value and all x derivatives at x=0 to zero. The smooth implicit function theorem at (0,0), where the t derivative is 1, gives a unique smooth small solution t=T(x), flat at zero (differentiate the defining identity at zero, successively). Put f(x)=x T(x). Then v(x,f(x))=0 for every sufficiently small x, including zero. Similarly v(ty,y)/y^2 gives a smooth flat g(y) with v(g(y),y)=0.

For x!=0 the graph y=f(x) lies in the narrow cone around the x-axis. Both the positive and negative x-axis and this cone are contained in S1 after making the graph small. There h=Re H is analytic, and v_y=x+h_y is nonzero on this graph for small nonzero x, since h_y is flat. The analytic implicit function theorem shows f analytic at each x!=0. The same proof shows g analytic at every y!=0. The two curves intersect only at zero: choose the disk small enough that |f(x)|<=eta|x| and |g(y)|<=eta|y| with eta<1. If y=f(x) and x=g(y), then |x|<=eta^2|x|, forcing x=y=0. Their tangent lines at zero are the coordinate axes.

They are NOT analytic at zero. On the positive real axis,

 h(x,0)=exp(-x^-1/2 cos(pi/8)) cos(x^-1/2 sin(pi/8)).

For x_n=(sin(pi/8)/(2pi n))^2 this is strictly positive. Thus f cannot vanish identically near zero: if f(x_n)=0, its defining zero equation would contradict h(x_n,0)>0. Since f is flat, a real-analytic f would vanish identically. On the positive imaginary axis the same displayed expression with y instead of x holds, so the same argument makes g nonanalytic. These are exact sequences, not floating tests.

Choose rho>0 so small that both graphs are defined for coordinates of modulus at most rho, their above properties hold, and eta<sin(delta)/2 in the displayed slope-free bounds. In Q=B_rho^2 times(-1,1), with third coordinate s, define the relative open local solids and their entire internal boundary sheets by

 D1loc={y<f(x)}, Sigma1={y=f(x)}, G1loc={y>f(x)},
 D2loc={x<g(y)}, Sigma2={x=g(y)}, G2loc={x>g(y)},

all intersected with Q. The graphs are one-sided C-infinity embedded sheets. Their intersection L is x=y=0 and their normals there are (0,1,0),(1,0,0), so the angle is exactly pi/2 along the entire line. The first quadrant diagonal (x,y)=(a,a), a>0 small, lies in both exteriors; hence L is accessible from their common exterior. Both sheets are analytic off L. Nonanalyticity at a point of L follows by restricting an analytic graph representation of the hypothetical analytic surface to fixed s: its tangent projection to (x,s), respectively (y,s), is nonsingular, and would make f or g analytic at zero, a contradiction.

## 9. The union of the ACTUAL local exterior domains lies in the analytic sector

This domain check is essential. A nonzero point outside S1 has its planar angle between pi+delta and 3pi/2-delta. Thus x<=-sin(delta) r and y<=-sin(delta) r, r=sqrt(x^2+y^2). Our flat graphs satisfy f(x)>=-eta|x|>=-eta r and g(y)>=-eta|y|>=-eta r. Therefore y<f(x) AND x<g(y). Such a point lies inside BOTH local solids. Consequently G1loc union G2loc is contained in S1 times(-1,1), apart from the line L, which belongs to the walls, not the exteriors. All values and derivatives of the fields on both actual local fluid domains are therefore those of the SAME harmonic function xy+Re H, not those of a cut-off source model in fluid. The cutoff affects only a region hidden inside both solids.

Define

 Uj(x,y,s)=exp(ik s)v(x,y) on Gjloc.

Since v is harmonic on the union, (Delta+k^2)Uj=exp(ik s) Delta_(x,y)v=0. The fields are analytic there, smooth up to their entire own sheet, and zero on that sheet by Section8. They agree throughout the common local exterior. Re Uj=v cos(ks) and Im Uj=v sin(ks) are independent real functions: v is nonzero somewhere in each exterior (for example on the positive diagonal it is a^2+exp(-(sqrt(2)a)^-1/2)>0), and a real constant combination of cos(ks),sin(ks) cannot vanish on the full s-interval when k>0 unless both constants vanish.

Their complete smooth jets on L are those of exp(ik s)xy because h is flat transversely, uniformly with every derivative; differentiating in s preserves flatness. In particular the first nonzero homogeneous Taylor term at (0,0,s0) is exp(ik s0)xy, of degree two.

They have no analytic full-neighborhood extension at any such point. Any such extension agreeing with either Uj has Taylor series equal to exp(ik s)xy, by the smooth up-to-boundary derivatives; analyticity would force equality with that analytic function in a ball. However the positive diagonal, contained in each Gjloc arbitrarily near the point, has h=exp(-(sqrt(2)a)^-1/2)>0. This contradiction proves the asserted failure for EACH field, not merely for an arbitrary glued extension.

## 10. Both normal distributions are retained

For j=1,2 let uj be Uj on Gjloc and zero on Djloc, as a locally defined function on Q. Its zero boundary value and smooth one-sided derivatives show uj belongs to H1_loc(Q): in a graph chart it is a continuous piecewise smooth function with bounded first weak derivatives on compact sets. For any smooth compactly supported test phi in Q, integrate Green's identity on the fluid side. The fluid outward normal on its internal wall is -nu_j, where nu_j points out of the solid. Since Uj=0 there and L_k Uj=0 inside the fluid,

 <L_k uj,phi>=integral_(Sigmaj) phi partial_nu_j Uj dS.

There are no lateral or end terms because phi is compactly supported in Q. On Sigma1 away from L,

 partial_nu1 U1=exp(ik s) sqrt(1+f'(x)^2) v_y(x,f(x)),

using v_x+f'v_y=0; v_y=x+flat is nonzero for sufficiently small x!=0. On Sigma2 the analogous formula is exp(ik s) sqrt(1+g'(y)^2) v_x(g(y),y), nonzero for small y!=0. Both densities vanish on L because grad v=0 there, but neither source distribution is zero on Q. Subtracting gives exactly their signed difference, not cancellation of either one. Their supports away from L lie on different sheets, so even the difference is nonzero. No whole-space moment or far-field assertion is made for these local distributions.

## 11. Downstream test and original-problem boundary

The attempted improvement was to continue the analyticity of exposed wall patches through their critical contact points, then classify an entire exceptional competitor by analytic components. Section6 obtains full analyticity wherever the OTHER actual field has a full analytic neighborhood; it handles critical zeros there with no division by a normal derivative. Sections7-10 then test the precise missing local premise with TWO complete local walls and a complete common Helmholtz field. Analyticity off the contact, all shared Taylor jets, finite leading order, orthogonal accessibility, independent real/imaginary solutions and both homogeneous exterior equations still do not supply the absent analytic neighborhood. The missing wedge contains both solids; pretending its field is homogeneous would erase the retained source/domain obstruction.

The test is not an original counterpair: the local solids have no prescribed bounded global completion, the local field is not shown to be the restriction of the fixed coefficient-one incident plane plus an outgoing scattered field, and no full far field exists in the construction. It therefore does NOT reject a future argument that uses those complete global conditions. Conversely, the classical analytic-root fact does not prove a global continuation, nor a full uniqueness theorem, nor an exact physical realization. The first original physical arrow left open on this route is to use the complete SAME-plane outgoing two-wall problem to exclude or realize the remaining contact/whole-wall configuration; local regularity and jets cannot discharge it by themselves. General separated analytic outer walls remain unexcluded as well.

## 12. Primary literature, actual reading and reproducibility

The classical conclusion in(A) is Bernard Malgrange, *Ideals of Differentiable Functions*, Tata Institute of Fundamental Research Studies in Mathematics 3 (1966), Chapter VI Proposition3.11 and Example3.11.2, printed pages96-97 (PDF pages with printed secondary numbering100-101). Exact full statement: an analytic germ X0 in R^n of dimension k containing the germ V0 of a C-infinity k-dimensional manifold contains V0 as an analytic manifold germ (an irreducible component). Its proof in the downloaded primary text was read, including its formal-ideal and flat-branch steps. That proof invokes prior ideal-completion results; they are NOT imported here. Sections2-4 give a separate complete hypersurface proof using the contour polynomial, finite root monodromy, Baire and elementary polynomial estimates.

Contextual primary source also read: Jiri Lebl, *Levi-flat hypersurfaces with real analytic boundary*, arXiv:0710.3801, Section2, especially Theorems2.1-2.3 and Lemmas2.4-2.6 and their proofs. Theorem2.1 extends Malgrange to a C-infinity submanifold contained in a subanalytic set of the same dimension; Theorem2.2 treats a C-infinity manifold WITH boundary contained in an analytic variety of the same dimension. Neither stronger theorem is used. Definitions of containment, dimension, full-neighborhood analytic variety, and C-infinity (as opposed to finite differentiability) were checked. The Levi-flat hypotheses and later complex-geometric results are not relevant imports.

Primary URLs: https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf and https://arxiv.org/pdf/0710.3801 . Both PDFs and actual text extractions are in this phase directory. Native theorem-search returns are recorded; no unrelated retrieved theorem is used. This is a classical antecedent plus an executed scoped application and exact local countertest, not a priority claim for analytic-root regularity.

The proof is analytic and exact; it uses no truncation, numerical tolerance or computed eigenvalue. Reproduction consists of reading the complete argument, checking the explicitly fixed sectors/cutoff and exponential derivative estimates, and applying the ordinary implicit function theorem to the actual functions specified in Section8. The deterministic build appends the exact carrying F, writes the full request, and checks its statement/proof byte reconstruction. Fresh independent review is required before any scoped author acceptance. Original formalization is NOT_COVERED and no final original-problem audit is claimed.


# Appendix F: complete fixed-domain outgoing foundations

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.




Use AGENTS.md to verify the above proof for the statement.