# Proposition 273. Angular averaging at ordinary contact is a local elliptic boundary operator

## statement

Work near a real smooth wall patch of an original reference. Write \(Y=(U^+,U^-)\) and \(q=\partial_\nu Y\), with the normal into its own fluid. At foot \(y\) let \(v\) run over the unit tangent circle and use
\[
                  Z=y+\lambda(y,v)(\nu+iv).
\]
Work on compact subcharts with \(\Re\lambda>0\), smooth \(\lambda\), a single ordinary touch at \(y\), positive second variation of exterior clearance there and no other contacts. Use the genuine physical continuation from the open side with the small outward normal shift, on a lift with the near-positive root convention specified below. Small smooth changes of \(\lambda\) preserving this chart are allowed. No support plane condition is required.

For a constant real unit vector \(e\), put \(W=D_e^jY\) and \(g=W|_\Gamma\). Average the continued values of \(W(Z)\) in \(v\) with a smooth row \(a(y,v)\) compactly supported in such charts (sums and integrals over auxiliary compact parameters are allowed). Up to a localizing remainder specified below the resulting map from \(g\) is an operator of order \(-1/2\) on the two-dimensional real wall. Its leading symbol, on testing by \(e^{i\xi\cdot x}\) in orthonormal surface coordinates, is
\[
          \frac{2(2\pi)^2}{4\pi\sqrt{2\lambda(y,-\hat\xi)}\sqrt\pi}
                    |\xi|^{-1/2}a(y,-\hat\xi).                        \tag{1}
\]
Use arclength in the tangent circle and interpret the expression as zero off the chart. A simultaneous change of the local root sign multiplies this symbol by \(-1\). In particular the two physical signs have the same symbol with the same root choice.

Here is a quantitative local convention for this assertion. Use nested real wall boxes and outer collars in fixed smooth coordinates, with the smaller and larger separated by a coordinate margin \(h\), \(0<h<h_0\). Sobolev norms include ordinary real coordinates; integration over \(e\) in \(L^2\) may be included. Denote by \(E_j,L_j\) the \(H^1,L^2\) norms of \(W\) on the larger collar. One may localize \(g\) by a cutoff equal to one on intermediate boxes. On the smaller box the averaged output equals the principal operator of (1) on this localized trace with error bounded in \(H^1\) by
\[
 C h^{-M}\|a\|_{C^M}
           \left(L_j+C^{j+1}j! h^{-M(j+1)}\right),                   \tag{2}
\]
for fixed sufficiently large \(C,M\). The full output obeys the same bound with \(E_j\) in place of \(L_j\). For any fixed finite \(C^s\) norm on the contact charts the unaveraged \(W(Z)\) obeys the bound with a larger fixed \(M\) and \((1+j)^M\sum_{i\le j+M} E_i\) in place of \(L_j\), omitting \(a\). This last estimate permits a supremum in \(e\) when \(E_i\) include the angular integral. The constants can depend on the true solution and the chart family. They do not depend on the derivative order \(j\).

## proof

**Localization.** Each component of \(W\) is a genuine Helmholtz solution in the same own exterior, with incident term the derivative of its plane and the indicated outgoing or incoming remainder. Its representation is the incident term plus double layer of its Dirichlet trace minus single layer of its material-outward normal derivative. This follows by the exterior Green identity for the scattered field and the interior one for the differentiated incident wave. On a marked path of continuation use the continued square roots. In the positive charts considered here the root near \(y\) is chosen by increasing the target a small distance in direction \(\nu\) and taking the root near \(\sqrt{2\lambda}\) times the positive square root of that small distance. A consistent other lift only changes the indicated singular sign. All contact charts in Propositions 270–272 have the near-positive choice by their small real-fluid deformation. We use only charts where the actual continuation of the two fields and these derivatives on the specified bank is given by the physical layer formulas.

We explain why the far part in a shrinking real chart need not cost global high derivatives. Cut the working wall patch at a margin comparable to \(h\) beyond the target feet. Outside that intermediate patch push the integration surface a distance \(c h^2\) into the fluid, keeping it fixed near the feet and using a smooth transition within the larger box with cutoff derivatives \(O_l(h^{-l})\). The transition can be supported at distance at least a fixed multiple of \(h\) from all the feet of the smaller box. Uniform quadratic clearance and compact separation on the rest ensure, for \(c\) fixed small, that the swept part is disjoint from all characteristic circles. More precisely, outside the fixed near-foot patch at chart distance \(\gtrsim h\), each point on the swept part has circle distance \(\gtrsim h^2\). This follows from the quadratic distance bound along the real circle near its unique minimum and the triangle inequality for points whose nearest circle point is closer than the chart margin to the foot. It persists for small open-side target shifts at each fixed \(h\). Green's formula in the swept region transfers the representation to this new surface, continuing the kernel from the original bank. The sweep is a normal collar and the kernel has no zero squared distance on the moved part, so its original lift extends along each real normal segment. Equivalently integrate the divergence-free Green form during the deformation.

