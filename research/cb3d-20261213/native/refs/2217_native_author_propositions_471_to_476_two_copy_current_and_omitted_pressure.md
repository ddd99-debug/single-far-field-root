# Proposition 471. The positive diagonal in the true product Green identity exits in two shrinking angular regions

## statement

Use the actual outgoing Dirichlet Green function \(G_D(x,y)\) of the complete own exterior, with \(L_x G_D=-\delta_y\), and put
\[
 P_D(x,y)=U_D(x)\overline{U_D(y)},\qquad
 J_D=G_D\nabla_{x,y}P_D-P_D\nabla_{x,y}G_D .
\]
Extend this six-vector by zero where either point is in the solid. On the product fluid its divergence is \(2|U_D(x)|^2\delta_{x=y}\), and both product wall fluxes vanish away from the diagonal.

For sufficiently large \(R\) on the sphere \(|x|^2+|y|^2=R^2\), push the \(x\) contribution \(J_{D,x}\cdot(x/R)\,dS\) to \(y\)-space. The answer is exactly
\[
                {\bf1}_{|y|<R/\sqrt2}|U_D^0(y)|^2\,dy,               \tag{471.1}
\]
where \(0\) denotes extension by zero. The \(y\) contribution has the reversed formula.

Suppose now two distinct bodies have the same measured column. For all sufficiently large \(R\) each of these projected flux **differences** is the same nonzero compactly supported signed measure
\[
                       (|U_A^0|^2-|U_B^0|^2)\,dx .                  \tag{471.2}
\]
Consequently the projected difference in the first case is carried by \(|y|/R\le C/R\), and in the second by \(|x|/R\le C/R\). On the part where both ratios are bounded below the corresponding complete angular integrals miss the entire difference. The result is for the indicated projections. It need not hold before the other angular variable is integrated out.

## proof

Green symmetry in \(x,y\) follows from the second Green identity on the exterior punctured at the two sources with the two outgoing far terms cancelling. This gives the divergence assertion by differentiation in the two separate variables. On either product wall both \(P_D\) and \(G_D\) vanish.

For fixed fluid \(y\) with \(|y|<R\) set \(r=(R^2-|y|^2)^{1/2}\). The product sphere element is \((R/r)\,dS_x\,dy\) on \(|x|=r\). The factor cancels \(r/R\) from the \(x\) component of the normal. Green's formula on \(B_r\) intersected with the true fluid therefore gives
\[
 \overline{U_D(y)}\int_{|x|=r,\ x\ {\rm fluid}}
        (G_D\partial_r U_D-U_D\partial_r G_D)\,dS_x
               ={\bf1}_{|y|<r}|U_D(y)|^2.
\]
Use regular slicing radii and omit \(|y|=r\), a null set in the pushforward. For \(R\) large the diagonal on the sphere is away from the solid, and the singularity \(O(|x-y|^{-2})\) is integrable in the three transverse variables. Away from the diagonal the kernel and first derivatives are bounded on compact separated sets up to the smooth walls. These facts justify the integral calculation for large \(R\), which suffices here. For the reversed formula use the same unconjugated Green identity with \(\bar U_D\).

Rellich and continuation give equality on the unbounded joint fluid. The density difference thus has bounded support, and (471.1) gives the formula for all large \(R\). It is nonzero since some open part of one material lies in the other's fluid and the latter field cannot vanish throughout that open set. For strict nesting the sign is fixed. For crossing the sign differs on the two private portions and the formula keeps both true fields in hidden fluid. In particular (471.2) is an interior density, even though (471.1) comes from spheres with arbitrarily large radius in six dimensions.

# Proposition 472. The first nonzero angular coefficient of the true product current away from both axes

## statement

Suppose there is a distinct original pair with common FF4 \(F\) at \(d\). Write
\[
 D(\phi;\omega)=F_A(\phi;\omega,k)-F_B(\phi;\omega,k)
\]
for the mathematical two-direction kernel. Let \(m\) be the first order of a nonzero incidence derivative at \(d\), with the observation variable unrestricted. Then \(1\le m<\infty\). On each side \(j\) with a nonempty open omitted region, the Dirichlet eigenspace at \(k^2\) on the space \(L_j\) of Proposition 251 has complex dimension at least \(m(m+1)\).

Let \(\chi\) be a smooth angular cutoff equal to one near \(-d\), supported away from \(d\), let \(v\) be real tangent at \(d\), and let \(b\) be a smooth function supported off \(d,-d\). Take \(\eta\) smooth, compactly supported in \(1<t<2\), of integral one. For \(r=tR\) put
\[
 C_l(R)=\int\eta(t) r^l
 \int_{|y|=R,\ |x|=r}
   b(\phi)\chi(\theta)(v\cdot\theta)^l
        \theta\cdot(J_{A,x}-J_{B,x})(x,y)\,dS_x\,dS_y\,dt,
 \qquad \theta=x/r,\quad \phi=y/R .
\]
Then \(C_l(R)\to0\) for \(0\le l<m\), while
\[
 \lim_{R\to\infty} C_m(R)=
       \frac{1}{16\pi^2(ik)^m}\int_{S^2}b(\phi)\overline{F(\phi)}
                          \,\partial_v^mD(\phi;d)\,d\phi.             \tag{472.1}
\]
Here use any smooth direction curve with velocity \(v\) at \(d\). For suitable \(v\) the limit is nonzero for some \(b\) in **every** prescribed nonempty open observation aperture. This obstruction at balanced spatial scales involves the first *unmatched* angular order. The true two-point Green functions used to define the current are not supplied by the measured column.