On the surface a full distance \(c h^2\) from the wall, \(W\) and its needed fixed further derivatives cost at most \(C^{j+1} j! h^{-M(j+1)}\) by interior analyticity. For example use the harmonic lift \(e^{ks}U\) in one extra real variable and the Poisson kernel on balls of radius comparable to \(h^2\). The kernels and fixed derivatives away from the feet cost only fixed powers of \(1/h\), by the distance bound in Proposition 269. The incident terms have the same allowed bound. The transition region and any separated parts within the larger chart give smooth errors bounded by \(C h^{-M} L_j\). Here are details on the trace convention in that assertion. In a smooth local domain, for a smooth Helmholtz solution \(w\), its Dirichlet and Neumann traces have \(H^{-1/2},H^{-3/2}\) norms bounded locally by the volume \(L^2\) norm with polynomial cutoff costs. In Green's formula take test functions of class \(H^2\) with the two prescribed traces separately. The lift of boundary data \(f_0,f_1\) in flat coordinates can be taken in tangential Fourier variables as
\[
 e^{-t\langle\xi\rangle}
       ((1+t\langle\xi\rangle)\widehat f_0+t\widehat f_1),\qquad t\ge0.
\]
Integration proves the \(H^2\) bound by \(H^{3/2},H^{1/2}\) data. Smooth flattening and cutoffs change it by powers of \(1/h\) only, also on the pushed surface using its outer side within the larger collar. This proves the weak trace estimates. The corresponding \(H^{1/2},H^{-1/2}\) bounds by \(H^1\) follow by the ordinary trace estimate (in flat coordinates integrate the normal derivative of the squared Fourier magnitude) and the weak Green formula with \(H^1\) lifts. In all these estimates finitely many cutoff derivatives suffice. Partitions with overlapping margins separate the true local traces from the smooth transition before applying the estimates.

**Kernels after averaging.** For a surface displacement from \(y\) with tangent coordinates \(t=r\theta\), \(r>0,\ |\theta|=1\), set \(q_0=Q_{x}(Z)/(2\lambda)\) where \(x\) is the displaced source. At the foot
\[
              q_0=-i v\cdot t+O(r^2).
\]
At \(v\cdot\theta=0\) the real quadratic coefficient is strictly positive by nonfocality: in the normal graph \(X=\tfrac12 K(t,t)+O(r^3)\) it is \((\Re(1/\lambda)-K(\theta,\theta))/2\). Thus the leading single-layer kernel is
\[
           \frac1{4\pi\sqrt{2\lambda}}(-iv\cdot t+0)^{-1/2}.
\]
The leading double-layer kernel replaces the last factor by
\(\tfrac12(-iv\cdot t+0)^{-3/2}\), since the material-outward derivative of \(q_0\) in the source is \(-1\) at the foot. The sine parts are smooth, and the cosine power series and surface Jacobian give smooth amplitudes in polar coordinates.

After angular integration each singular kernel is \(r^{-\gamma}\) times a smooth function of \(y,\theta,r\) down to \(r=0\), for \(\gamma=1/2,3/2\), with the displayed leading parts. To justify this at an angular zero use a local angle coordinate \(s\), for which \(\partial_s(q_0/r)\ne0\). A smooth cutoff localizes to the simple crossing. For \(\gamma=3/2\) integrate by parts using
\[
         (q_0/r)^{-3/2}
         =-2(\partial_s(q_0/r))^{-1}\partial_s(q_0/r)^{-1/2}.
\]
Any further fixed derivative in \(y,\theta,r\) of a negative power can likewise be transferred to smooth amplitudes by angular integration by parts. The power \(-1/2\) is uniformly integrable using \(\Im(q_0/r)\) as real coordinate, with the limit selected by the positive real part at its zero. Thus all these differentiated integrals are continuous up to zero and agree with the positive boundary distributions. No delta mass at \(t=0\) is discarded. For a positive normal target shift \(s_0\), the expansion of the scaled argument has the added term \(s_0/r\) with an error \(O(r+s_0+s_0^2/r)\). If \(s_0/r\) is bounded, the same angular estimates apply for sufficiently small \(r,s_0\), including the uniform nonzero angular derivative near the two zeros. If \(s_0/r\) is large the constant term dominates. The averaged kernels are therefore bounded by \(C r^{-\gamma}\) up to smooth terms, integrable against \(r\,dr\). Passing to the limit against smooth real traces is justified. The corresponding unaveraged smooth estimates use source integration by parts on a real tangent coordinate as in Proposition 264. After any fixed number of transfers the remaining integrable kernel against bounded amplitudes has a uniform bound. Sobolev embedding after finitely many real differentiations controls these amplitudes. Derivatives in ambient coordinates of a directional polynomial \(D_e^jY\) can be estimated on the sphere by the \(L^2_e\) norms of the next directional polynomials with only fixed polynomial costs, by differentiating in \(e\), using homogeneity and the degree-\(j\) angular harmonic bound. This gives the unaveraged assertion with \(M\) increased.

For the principal Fourier multiplier use
\[
       (-iv\cdot t+0)^{-\gamma}
           =\lim_{\epsilon\downarrow0}\frac1{\Gamma(\gamma)}
                  \int_0^\infty s^{\gamma-1} e^{-\epsilon s+i s v\cdot t}\,ds .
\]
Testing against \(e^{i\xi\cdot t}\) gives the factor
\((2\pi)^2|\xi|^{\gamma-2}/\Gamma(\gamma)\) at \(v=-\hat\xi\) by polar change of variables. As \(\Gamma(3/2)=\sqrt\pi/2\), the two constants after including \(1/2\) agree. Before eliminating the normal trace \(g_1\), the leading result is thus the factor in (1) **without its leading 2**, times the row acting on \(g-|\xi|^{-1}g_1\). General coordinates use the induced metric in the covector length and its dual direction, by the linear tangent change of variables.

**Orders and normal trace.** We specify the elementary local operator estimates used here. A localized kernel in two variables \(r^{-\gamma}\) times a smooth polar amplitude has symbol of order \(\gamma-2\); subtracting its leading homogeneous term lowers the order by one. Indeed dyadic annuli of radius \(s\le1\) give after \(\beta\) frequency derivatives bounds \(C s^{2-\gamma+|\beta|}(1+s|\xi|)^{-N}\) by integration by parts on a fixed annulus, also with fixed base derivatives. Summing gives the assertion, and an extra factor of \(r\) gains one order. Truncating the homogeneous leading kernel away from the diagonal does not change its large frequency symbol up to rapidly decreasing terms by the same integration by parts on exterior annuli. For compactly chart-supported symbols with these bounds, order \(m\) maps \(H^p\) into \(H^{p-m}\) by Fourier transformation in the base variable: the kernel in frequency is bounded by \(C_N(1+|\xi-\eta|)^{-N}\langle\eta\rangle^m\). The leading symbol of a composition is the product, with error one order lower. In the Fourier formula replace the outer symbol at shifted frequency \(\eta+\zeta\) by its value at \(\eta\), using the first frequency derivative for \(|\zeta|\le\langle\eta\rangle/2\) and rapid decay of the inner symbol's base Fourier transform in \(\zeta\) otherwise. These proofs use fixed finite seminorms for every fixed pair of Sobolev orders, so margins and fixed cutoff derivatives cost fixed powers of \(1/h\). Operators separated by a margin have smooth kernels with these polynomial losses by integration by parts. All local inversions below need only the inverse leading symbol at high frequencies, leaving one lower order in error.

The ordinary exterior boundary limit of the representation is
\[
              S_0 g_1=(-\tfrac12+K_0)g+\text{smooth terms}.
\]
Here \(S_0\) has leading symbol \(1/(2|\xi|)\) from \(1/(4\pi |t|)\) (equivalently the tangential Fourier transform of the three-dimensional Laplace kernel). \(K_0\) has order \(-1\) since the normal numerator on the real wall vanishes to order two. The double-layer jump is \(+g/2\) on the fluid side: on a plane the extra kernel is \(s_0/(4\pi(|t|^2+s_0^2)^{3/2})\) of limiting mass \(1/2\), and the curved remainder has the integrable order just described by tangent subtraction. Localize on successively smaller boxes with the preceding separated errors. Multiplying by an operator with leading symbol \(2|\xi|\) gives \(g_1=-\operatorname{Op}(|\xi|)g\) modulo an \(H^{-1/2}\) error controlled by the weak trace bounds and the analytic remainder. Indeed the lower orders act on \(g\) with order zero and on \(g_1\) with order \(-1\). Substitution in the averaged expression gives the second identical contribution to (1), not a cancellation. The remaining operators on \(g,g_1\) have orders \(-3/2,-5/2\), or use the just stated error with order \(-3/2\). Hence they map into \(H^1\) at cost (2). This proves the proposition.

This calculation uses the local physical symbols in native branch 37-current as motivation. The angular integral and its lower-order estimates are needed here; testing a single oscillatory packet would not supply (2).

# Proposition 274. A full family of rank-two contacts controls local physical derivatives

## statement

Use the conventions of Proposition 273. Suppose \(q(y_0)\ne0\) and at each unit tangent \(v\) there is a smooth family near \((y_0,v)\) as in that proposition, with a simple common ruling root of the two physical fields. Require a common graph on the adjacent open side, continued up to this root, and
\[
               R=\partial_\lambda Y(Z),\qquad
                     \det(q(y),R(y,v))\ne0.                         \tag{1}
\]
The open-side condition here means that on a sufficiently small fixed surrounding ruling contour, simultaneous small real translations into the open chamber give a common inside zero tending to the marked root. The contours and simple zero can depend on the chart. In particular this holds in the short-root continuation of Proposition 270.