## proof

The direction dependence is real analytic by the smooth Dirichlet solution map applied to incident planes. For each vanishing jet of \(D\), Rellich gives equality on \(E\) of the corresponding total fields obtained by differentiating in incidence. On either side their restrictions outside \(E\), zero on \(E\), belong to \(L_j\) and are eigenvectors there by the cutoff and zero trace argument of Proposition 251. This applies also to their conjugates. They are independent on every open omitted part. Indeed a relation continues to the entire own exterior and at infinity would give
\[
                    p P(x)+\bar p Q(x)=O(1/|x|)
\]
for polynomials \(P,Q\). Along each line parallel to \(d\) the two frequencies are distinct, so both polynomials vanish on that line, by taking the highest powers first along fixed phase sequences. For the two local direction coordinates with orthonormal tangent vectors the highest-degree terms at order \(l\) are the independent transverse monomials of degree \(l\) times \((ik)^l\), and similarly for the conjugates. Counting through order \(m-1\) proves the bound. The eigenspace is finite by compactness of the embedding of the bounded-support zero extensions into \(L^2\). Some side has an open omitted region, so vanishing to all orders is impossible.

On the product of two free exterior regions let \(H=G_A-G_B\). Both singular free kernels cancel. With \(y=R\phi\) normalize
\[
          H_R(x,\phi)=4\pi R e^{-ikR}H(x,R\phi) .
\]
This is outgoing in \(x\), with FF4
\[
 h_R(\theta,\phi)=4\pi R e^{-ikR}
        \left(U_A(R\phi;-\theta)-U_B(R\phi;-\theta)\right)
                      =D(\phi;-\theta)+O(R^{-1}) .                  \tag{472.2}
\]
Indeed the FF4 in \(x\) of \(G_j(x,y)\) is \(U_j(y;-\theta)\) by applying the second Green identity to that Green function and the corresponding total, as in Proposition 251. All angular derivatives of the remainder are bounded at the indicated rate. The Cauchy data of \(H_R\) on a fixed enclosing sphere are bounded in every smooth norm including the \(\phi\) derivatives. To see this, subtract the free kernel first. The remaining outgoing field cancels the free kernel on the true wall. The normalized free kernel at that wall has a smooth expansion in \(1/R\), uniformly in \(\phi\). The fixed exterior solution estimate and propagation to the enclosing sphere give the assertion. In particular the usual complete outgoing expansions below, also after rotations, are uniform. All \(\theta\) jets of \(h_R\) of order less than \(m\) vanish exactly at \(-d\), since the corresponding far-field differences give zero throughout \(E\).

We include the angular extraction calculation. For a uniformly smooth outgoing family \(V\) as above with FF4 \(h\) vanishing to order at least \(M\) at \(-d\), put \(z=v\cdot\theta\), and use
\[
 I_l(V)=\int_{|x|=r}\chi z^l(V\partial_r p-p\partial_r V)\,dS,
 \qquad P_l(V)=\int_{|x|=r}\chi z^l p V\,dS .
\]
For \(0\le l\le M\) one has
\[
 I_l(V)=
 \begin{cases}
 O(r^{-(M+l+1)/2}),&l<M,\\
 (-1/(ik r))^l X^l h(-d)+O(r^{-l-1/2}),&l=M ,
 \end{cases}                                                       \tag{472.3}
\]
where \(X\) is the rotation on the sphere with velocity \(d(v\cdot\theta)-v(d\cdot\theta)\). Estimates hold also in smooth parameters with the same jet vanishing.

Here are details of the orders. In the expansion of \(4\pi r e^{-ikr}V\), the coefficient at \(r^{-j}\) is a differential operator of order at most \(2j\) on \(h\). Substitution gives the recurrence
\(2ik(j+1)h_{j+1}=(\Delta_{S^2}+j(j+1))h_j\), \(h_0=h\), and the expansion with derivatives follows by expanding the Green kernels on the fixed enclosing sphere. Near \(-d\) the phase \(1+d\cdot\theta\) equals \(|w|^2/2\) in smooth transverse polar coordinates, using planar radius \(\sqrt{2(1+d\cdot\theta)}\). An amplitude vanishing to order \(a\) there gives an angular integral \(O(r^{-1-a/2})\). Indeed angular averaging in the plane eliminates odd degrees and yields a smooth function of the squared radius vanishing to order at least \(\lceil a/2\rceil\), then integrate by parts in that variable. Away from the stationary point integrate by parts repeatedly. Consequently for \(P_l\) and \(I_l\) the crude bound is \(O(r^{-(M+l)/2})\), also with an extra smooth angular factor, and with a gain of \(r^{-1/2}\) if that factor vanishes at \(-d\). In fact \(h_j\) vanishes to order at least \((M-2j)_+\), and the prefactor from the sphere and the outgoing wave is \(O(r)\).