Shrink the wall chart, fix a smooth nonzero row \(P\) annihilating \(q\), and extend it constantly on normal segments. Use \(W_j,E_j,L_j\) of Proposition 273, with \(L^2\) integration over \(e\). There is a fixed linear combination \(\mathcal B\) of contact averages such that on nested boxes of margin \(h\) as there
\[
 E_m(\text{smaller}) \le C h^{-M}
  \left(\|\mathcal B W_m\|_{H^1_y L^2_e}+
        \|P W_m\|_{H^1_x L^2_e}+L_m+
                 C^{m+1}m!h^{-M(m+1)}\right),                     \tag{2}
\]
with right side on larger boxes. For \(m\ge1\), \(\mathcal B W_m\) is a sum of contact averages on the surrounding contours of products of jets \(W_{l_i}\), \(l_i\ge1,\ \sum l_i=m\), with \(b\ge2\) factors. Apart from these jets the coefficients in any fixed finite smooth norm cost at most
\[
                   C^{b+1}m!/\prod_i l_i!                          \tag{3}
\]
per ordered composition, including multiplicities. In estimating such a term one can use the full averaged estimate of Proposition 273 on a largest factor and fixed finite smooth norms on the others.

## proof

Take a finite cover and smaller coordinate patches of the angle circle, persisting on a small common wall box. In each choose constant components, writing \(Y_1,Y_2\) in this basis, with \(R_1\ne0\). In the following row formulas change back to the original basis on the right. At the foot the functions of the ruling variable are holomorphic, including their fixed Cartesian derivatives. Indeed on a slightly larger disk all the open-side translations by a small positive normal have holomorphic fields and the limits with their derivatives are uniform by the simple-contact kernel estimates in Proposition 273. On a small circle in that disk \(Y_1\) stays away from zero and has just one simple inside zero. Thus for small real translations \(T\) toward the fluid in an open cone,
\[
           \frac{1}{2\pi i}\int_{\rm circle}
              \frac{Y_2(y+\lambda(\nu+iv)+T)}
                   {Y_1(y+\lambda(\nu+iv)+T)}\,d\lambda=0 .
\]
Use the face of the physical lift specified in the hypothesis. Shrinking the circle preserves contact clearance, since at the foot the ruling is always tangent and the second variation is strict. Shrinking the charts gives fixed circles per chart by continuity. For Proposition 270, continuation of the common graph by its simple implicit zero persists on the adjacent chamber by the open-side construction there. A cone of inward translations into this chamber exists since the first variation for translation by \(\nu\) is strictly positive uniformly over the small disk.

Differentiate \(m\) times in the constant Cartesian direction \(e\) in the open cone, then take the limit. The two linear terms under the integral are \(W_{m,2}/Y_1-Y_2 W_{m,1}/Y_1^2\). At the marked graph \(Y_2\) vanishes too, so their residue is exactly
\[
                 \ell W_m(Z),\qquad
                    \ell= R_1^{-1}(-R_2/R_1,1).
\]
The remaining terms follow by expanding the reciprocal denominator in the increment of the translated first component and the numerator to first degree in its increment. In the coefficient of degree \(m\) this gives (3) after multiplication by \(m!\). Any fixed number of derivatives in the smooth parameters adds only a fixed power in \(b\), absorbed in (3). In particular, **no** derivatives of order growing with \(m\) act on the frame or the wall chart in this formula.

Multiply these identities by a smooth partition in \(v\), divided by \(\ell q\) and the nonzero scalar coefficient of \(|\xi|^{-1/2}\) in (1) of Proposition 273, and integrate. The average of the linear terms defines \(\mathcal B\). Its symbol on wall traces is \( |\xi|^{-1/2}L(y,\hat\xi)\) with \(Lq=1\). On the right each product under its original contour can be averaged by taking all but a largest factor as part of the smooth amplitude in Proposition 273. For fixed \(e\) the estimates there are linear in the amplitude norm. Thus one may bound those other factors uniformly in \(e\), keeping the largest in angular \(L^2\). This proves the asserted product rule.

For completeness use the trace \(g_m\) on the wall. Apply a tangential operator of symbol \(|\xi|^{1/2}\) cut off at low frequencies to the localized first output and take \(P g_m\) as second output. The leading matrix with rows \(L,P\) is invertible on each unit covector since its action on \(q\) has first entry one and second entry zero, and \(P\) has rank one. Compose with the inverse leading symbol with nested cutoffs and the elementary order estimates of Proposition 273. This bounds \(g_m\) in \(H^{1/2}\) on an intermediate box by the right side of (2). The error of order \(-1\) uses \(g_m\) in \(H^{-1/2}\), controlled by \(L_m\). All cutoffs, including smooth extensions of the rows from a slightly larger fixed coordinate box and frequency cutoffs at zero, cost fixed powers of \(1/h\). In this argument one can first multiply the outputs on the intermediate boxes by cutoffs before differentiating, so that no information on the other patches of the connected surface is required.

Finally lift the intermediate Dirichlet trace to a collar function \(f\) in \(H^1\) by the exponential Fourier extension of Proposition 273 and cutoffs. In the weak equation for \(W_m\) test by \(\chi^2(W_m-f)\), with \(\chi=1\) on the smaller box, supported where the two traces agree. Thus
\[
      \|\chi\nabla W_m\|_2^2
          \le \tfrac12\|\chi\nabla W_m\|_2^2
                         +C h^{-M}(L_m^2+\|f\|_{H^1}^2),
\]
by Cauchy–Schwarz on the gradient cutoff and lift terms and the zeroth order term. Integration over \(e\) gives (2) with increased fixed constants.

# Proposition 275. Local finite Gevrey regularity from ordinary contacts at arbitrary distance

## statement

Under the full-circle hypotheses of Proposition 274, the wall near \(y_0\) and the true fields up to the wall are Gevrey of some finite order. In particular this is necessary at each sufficiently close positive-offset foot in the twisted, varying-phase, nonorthogonal case of Proposition 271. The conclusion is local at the foot, without uniform constants as the offset tends to zero. No local convexity of the given embedding, change to conformal coordinates or smallness of the ruling parameters is required in the general assertion.

Reference 1752, Section 3, supplies the real parity method used below. Reference 1765, received during this derivation, gives a quantitative order by a different argument for local contacts surviving its convexifying coordinate change. Here we prove the conclusion directly in the physical coordinates with the additional reach of Proposition 273.

## proof

**Real wall estimate.** Use the notation of Proposition 274 and a constant component \(Y_1\) with \(q_1\ne0\) on a box. For a tangent unit \(t\), write the normal section of the wall at \(y\) as \(y+s t+z(s)\nu\). All the following series at real points are formal, using one-sided smooth jets. Write
\[
  V=P(y)Y(y+st+z\nu),\qquad
  D(s,z)=-q_1^{-1}\sum_{a\ge2}D^a_{st+z\nu}Y_1(y)/a!.
\]
Then \(z(s)=D(s,z(s))\) and \(V(s,z(s))=0\). Thus
\[
     P D_t^jY=-j!\sum_{\ell\ge1}\ell^{-1}
          [s^j z^{\ell-1}]\, V_z(s,z)D(s,z)^\ell .                 \tag{1}
\]
To see the coefficient identity, insert a parameter \(u\) in \(z=uD(s,z)\). The formal residue of \(V(1-uD_z)/(z-uD)\) at the small root gives the substituted series. Expanding first in \(u\) and integrating by parts in \(z\) gives the displayed coefficients, and each degree uses only finitely many on setting \(u=1\). In (1) the constant of \(V_z\) is zero by \(Pq=0\). Consequently products have \(b=\ell+1\ge2\) factors of orders \(l_i+1\), \(l_i\ge1\), with \(\sum l_i=j-1\). Their total number of normal slots is \(\ell\). Extend the products into the collar by the same derivatives there with the frame and low coefficients evaluated at the nearest foot, still omitting the zero constant.

Use \(R_j=P W_j\). At a wall point the part of this homogeneous polynomial in \(e\) even under normal reflection can be recovered from (1) and
\[
                 \Delta_e R_j=-k^2j(j-1)P W_{j-2}.
\]
In fact lower harmonics of degree \(a\le j-2\) are obtained by division by \(j(j+1)-a(a+1)\), using the radial part of the polynomial Laplacian. After subtracting their equator trace, recover the even degree-\(j\) harmonics by the equator Fourier coefficients. For normalized spherical harmonics of azimuthal index \(l\) with \(j-|l|\) even the squared equator modulus is
\[
  (2j+1)(4\pi)^{-1}4^{-j}\binom{2a}{a}\binom{2c}{c},
  \qquad a=(j+|l|)/2,\quad c=(j-|l|)/2,
\]
by the Legendre polynomial derivative at zero. This is bounded below by a positive constant by the central binomial estimates. All other modes vanish there. The angular supremum for a polynomial of degree \(j\) on the sphere is at most \(C(1+j)\) times its \(L^2\) norm by the sum of squares of an orthonormal harmonic basis, constant by rotations. The angular gradient in \(L^2\) costs \(C(1+j)\) by the spherical eigenvalues, and homogeneity gives the same bound for the ambient gradient. These arguments give only fixed polynomial costs for the recovery in \(L^2_e\), also with one spatial derivative of the changing frame. We may project onto permitted Fourier indices in the off-wall extension.