For \(l=0\) the uncut Wronskian is exactly \(h(-d)\), by the free outgoing representation. The omitted neighborhood of \(d\) has phase \(2\) there and the leading Wronskian factor \(ik(d\cdot\theta-1)\) vanishes. For this endpoint one needs the stronger fact that its oscillatory expansion vanishes to **every** order. Both endpoint expansions are in integral powers of \(1/r\), one with factor \(e^{2ikr}\) and one without, by the same polar integration. Since their sum is exactly constant, comparing along two fixed radial phase sequences at each successive order gives the claim. Thus \(I_0=h(-d)+O_N(r^{-N})\) for every \(N\).

Since \(Xp=ikrzp\), angular integration by parts gives for \(l\ge1\)
\[
 I_l(V)=-\frac{1}{ikr}
    \left(I_{l-1}(XV)+(l-1)I_{l-2}^{Xz}(V)\right)
                         -\frac1r P_l(V)+O_N(r^{-N}).
\]
A superscript means an extra smooth factor, and the second term in parentheses is omitted for \(l=1\). The cutoff derivative is away from the stationary points. Here the last \(P_l\) term results from differentiating \(1/r\) in the radial Wronskian. The first term uses the induction assertion at \(M-1,l-1\). In the second term replace \(Xz\) by its value at \(-d\) and a vanishing remainder. Since \(l-2<M\), the induction bound and the improved crude bound give \(O(r^{-(M+l+1)/2})\) after division by \(r\). The crude bound suffices for \(P_l/r\). This proves (472.3).

For the full current the \(x\) integral is this calculation for \(V=H_R\) times \(e^{ikR}\bar U(R\phi)/(4\pi R)\), plus the Wronskian with \(s\) in place of \(p\) with the same prefactor. That latter outgoing-outgoing term contains \(e^{2ikRt}\) and gives rapid decay after integration against \(\eta(t)\), even with every fixed power of \(R\), by the uniform outgoing expansions. In the remaining term \(\bar U=\bar p+\bar s\). The \(\bar p\) term is rapidly decreasing after integration in \(\phi\) since \(b\) avoids both stationary points, and all required parameter estimates hold. The \(\bar s\) term together with \(dS_y\) gives the factor \(\overline F/(16\pi^2)+O(R^{-1})\). Finally \(X(-d)=v\) and (472.2) gives \(X^m h_R(-d,\phi)\to(-1)^m\partial_v^mD(\phi;d)\). This proves (472.1).

Some real \(v\) gives a nonzero derivative by polarization. Analyticity in observation and nonvanishing of \(F\) as a function (the unit plane alone cannot vanish on a wall) then imply the last aperture assertion.

# Proposition 473. A harmonic comparison with an error bounded solely by the fields in the omitted regions

## statement

For a distinct original match let \(E\) denote the unbounded joint fluid, \(f\) its common total extended by zero, and \(W_j=U_j^0-f\) for the two separate zero-extended totals. Put
\[
 Q=(G_1\cup G_2)\setminus\bar E,\qquad w=|W_1|+|W_2|,\qquad
 L=\Delta+k^2 .
\]
Thus \(Q\) contains every hidden common fluid region, whether the two fields agree there or not. One has the measure inequality
\[
                            |Lf|\le Lw .                            \tag{473.1}
\]
Lift to \(\mathbb R^4\) by \(u(x,t)=e^{kt}f(x)\) and \(a(x,t)=e^{kt}w(x)\). Then \(|u|,a\) are subharmonic, and for any four-dimensional ball \(\mathbb B\), with \(H\) the harmonic extension of \(u|_{\partial\mathbb B}\) there,
\[
                    |u-H|\le {\cal P}_{\mathbb B}a-a
                           \le\sup_{\partial\mathbb B} a .          \tag{473.2}
\]
Here \({\cal P}_{\mathbb B}\) denotes harmonic extension from the sphere. In particular no area or curvature bound occurs in the error.

There are absolute constants \(c,c_0,\delta_0>0\) such that in an ordinary three-dimensional ball \(B_s\), if
\[
 |Q\cap B_s|\le\delta |B_s|,\quad
       0<\delta\le\delta_0,\qquad ks\delta^{1/3}\le c_0 ,
\]
then
\[
                  \sup_{B_{s/2}}w\le e^{-c/\sqrt\delta}\sup_{B_s}w .
                                                                    \tag{473.3}
\]

## proof

All three extended fields are locally Lipschitz and solve their equations on their nonzero sets as in Proposition 353. The modulus of each lifted field is subharmonic everywhere. Indeed it is subharmonic where nonzero by convexity for harmonic components, and the submean inequality at zero is immediate. Consequently \(L|W_j|\) are nonnegative measures, since the four-dimensional Laplacian of each lifted modulus is the corresponding exponential times this three-dimensional distribution.