For order \(j=m\) let \(A_m\) denote the \(H^1_x L^2_e\) norm of this extension of the even part on the collar. For \(j=m+1\) let \(D_{m+1}\) denote the \(L^2\) norm of the even part on the wall including \(e\). On smaller boxes of margin \(h\), the following bounds hold, with the volume norms on the larger:
\[
 \begin{split}
 A_m,\ D_{m+1}\ \le\ C(m/h)^M E_{j-2}
   +\sum_{\substack{b\ge2,\ l_i\ge1\\\sum l_i=j-1}}
        (Cm/h)^{Mb}\frac{j!}{\prod l_i!}\,
        E_{l_*+1}\prod_{i\ne *}\sum_{a\le l_i+M}E_a ,
                                                                  \tag{2}
 \end{split}
\]
respectively with the just specified \(j\), and \(*\) a largest index. We take \(m\ge2\) and increase absolute finite exponents as needed. To verify, a mixed derivative with \(a\) exceptional unit slots in an otherwise repeated direction is bounded by \((C(1+j))^{C(1+a)}\) times the angular \(L^2\) norm of the directional polynomial, by \(a\) angular or ambient polynomial differentiations and the supremum bound above. Each differentiation reduces the degree and the normalizing descending factorial can just be dropped. In (1) the total exceptional count is \(b-1\). Their placement, binomial factors and the one derivative of \(V\) cost at most \((C(1+j))^{C b}\) after extracting \(1/\prod l_i!\). One spatial derivative of a moving vector costs only a further polynomial by the product rule. Take the largest in \(H^1\), including for its boundary \(L^2\) trace. The other factors and one spatial derivative are bounded in supremum by fixed further spatial derivatives and the three-dimensional \(H^2\) embedding on boxes. Additional spatial derivatives of degree-\(r\) directional jets are controlled by the higher directional polynomials by differentiating in \(e\), as above. Cutoffs cost fixed powers of \(h^{-1}\). This gives (2).

The physical Helmholtz equation with test matrix \(\chi^2P^*P\), with a collar cutoff \(\chi\), now gives on a smaller box
\[
 \|P W_m\|_{H^1_xL^2_e}^2
     \le C (m/h)^M
            \left[L_m E_m+A_m E_m+
                         D_{m+1}(L_m E_m)^{1/2}\right].             \tag{3}
\]
Indeed the interior terms from the cutoff and the row involve at most \(L_m E_m\). Split the pairing of the trace \(R_m\) and \(P\partial_\nu W_m\) into equal parities. For its even part use the extension tested against the equation for \(W_m\), with \(\chi^2 P^*\) multiplying the extension, costing \(C h^{-M} A_m E_m\). For its odd part the odd second factor equals \((m+1)^{-1}\nu\cdot\partial_e R_{m+1}^{\rm ev}\), bounded by \(C D_{m+1}\). Bound the first by \(C h^{-M}(L_m E_m)^{1/2}\) by integration of the normal derivative of the squared modulus with a cutoff. This proves (3) on nested boxes. In particular the occurrence of order \(m\) in (2) for \(D_{m+1}\) is paired with a smaller norm in (3).

**Nested estimates.** Take boxes with collars \(\mathcal U_r,\ 0\le r\le1\), varying linearly in coordinate widths, strictly decreasing with \(r\), compactly in the preceding charts. The last has positive width and depth. We write \(E_j(r)\) for the volume norms. All constants and fixed exponents in the derivative and multiplication estimates are independent of the derivative indices. First increase an integer \(M\ge10\) to dominate all their fixed powers and derivative shifts, including the unaveraged estimates of Proposition 273 for the amplitude norm in its averaged estimate. Take
\[
 B>10M,\qquad K>1000M(B+2),\qquad
                       \sigma>1000(K+M+B)^2.
\]
These large orders avoid any need to optimize. Put
\[
       p_j=(j-B)_+,\qquad N_j=\sup_{0<r\le1}r^{Kp_j}E_j(r).
\]
If the claimed type of bound for \(N_j\) fails, there are increasing record indices \(m>B\) where
\[
 H=\left(N_m/(p_m!)^\sigma\right)^{1/p_m}\longrightarrow\infty,\qquad
 w_j=H^{p_j}(p_j!)^\sigma,\quad
        E_j(r)\le C w_j r^{-Kp_j}\quad(j\le m),\quad N_m=w_m.       \tag{4}
\]
Use records with \(H\ge1\). The cutoff losses in (2), (3) and Proposition 274 use a fixed number of boxes at margins \(c r/(m+1)\) from \(\mathcal U_r\), with fixed sufficiently small \(c>0\). The factors of \(r^{-Kp_j}\) for \(j\le m\) change by at most a fixed constant.