Use the exposed contact conclusion of local source 27, Pharos fact e069ec44db95bf21, assertion 1 and the smooth-rim part of assertion 2. Under exactly the two original connected side and wall hypotheses, equal FF4 at the prescribed plane and distinct bodies, the two walls on \(\partial E\) can intersect only transversely in a finite union of smooth circles. Thus away from those circles each exposed face belongs to just one wall and lies in the other body's fluid. On such a face \(Lf\) is the conormal \(q\) into \(E\) times area. At \(q\ne0\) the other total continues through the face, is zero there, and on the omitted side has normal derivative into that side equal to \(-q\). Its omitted part contributes \(|q|\) times area to the positive measure \(L|W_j|\), by writing the field as signed distance times a smooth nonzero function locally. At \(q=0\) no domination is needed. There is no remaining \(Lf\) mass at the circles, by integration by parts on the Lipschitz exposed wedge or by excising tubes of radius tending to zero with bounded first derivatives and vanishing tube area. This proves (473.1), the local pressure domination used also in native record 55-PC1. In the lifted variables \(a+\Re(\zeta u)\) is subharmonic for every constant \(|\zeta|=1\). Comparison with the harmonic extension and maximization over \(\zeta\) give (473.2).

To prove (473.3), split the radii from \(s/2\) to \(s\) into \(n=\lfloor b/\sqrt\delta\rfloor\) equal intervals of length \(h=s/(2n)\), with \(b>0\) an absolute small constant. A shell is good if its \(Q\)-volume is at most \(\epsilon h^3\) for an absolute small \(\epsilon>0\). The number of bad shells is at most \(C\delta n^3/\epsilon\). Choose \(b\) small enough to leave at least \(n/2\) good shells, and \(\delta_0\) small so \(n\ge b/(2\sqrt\delta)\). The assumption on \(ks\delta^{1/3}\), with \(c_0\) sufficiently small, ensures \(kh\le1\).