For the contact products of Proposition 274, use the averaged bound of Proposition 273 with the other factors as amplitude, estimating those by its fixed smooth bound. This gives the same product estimates as (2) with total \(m\), factorial \(m!\), and **largest index unshifted**, i.e. with \(w_{l_*}r^{-Kp_{l_*}}\) in place of the shifted largest norm, and with all other norms replaced by \(C w_{l_i+M}r^{-Kp_{l_i+M}}\). Here are details needed for the analytic remainders. For each order \(l\) take its own additional margin \(c r/(l+1)\), allowing finitely many such enlargements to bound amplitudes for the averaged operator. The amplitudes need bounds just on the output chart and fixed smooth extensions by cutoff to a slightly larger chart. A second enlargement for a smaller factor uses its own margin. For the smaller factors \(l\le l_*\), the two changes in the power \(Kp_{l+M}\) cost a bounded constant, since \((l+M)/(1+l)\) is bounded. The index \(l+M\le m\) for all those factors at large \(m\). For \(l>B\) the remainders
\[
            C^{l+1}l!((l+1)/r)^{M(l+1)}
\]
are bounded by \(C' w_l r^{-Kp_l}\) by the choices of \(K,\sigma\) (using \(p_l=l-B\)). Exterior fixed powers and polynomial factors are charged to \((C m/r)^{M b}\), increasing the initial universal polynomial bound if necessary. For \(l\le B\) use smoothness of the actual jet on the fixed compact contact charts directly, also to bound the average of a product if its largest order is this small. This argument avoids a cost \(m^{M(l+1)}\) for a low-order factor next to a large one. Constants for finitely many low orders are allowed.

**Product comparison.** We give the counting in detail. Write \(n=\sum l_i\) equal to \(m\) for contact terms and \(D_{m+1}\), and \(m-1\) for \(A_m\). Put \(d=0\) for contacts, \(d=1\) for the two real products, \(d_*=d,\ d_i=M\) otherwise. Let \(a=m-n\), \(s_i=(l_i+d_i-B)_+\), \(J=n!/\prod l_i!\). Define \(u=b-1-d+a\), so \(u=b-1\) except \(u=b-2\) for \(D_{m+1}\). Then for large \(m\)
\[
  p_m-\sum s_i\ge u/2,\qquad
       J\left(\frac{\prod s_i!}{p_m!}\right)^\sigma
              \le C_{B,\sigma}^{b}m^{\,2-\sigma u/4}.              \tag{5}
\]
Indeed if the largest chosen index is active, subtract its full shift \(B-d\) and at least one for each other, giving the first estimate even with \(u\). If inactive then all \(l_i\le B\), so \(b\ge n/B\) and subtracting at least one per index suffices for large \(m\). For the second, if \(b\le 4B+8\), the largest \(l_*\ge n/b\) gives
\[
          \frac{\prod s_i!}{p_m!}
                \le C_B\, m^{d-a}/J
\]
by comparison of \(s_*!\) with \(l_*!\), the other factorials with \(l_i!\), and \(n!\) with \(p_m!\). One has
\(J\ge n!/(n-b+1)!\ge (n/e)^{b-1}\), since transferring units to the largest increases the product of factorials, and the geometric mean of the largest \(b-1\) entries is at least that of \(1,\ldots,n\). Hence \(m^{\sigma(d-a)}J^{1-\sigma}\) gives (5), including \(u=0\) at \(b=2,d=1,n=m\). If \(b>4B+8\), discard even the largest shift and use \(m^B/J\) in the factorial estimate. The same lower bound on \(J\) proves (5) then as well.

The number of ordered compositions for fixed \(b\) is bounded by \(m^{b-1}\), and replacing \(n!\) by \(j!\) in the real products costs at most \(m+1\). The powers of \(H\) do not increase after division by \(w_m\). Consequently, writing \(T_m=w_m r^{-Kp_m}\), all contact terms together and \(A_m\) separately have bound
\[
                 C m^{-\sigma/8} r^{K/4} T_m .
\]
Indeed \(u=b-1\) pays the polynomial costs and \(r^{-Mb}\), and leaves a summable geometric bound in \(b\) by (5). The linear \(E_{m-2}\) part of (2) is smaller. For \(D_{m+1}\) the \(u=0\) terms cost at most \(C(m/r)^{5M}T_m\) and \(u\ge1\) is again summably small. Also \(L_m\le E_{m-1}\le C m^{-\sigma}r^K T_m\) by (4), with a constant depending on the fixed \(\sigma\). Inserting into (3) and then into (2) of Proposition 274 gives
\[
                     E_m(r)\le o(1)\,T_m
\]
uniformly for \(0<r\le1\). Here the direct analytic remainder in the latter inequality is itself \(o(T_m)\) even after the fixed polynomial losses by (4) and \(K,\sigma\) as above. This contradicts \(N_m=w_m\).

It follows that \(E_j(1)\le C^{j+1}(j!)^\sigma\) for all orders. Fixed further derivatives and the angular estimates give supremum bounds of the same type on smaller collars. Ordinary polarization costs only a geometric factor by the real polarization identity and \(j^j/j!\le e^j\). Finally the real graph defined by the regular equation has the same Gevrey bounds. To see this directly, solve its formal normal-section equation \(z=D(s,z)\) at each foot, also allowing a fixed transverse coordinate with uniformly nonzero derivative and a bounded linear slope subtracted first. Divide each degree-\(j\) Taylor coefficient by \((j!)^{\sigma-1}\). In composing a term of degree \(a\) with positive indices \(j_i\) totaling \(j\), the inequality \(a!\prod_i j_i!\le j!\) follows by the same transfer-to-largest bound. Thus the divided coefficients are majorized by the analytic implicit series solving \(w=C'(s+w)^2/(1-C'(s+w))\) with constants enlarged, since the linear slope has been removed. Its coefficients grow at most geometrically uniformly on smaller boxes. Polarization in the graph variables gives the desired result. Applying Proposition 271 at the indicated feet proves the last assertion about crossings.

The conclusion permits nonanalytic jets. In particular it does not by itself permit a continuation through a physical source circle, and the proof does not assert that the ordinary full-circle condition holds for a general pair.

# Original target

## statement

# 三维固定单位平面波声软障碍的 CB 唯一性问题

任意预先固定实数 \(k>0\) 和方向 \(d\in S^2\)。唯一物理入射是系数严格为一的 \(p(x)=e^{ikd\cdot x}\)。

障碍 \(D\subset\mathbb R^3\) 是非空、有界、路径连通的开集。它的整个边界是一侧嵌入的紧致连通 \(C^\infty\) 曲面，自身的完整外域 \(G_D=\mathbb R^3\setminus\overline D\) 连通。允许一切符合这些条件的嵌入和拓扑。两个物体的共同流体可以有有界分支。

在整个 \(G_D\) 上取声软总场 \(U_D=p+s_D\)，满足 \((\Delta+k^2)U_D=0\) 和 \(U_D|_{\partial D}=0\)。散射场 \(s_D\) 满足出射 Sommerfeld 条件。固定远场约定
\[
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}),\qquad \theta\in S^2 .
\]

解决以下数学问题。证明对于每对这样的障碍，在所有观察方向上 \(F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\) 推出 \(D_1=D_2\)，或构造满足上述全部条件、在同一预设入射下有完全相同复远场的两个不同障碍。若使用标准化频率和方向，须给出返回给定 \(k,d\) 的精确变换。两种结论都要求完整论证和独立的全链核验。

## proof

**OPEN.** C023 (references 25–26) gives finite fibers. For a distinct pair, e069ec44db95bf21 (reference 27) gives strict nesting or exposed transverse crossings. The conormal condition in 9c6765dbbdd8695f (reference 29) removes the crossing case at its stated scope. References 31–32 prove a residual singleton fiber after perturbation in any prescribed wall patch, including the rank-one case. References 33–34 use C054(B) and 788781(T1) to produce a same-genus singleton by a localized change. The fixed exceptional pair in the target has undergone no such change. The comparison zero modes of reference 20 and the mixed incidence of references 15 and 24 retain their printed scopes. References 35–36 give sectorwise energy divergence for the toroidal limits under their stated hypotheses.

For fixed equal-data bodies, (26) constrains their two actual continuations even on hidden fluid. If the materials are disjoint above a level below \(b_F(n)\), a connected piece of one differing chamber must reach both physical walls there. In the strictly nested case reference 14 reduces equality to a complete shell eigenfunction reproducing \(p_d\) throughout \(D_+\). Proposition 14 shows that even exact interior and exterior agreement for all four real incoming and outgoing layer components can be realized by two displaced sheets. A single physical inner sheet still requires a complete zero wall of the actual continued field.

The complex-zero and focal constraints apply to fixed measured fields. They force the convex carrier to contain the centerline hull for round tubes around arbitrary space curves. Corollary 13a gives singleton data with arbitrarily many distinct cap heights passing the full paired-zero test. Formula (23) bounds the angular order of an exceptional match and allows an isolated zero at the prescribed incidence. The finite azimuthal spectrum theorem excludes that construction for a nonaxial body, while general scattered fields can have infinitely many modes. For a regular planar section, (27)–(28) determine the difference of the physical Cauchy data from the capped conormal transform. A full far-field match does not give this split. Proposition 22 obstructs a small deformation of the original integration cycle, and Proposition 23 exhibits a single atomic term acquired by continuation of a true unit-plane response. The visible-planar-patch result in Proposition 24 requires a reflecting patch on both candidates. The relative kernel in Proposition 25 loses its common output immediately for the stated mixed illumination. Proposition 26 excludes a finite real multipole representation, including at multiple centers, while leaving arbitrary physical conormals admissible. In Proposition 27 a continuation of a matched mixed-incidence field recovers the exact unit plane and the same outgoing field but loses both real wall traces. Proposition 28 does carry the zero hypersurface through a contact when the actual field extends through every real wall point touched by its circle. An arbitrary fixed pair need not supply those extensions. Propositions 29–30 distinguish the two signs at a nonreal contact without producing a physical continuation through it. The boundary jet in (32) applies on the accessible contact line, and rank two in the fluid allows exceptional zero surfaces. The nonumbilic case in Proposition 36 gives actual source area for every strictly nested hypothetical pair. Under a different illumination Proposition 37 has two radiating legal walls and distinct source and target phase ratios on an open grazing family. Proposition 38 excludes some continuously distributed source phases. A small shared material forces a discrepancy in a hidden chamber by Proposition 39; the data alone do not give equality in that chamber. The energy in Proposition 34 vanishes on a repeated level. Neither an unconditional uniqueness chain nor an exact distinct pair at the prescribed pure plane is available. No candidate has been submitted to the original verifier.