For a good shell with inner radius \(\rho\), at each point of its middle sphere use the lifted ball of radius \(h/3\) centered at height zero. The submean inequality for \(a\) bounds \(w\) there by \(C\epsilon\sup_{B_{\rho+h}} w\), since \(w=0\) off \(Q\) and the lift factor is at most \(e\) on that ball. To propagate this bound to the interior of that middle sphere, use \(-\Delta w\le k^2w\) and \(w=0\) off \(Q\). In the enclosed ball \(B'\), comparison with a constant plus the Newton potential of \(k^2w{\bf1}_{B'}\) gives
\[
 \sup_{B'}w\le \sup_{\partial B'}w+
                  C k^2|Q\cap B_s|^{2/3}\sup_{B'}w .
\]
Indeed the potential bound follows by splitting the kernel \(1/(4\pi|x-z|)\) at distance \(|Q\cap B_s|^{1/3}\). The last coefficient is at most \(1/2\) for the chosen small \(c_0\). Taking \(\epsilon\) small, a good shell therefore reduces the supremum by at least a factor of two going inward. All other shells are nonincreasing in that direction by set inclusion. Multiplication gives (473.3). This use of \(ks\delta^{1/3}\) retains the possibility of a resonant pocket of volume comparable to \(k^{-3}\).

# Proposition 474. Volume of the actual omitted regions at every exposed point in terms of local field growth

## statement

With the notation of Proposition 473 fix any \(x_0\in\partial E\), \(R>0\). Write \(B_s=B_s(x_0)\), and set
\[
 M=\sup_{B_R}(|f|+w),\qquad m=\sup_{B_{R/16}}|f|,\qquad
 N=1+kR+\log(M/m).
\]
Then \(0<m\le M\). There is an absolute \(c>0\) such that
\[
 \frac{|Q\cap B_R|}{|B_R|}
 \ \ge\ c\,\min\left\{\frac1{(1+kR)^3},\
                          \frac1{N^2\log^2(2+N)}\right\}.            \tag{474.1}
\]
The volume is that of the real omitted **fluid** on at least one side, counting a common hidden region only once. A large filled solid with most of its material in common cannot substitute its whole volume here. No local graph bound, curvature, normal derivative or order of vanishing at the chosen point enters the constant.

## proof

It is enough first to prove the bound at exposed points belonging to just one wall. These are dense by the exposed contact conclusion used in Proposition 473. The suprema over balls of continuous functions and the volume of intersection with any fixed measurable set vary continuously with the center. Also \(m>0\) since \(E\) meets the smaller ball in an open set and the common field cannot vanish there identically. At a single exposed wall, \(Q\) locally occupies the opposite side from \(E\), so its density tends to \(1/2\) on small balls.

Translate \(x_0\) to zero. In the lifted variables of Proposition 473 denote by \(\mathbb B_r\) the ball about \((0,0)\) in four dimensions and let
\[
 A_j=\left(\fint_{\mathbb B_{r_j}} |u|^2\right)^{1/2},
 \qquad r_j=2^{-j-1}R,\qquad j\ge0 .
\]
The numbers \(A_j\) are positive and nonincreasing since \(|u|^2\) is subharmonic. We have \(A_0\le e^{kR}M\), \(A_1\ge c_1 m\) by the submean inequality on balls about \((x,0)\), \(|x|\le R/16\). In particular
\[
       \log(A_0/A_1)\le C_1N,\qquad e^{kR} M/A_0\le e^{C_1N}.        \tag{474.2}
\]
Set
\[
 \delta=\epsilon\min\{(1+kR)^{-3},\ [N\log(2+N)]^{-2}\},\qquad
 \lambda=c_2/\sqrt\delta
\]
where \(c_2\) is the constant in (473.3). Take \(\epsilon>0\) sufficiently small, absolute. Suppose that the volume fraction at \(R\) is less than \(2^{-36}\delta\). Let \(J\) be the first index with volume fraction at \(r_J\) at least \(\delta\). It exists by the small-radius density and is at least 11 by the initial volume bound. At every step down to \(r_J\) apply (473.3) at the previous radius, which has fraction below \(\delta\). The smallness condition holds by construction. Thus for \(0\le j\le J\) the harmonic extension \(H_j\) of the lifted \(u\) from the sphere of radius \(r_j\) satisfies
\[
   \|u-H_j\|_{L^\infty(\mathbb B_{r_j})}\le
            e_j:=e^{kR}M\exp(-(j+1)\lambda).                        \tag{474.3}
\]

We show that the inward growth ratios remain controlled all the way to \(J\). For a harmonic function its root mean square over balls about the center is logarithmically convex in the radius on logarithmic scale. Indeed the squared mean is a sum of nonnegative multiples of \(r^{2l}\) by the homogeneous harmonic expansion and orthogonality, so Cauchy-Schwarz gives the three-radius inequality, with the outer radius allowed by continuity. Applied to \(H_j\) this yields
\[
        (A_{j+1}-e_j)_+^2\le(A_j+e_j)(A_{j+2}+e_j).
\]
Put \(d_j=\log(A_j/A_{j+1})\) and \(D=C_1N+2\). If \(d_i\le D\) for \(0\le i\le j\), then \(A_{j+1}\ge A_0 e^{-(j+1)D}\). On rearranging the preceding inequality we obtain
\[
 A_{j+2}\ge \frac{A_{j+1}^2}{A_j}
           \big(1-4 e^D e_j/A_{j+1}\big)
\]
when \(e_j/A_{j+1}<1/2\). By (474.2)–(474.3), with \(\lambda\) larger than a sufficiently large absolute multiple of \(D\), the subtracted fraction is at most \(2^{-j-4}\). Hence \(d_{j+1}\le d_j+2^{-j-3}\). Induction gives \(d_i\le D\) for \(0\le i<J\). The summability matters since there is no bound on \(J\).

Now put \(r=r_J\), \(H=H_{J-8}\), harmonic on the ball of radius \(256r\). Its root mean square there is at most \(2e^{8D} A_J\). There is \(z\in\mathbb B_r\) with \(|H(z)|\ge A_J/2\) by (474.3) and the ratios just proved. At the same time
\[
 |H|\le e_{J-8}\quad\text{on}\quad
 T=(Q\cap B_r)\times(-r,r)\subset \mathbb B_{2r},\qquad
                 |T|_4\ge c_3\delta r^4 ,
\]
since \(f=0\) there. Uniformly for every real unit four-vector \(\omega\), the restriction \(h(\tau)=H(z+r\tau\omega)\) is holomorphic for \(|\tau|\le16\) with bound \(C e^{8D} A_J\). For example use the interior submean bound on the sphere of radius \(128r\) and its Poisson representation. The denominator of the continued kernel is a power of the bilinear squared distance, bounded away from zero after scaling by the sphere radius, and the kernel has bounded integral in absolute value on this complex disc.

In polar coordinates around \(z\) some unit \(\omega\) has a set of lengths \(\tau\in[0,3]\) of measure at least \(c_4\delta\) reaching \(T\). Take \(n\ge2\) such lengths with consecutive spacing at least \(c_4\delta/(2n)\), by selecting alternating quantile intervals or by maximal separated selection. The interpolation polynomial of \(h\) at these nodes has value at zero bounded by \((C/\delta)^n e_{J-8}\). Indeed the ordered denominators in the Lagrange formula are bounded below by
\((c_4\delta/(2n))^{n-1}(i-1)!(n-i)!\), and the numerator factors are at most three. On \(|\tau|=16\) the Cauchy interpolation remainder at zero is bounded by
\(C e^{8D} A_J (3/13)^n\), by the ratio of node products. Choose \(n=\lceil C_5 D\rceil\) with \(C_5\) large enough to make this at most \(A_J/4\). Therefore
\[
      \log(A_J/e_{J-8})\le C_6 D\log(C_6/\delta).
\]
On the other hand (474.2)–(474.3) and the growth ratios give
\[
       \log(A_J/e_{J-8})\ge (J-7)\lambda-JD-C_1N .
\]
Since \(J\ge11\), this is at least \(\lambda\) if \(\lambda\) is a sufficiently large multiple of \(D\). Choosing \(\epsilon\) small gives \(\lambda>C_6D\log(C_6/\delta)\) uniformly. Indeed \(N\ge1+kR\), so \(\log(C_6/\delta)\le C_7\log(2+N)+\log(C_8/\epsilon)\) whereas \(\lambda\ge c_2\epsilon^{-1/2}N\log(2+N)\). This contradiction proves (474.1).

# Proposition 475. Local pressure and Lipschitz bounds on the whole unbounded exterior of a distinct pair

## statement

In Proposition 473 take \(P\) the identity on \(\mathbb C\) or any real quadrature \(Pz=\Re(e^{-i\gamma}z)\). At a smooth exposed face lying in \(G_j\) let \(q_E\) be the conormal of the common field into \(E\). For every point \(x\) on that face and \(kr\le1\),
\[
 |Pq_E(x)|^2\le C r^{-5}\|Pf\|_{L^2(B_r(x))}
                               \|PW_j\|_{L^2(B_r(x))}.             \tag{475.1}
\]
At an exposed rim the gradient is zero. For **any** center \(a\), using \(L^2\) norms on \(B_{4r}(a)\), one also has
\[
 \|\nabla(Pf)\|_{L^\infty(B_r(a))}
       \le C r^{-5/2}\left(\|Pf\|_2+
            \sqrt{\|Pf\|_2(\|PW_1\|_2+\|PW_2\|_2)}\right).            \tag{475.2}
\]
The constants are absolute. The estimate is for the zero-extended common exterior, and requires no uniform geometric smoothness in families of original pairs.

## proof

We use the Alt-Caffarelli-Friedman formula. The source consulted is E. Salato, *A self-contained proof of the Alt-Caffarelli-Friedman monotonicity formula*, paper_id and arXiv id 2506.13473v2, theorem_id Theorem 1.1, proof in Section 5. The statement there for \(n\ge3\) is that if two nonnegative continuous functions \(u_+,u_-\) on \(B_2\subset\mathbb R^n\) are distributionally subharmonic in their respective positivity sets, have disjoint positivity sets and vanish at zero, then
\[
 s^{-4}\left(\int_{B_s}|\nabla u_+|^2|X|^{2-n}\,dX\right)
       \left(\int_{B_s}|\nabla u_-|^2|X|^{2-n}\,dX\right)
\]
is finite and nondecreasing on \(0<s<1\). We give the needed four-dimensional argument below for the locally Lipschitz subharmonic functions here.

Center the lift at \((x,0)\) and take \(u_+=e^{kt}|Pf|\), \(u_-=e^{kt}|PW_j|\). They are nonnegative subharmonic by the same modulus argument as in Proposition 473, supported on opposite sides in the sense of disjoint positivity sets. Their common center is zero for both. Write
\(I_v(s)=\int_{\mathbb B_s}|\nabla v|^2/|X|^2\,dX\) for either function. They are locally Lipschitz, so the integrals are finite. For completeness, with \(V(\omega)=v(s\omega)\) and \(Z(\omega)=s\partial_s v(s\omega)\) on \(S^3\), one has for almost every \(s\)
\[
 I_v(s)\le\int_{S^3}(VZ+V^2),\qquad
 s I_v'(s)=\int_{S^3}(Z^2+|\nabla_S V|^2).
\]
The first follows by integrating \(\Delta v^2\ge 2|\nabla v|^2\) against \(|X|^{-2}/2\), harmonic off zero, and using \(v(0)=0\). One can integrate first over an annulus by smoothing on compact subsets and taking typical radii, then the inner terms vanish by the Lipschitz bound. The second equality is polar integration.

If the area of \(\{V>0\}\) equals that of a cap of angle \(\beta\in(0,\pi)\), the angular energy is at least \(((\pi/\beta)^2-1)\int V^2\). To verify this directly, fix a pole \(p_0\) and rearrange \(V\) by reflections across central hyperplanes, putting the larger of each pair on the side of \(p_0\). Each operation preserves distribution, Lipschitz bound and Dirichlet integral. For the bound across a reflection plane, split a shortest arc where it meets that plane. The integral assertion follows by pairing gradients on the two halves, also on ties where the gradients of equal Lipschitz functions agree almost everywhere on their equality set. In the uniform closure of finite such operations choose a maximizer of \(\int V(\omega)(p_0\cdot\omega)\,d\omega\), which exists by equicontinuity. Its energy is no larger by weak lower semicontinuity and its distribution is unchanged. Any reversal of the order at points with different pole heights would improve the integral strictly by reflecting one point to the other, using continuity on an open neighborhood. The closure is preserved by any one further operation. Thus the maximizer is radial and nonincreasing in the polar angle by continuity. Its radial function \(g(\theta)\) is zero from \(\beta\) onward. The substitution \(h=g\sin\theta\) gives
\[
 \int_0^\beta |g'|^2\sin^2\theta\,d\theta
     =\int_0^\beta (|h'|^2-h^2)\,d\theta,\qquad h(0)=h(\beta)=0 .
\]
The sine series inequality gives the asserted bound.

Set \(\alpha=\pi/\beta-1\). Completing the square with \(Z-\alpha V\) gives \(s I_v'\ge 2\alpha I_v\). When both energies are positive, the two positive trace areas are nonzero by the submean principle, and disjointness implies \(\beta_++\beta_-\le\pi\). Hence \(\alpha_++\alpha_-\ge2\). This proves monotonicity of \(s^{-4}I_+ I_-\) by local absolute continuity, with zero product allowed before either energy becomes positive. Also
\[
                         I_v(r/2)\le C r^{-4}\int_{\mathbb B_r} v^2 .
\]
For instance integrate the inequality for \(\Delta v^2\) against a smooth cutoff of \(|X|^{-2}\) equal to that weight up to \(r/2\) and zero beyond \(3r/4\). The singular Laplacian at zero is nonpositive, and the remaining Laplacian is bounded by \(C r^{-4}\).

At a nonzero projected pressure the two blowups \(u_\pm(sX)/s\) tend to opposite linear half-space profiles with the **same** slope \(|Pq_E(x)|\). This follows from the genuine continuation of \(U_j\) across the other's face with the common exterior values. The gradients converge off the limiting plane, and the local Lipschitz bounds for this fixed pair allow weighted dominated convergence. Thus \(s^{-4}I_+I_-\) tends to an absolute positive constant times \(|Pq_E(x)|^4\). If the projected pressure is zero the bound is immediate. The energy bounds at \(r/2\), integrating the lift over height \(|t|<r\) and using \(kr\le1\), now give (475.1). At a rim the two limiting gradients agree from \(E\) and are parallel to independent normals, hence vanish.

On exposed faces in \(B_{2r}(a)\) the estimate bounds the magnitude of the projected gradient by the second term of (475.2), with an absolute constant. Multiply this bound by \(e^2\) and denote the result by \(L_0\). In the lifted ball of radius \(2r\) about \((a,0)\), the function
\[
                (e^{kt}|\nabla_x(Pf)|-L_0)_+
\]
in \(E\) extends by zero as a continuous subharmonic function. This uses harmonicity of the lifted spatial derivatives there, the boundary bound and the submean inequality at zeros. By submean on balls of radius \(r/2\) about \((y,0)\), \(y\in B_r(a)\), its value is at most \(Cr^{-3/2}\|\nabla(Pf)\|_{L^2(B_{2r}(a))}\). The cutoff energy identity in \(E\) bounds this last expression by \(Cr^{-5/2}\|Pf\|_2\), using the zero trace as in Proposition 251. This proves (475.2).

# Proposition 476. The outside of a limiting connected pair is fixed by the support of its omitted fields, even for one bounded real quadrature

## statement

Consider a sequence of distinct equal-column pairs, with the original fixed \(k,d\), both bodies always in one fixed ball. Let
\[
 K_n=\mathbb R^3\setminus E_n,\qquad K_n\longrightarrow K
                    \quad\text{in Hausdorff distance}.
\]
Use \(f_n,W_{j,n},Q_n\) as in Proposition 473. Use \(P_n\) the identity for all \(n\), or a real quadrature with \(\gamma_n\to\gamma\), and suppose
\[
              \sup_n\sum_j\|P_n W_{j,n}\|_2<\infty .                 \tag{476.1}
\]
In the real case suppose also that the common columns \(F_n\) converge in distributions on \(S^2\) to a smooth function \(F_*\). In the identity case convergence in \(C^\infty\) to some \(F_*\) follows after passing to a subsequence.

After further subselection \(P_n f_n\to v\) locally uniformly and strongly in local \(H^1\), with a locally uniform Lipschitz bound. The limit is zero everywhere on \(K\), solves Helmholtz off \(K\), and has the exterior spherical coefficients of the prescribed plane and the limiting outgoing column, projected by the limiting selector. In the complex case this is a hard Dirichlet solution for \(K\). Also \(P_n W_{j,n}\to V_j\) strongly in \(L^2\) and weakly in \(H^1\). With support understood as closed distributional support one has
\[
      \operatorname{fill} K
          =\operatorname{fill}\big(\operatorname{supp}V_1
                                 \cup\operatorname{supp}V_2\big),
                                                                    \tag{476.2}
\]
where filling means adjoining every bounded component of the complement. In particular the right side is connected. More strongly, **every compact subset** of the unbounded component off the two supports misses \(K_n\) entirely for all sufficiently large \(n\) on this subsequence, including at all zeros of \(v\) in that component.

## proof

Propositions 473 and 474 hold with \(f,W_j\) replaced by \(P_n f,P_n W_j\). Indeed projection preserves the equations and the opposite conormals, so the measure comparison for the corresponding modulus and the harmonic replacement hold unchanged. The same \(Q\) works since the projected exterior is zero there and the omitted fields are zero off it. A real quadrature of a physical total cannot vanish identically in \(E\) by the plane at infinity.

The exact cutoff energy identity or Proposition 353 gives \(\|\nabla P_n W_{j,n}\|_2=k\|P_n W_{j,n}\|_2\). This proves the stated compactness of the omitted parts. For \(\mu_n=Lf_n\), the projected pressure measure \(P_n\mu_n\) has bounded total variation by (473.1), tested with a cutoff equal to one near the housing. Indeed the controlling positive measure has total mass \(k^2\int\sum_j |P_nW_{j,n}|\). In the identity case the formula \(F_n(\theta)=-\widehat\mu_n(k\theta)\) gives compactness in every smooth angular norm. Moreover \(f_n=p-\Phi*\mu_n\) by the equation and outgoing uniqueness, with no interior spectral assumption, so \(f_n\) is bounded in local \(L^2\) by local square integrability of the kernel.

In the real case put \(c_n=e^{-i\gamma_n}\). The same representation gives
\[
 P_n f_n=P_n p-\Re\Phi*P_n\mu_n+
                   \Im\Phi*\Im(c_n\mu_n).
\]
The last term is locally bounded in every smooth norm. Indeed \(\Im\Phi(x)=k(16\pi^2)^{-1}\int_{S^2}e^{ik\theta\cdot x}\,d\theta\) and
\[
 \widehat{\Im(c_n\mu_n)}(k\theta)=
       \frac{-c_n F_n(\theta)+\bar c_n\,\overline{F_n(-\theta)}}{2i}.
\]
Distributional convergence gives uniform bounds on compact smooth test families by uniform boundedness. The middle term is again bounded in local \(L^2\). This calculation is needed since the other real pressure need not have a bounded norm.

Proposition 475 now gives the locally uniform Lipschitz bounds and hence local uniform convergence on a subsequence. The limit vanishes on \(K\) by Hausdorff convergence, and solves the equation off it by interior convergence. It has the hard zero trace in the variational sense. Indeed a compact cutoff times the limit can be approximated in \(H^1\) by truncation of each real component away from zero followed by smoothing off \(K\). For every smooth compactly supported real \(\chi\), testing by \(\chi^2\) times the field gives
\[
       \|\nabla(\chi v)\|_2^2=k^2\|\chi v\|_2^2+\|v\nabla\chi\|_2^2 ,
\]
and the same identity holds before the limit. Weak \(H^1\) convergence and norm convergence prove strong local convergence. The limiting free coefficients can be read mode by mode on a large enclosing sphere. Each spherical harmonic of an outgoing wave is its FF4 coefficient times the corresponding outgoing radial Hankel factor with the fixed normalization. This statement passes to each projected mode by distributional convergence, using real harmonics for a real projection. In particular \(v\) is nontrivial on the unbounded component. Otherwise each projected incident coefficient would cancel the limiting outgoing contribution. Equivalently on the end the latter has smooth far amplitude and decays, as can also be seen directly from the compact limiting projected measure and the smooth standing correction above. The nondecaying plane or its standing quadrature prevents this cancellation.

Let \(T=\operatorname{supp}V_1\cup\operatorname{supp}V_2\subset K\), and let \(O\) be the unbounded component of its complement. The projected version of (473.1) shows that \(Lv=0\) on all of \(O\), by testing the positive measure bound on compact subsets there and using strong \(L^2\) convergence of the omitted fields. Thus \(v\) is real analytic and not identically zero on \(O\), and its zero set there is volume null. In particular
\[
                           |Q_n\cap L|\to0
           \quad\text{for every compact }L\subset O,                \tag{476.3}
\]
because \(P_n f_n\) converges uniformly and vanishes on \(Q_n\).

If any \(K_n\) met a fixed compact in \(O\) infinitely often, take a convergent subsequence of contact points. Join their limit to a point beyond the common housing by a compact path in \(O\), with short initial segments to the chosen points. There would be \(x_n\in\partial E_n\) in a common compact subset of \(O\), with a further limit \(x\in O\). Choose \(R>0\) so \(\bar B_{2R}(x)\subset O\). The local numerator \(M\) in Proposition 474 for the projected fields is bounded uniformly, by the lifted submean bound for each omitted field from (476.1) and uniform convergence of the exterior. The denominator \(m\) is bounded below since \(v\) is nontrivial on \(B_{R/32}(x)\), even if \(v(x)=0\). Proposition 474 contradicts (476.3). Therefore \(K\cap O=\varnothing\), proving (476.2) by the two inclusions.

Finally the two closed bodies of each pair intersect. If disjoint, their common exterior is connected by detouring around each in disjoint exterior wall collars. Their two totals then glue to an entire total with outgoing correction, forcing the correction to be zero, impossible on either wall. The union is connected, its fill \(K_n\) is connected, and so is the Hausdorff limit \(K\) and its fill. This proves the last connectedness assertion.

The result uses exact matches at each stage. The bounded-energy approximations to a disconnected column in local sources 1365 and 1438 give no such common sequence of omitted eigenfields.
