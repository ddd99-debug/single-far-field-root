# Proposition 503. Factorization of the conformally transformed kernel along a complex null line

## statement

Use complex Cartesian coordinates \(x=(t,T),\,y=(l,\eta)\) with \(T,\eta\) two-dimensional. Fix a real tangent unit vector \(v_0\) in this two-plane and a perpendicular unit vector \(u_0\). Let \(c\in\mathbb C^3\) be constant, all products bilinear, and set
\[
 D(x)=1+2c\cdot x+c^2 x^2,\qquad V(x)=k^2/D(x)^2,\qquad
 K(x,y)=k^2/(D(x)D(y)).
\]
Assume \(D\ne0\) along a finite family of closed straight segments of \(x=(t,i t v_0)\) from zero. Let \(p\) be a tangential frequency in a small complex cone about the positive ray of \(v_0\), with \(\rho=(p^2)^{1/2}\) near positive and \(\lambda=(\rho+p\cdot v_0)/2\). Write
\[
 B=t-l-i v_0\cdot(T-\eta),\qquad
 \phi=-\rho(t-l)-i p\cdot(T-\eta),\quad
 M=\exp(K B/(4\lambda)).
\]
On fixed complex neighborhoods of the segments and of \(y=0\), in such a cone with \(|p|\) large, there are holomorphic factors \(H(x,p),C(y,p)\) both \(1+O(|p|^{-1})\), a holomorphic symbol vector \(N=O(|p|^{-1})\) and a holomorphic error \(R=O(e^{-\gamma |p|})\) for some \(\gamma>0\), such that
\[
       e^\phi M/\rho=e^\phi H(x,p)C(y,p)/\rho
                         +\operatorname{div}_p(e^\phi N)+e^\phi R.  \tag{503.1}
\]
Thus the source factor is the same along all the segments. No reality of the transformed source coordinates or constant transformed potential is needed.

## proof

First there is an exact differential identity. In addition to \(B\) write
\(A=t-l+i v_0\cdot(T-\eta),\ Z=u_0\cdot(T-\eta)\). Put \(\xi=-p\cdot u_0\); then
\[
 p=(\lambda-\xi^2/(4\lambda))v_0-\xi u_0,\qquad
 \rho=\lambda+\xi^2/(4\lambda),\qquad
 F=\lambda^{-1}\exp(-\lambda A-B(\xi^2-K)/(4\lambda)+i\xi Z).
\]
One has
\[
 (\Delta_x+V)F={K\over D(x)}
 \left\{\partial_\lambda[(D_A-c^2 B)F]
      +\partial_\xi[(i D_Z+c^2(-i Z-B\xi/(2\lambda)))F]\right\}.       \tag{503.2}
\]
Here \(D_A,D_Z\) are derivatives at fixed source in these coordinates. To verify it write \(\psi\) for the exponent and \(m=B/(4\lambda)\). With \(K\) held fixed, the Laplacian divided by \(F\) gives \(-K\). The extra terms from varying \(K\) are
\[
 2m\nabla K\cdot\nabla_x^{\rm fixed}\psi+2\nabla m\cdot\nabla K+
 m\Delta K+m^2(\nabla K)^2 .
\]
Use \(\nabla K=-K\nabla D/D,\ \Delta K=2c^2 K/D,\ (\nabla K)^2=4c^2 K^2/D\) and
\(V-K=(K/D)(-\nabla D\cdot(x-y)+c^2(AB+Z^2))\).
In units of \(K/D\) the terms with derivatives of \(D\) become
\(D_A(\partial_\lambda\psi-1/\lambda)+iD_Z\partial_\xi\psi\).
The remaining terms are \(c^2(AB+Z^2+2m+4Km^2)\), exactly the remaining derivatives on the right. The change of frequencies has Jacobian up to orientation \(\rho/\lambda\); hence \((\Delta_x+V)(e^\phi M/\rho)\) is a frequency divergence, by change of variables for the divergence of a density.

We give the analytic reduction used for the factorization. For now work with formal symbols, series of homogeneous functions of \(p\) of degrees decreasing by integers and bounded above. Coefficients are holomorphic on the indicated neighborhoods and normalized angular cone. Equality modulo divergences means equality modulo sums of
\[
      D_j^p N_j=(\partial_{p_j}-i W_j)N_j,\qquad
      W=T-\eta-i(t-l)p/\rho .
\]
These operators commute. A unique representative independent of \(T\) is obtained by the following degree recursion. At the current degree write the coefficient as its value at \(W=0\) plus \(\sum W_j N'_j\), dividing by one coordinate at a time. Retain the value, and pass the correction \(-i\sum\partial_{p_j}N'_j\) to the next degree, with derivatives at fixed \(x,y\). Indeed \(W_j N'_j=iD_j^p N'_j-i\partial_{p_j}N'_j\). For uniqueness, suppose a series independent of \(T\) is a divergence. The top degree from the vector must evaluate to zero at \(W=0\); if its contraction with \(W\) vanishes identically then that top vector is \((W_2 f,-W_1 f)\) with holomorphic \(f\) by coordinate division. Subtract \(i(D_2^p f,-D_1^p f)\) from the vector without changing its divergence. This eliminates the top degree. Degree by degree this proves uniqueness. Call the representative \(\operatorname{red}\).

These operations preserve factorial coefficient bounds on smaller fixed neighborhoods. In detail, use \(W\) as the transverse coordinate on a polydisk of fixed radius, with \(y\) and \(p/\rho\) near their marked values. At each division the sup norm costs only a fixed multiple by the maximum principle on the coordinate disks. In taking at most \(m\) successive steps, shrink the angular and \(W\) domains through \(m\) equal margins totaling a fixed small margin. For degree \(-j\), the normalized cost of a frequency derivative at fixed \(T\) is \(O(1+j+m)\), by Cauchy, the derivative of \(\rho^{-j}\), and \(\partial_p W=O(1/|p|)\). Thus from coefficients bounded after normalization by \(C_1^{j+1}j!\) for \(0\le j\le m\), all contributions at order \(m\) are bounded by \(C_2^{m+1}m!\), since \(m^{m-j}j!\le e^m m!\). The divergence vector produced in the recursion obeys the same estimate. Products preserve such bounds by convolution. The formal expansion of \(M\) certainly satisfies them.

Let \(L=e^{-\phi}(\Delta_x+V)e^\phi\) acting on symbols. It commutes with each \(D_j^p\) by conjugation. On representatives \(A_0(t,y,p)\) independent of \(T\), the reduced equation is
\[
       (\partial_t^2-2\rho\partial_t)A_0+\operatorname{red}(V A_0)=0. \tag{503.3}
\]
A solution of given upper order is unique from its full formal series at \(t=0\): the only degree-raising term is \(-2\rho\partial_t\), so integrate successively along the segments. By (503.2), \(A_0=\operatorname{red}(M/\rho)\) solves (503.3).

Construct a formal \(H=\sum_{j\ge0}\rho^{-j} H_j\), with \(H_0=1\), \(H_j(0,T,p/\rho)=0\) for \(j>0\), by
\[
       2(\partial_t+i(p/\rho)\cdot\nabla_T)H_{j+1}
                              =(\Delta_x+V)H_j .
\]
These are straight integrations in \(t\) with \(T-i(p/\rho)t\) fixed. The coefficients are bounded by \(C^{j+1}j!\) on smaller fixed neighborhoods. Indeed take thin star-shaped tubes of the straight segments in the \(t\)-plane and a small polydisk in the fixed transverse coordinates, with \(D\) bounded away from zero. Up to step \(m\) use \(m\) equally spaced nested shrinkings and the weighted sup norm with factor \(e^{-m|t|}\). On a Cauchy disk of radius a small constant over \(m\) the weights are comparable. Differentiation twice costs \(O(m^2)\), and radial integration costs at most \(1/m\) by integrating \(e^{m(|s|-|t|)}\) along the segment to \(t\). Thus \(m\) steps cost at most \((C m)^m\). The tubes can be taken as unions of slightly thickened segments from zero, shrinking their thickness by fixed total margins. The estimates agree on overlaps by the same radial integration.

Now put \(C(y,p)=\rho A_0(0,y,p)\) formally. Its leading term is one. Since \(L H=0\), the reduction of \(H C/\rho\) solves (503.3), and at zero it is \(C/\rho\) since reduction uses no \(t\) derivatives and \(H(0)=1\). This proves equality of the two reductions, hence formal (503.1) with no remainder. The factorial bounds above apply to all formal factors and the divergence vector on smaller common domains.

For completeness realize each order-zero expansion \(\sum a_j\rho^{-j}\) by the holomorphic integral
\[
                    \int_0^{r_0}\rho e^{-\rho u}
                            \sum_{j\ge0}a_j\,u^j/j!\,du
\]
with \(r_0>0\) less than half a common convergence radius. For every truncation before order \(m\), its error is bounded by \(C^{m+1}m!|\rho|^{-m}\) on a cone with \(\Re\rho\gtrsim|\rho|\). Integrate the geometric Taylor error on the segment. For the polynomial terms beyond \(r_0\) when comparing with the integrals to infinity, bound \(u^j\le u^m r_0^{j-m}\) for \(j<m\). These estimates also apply on slightly larger angular neighborhoods and so to frequency derivatives by Cauchy on disks proportional to \(|p|\). For products use boundedness of one factor against the error of the other, then truncate the second to order \(m-j\) against each term of the first and sum using \(j!(m-j)!\le m!\). The convergent expansion of \(M\) has the same estimates. Hence the formal zero after removing \(e^\phi\) has size \(O(e^{-\gamma |p|})\) by taking \(m\) a sufficiently small fixed multiple of \(|p|\). This proves (503.1).

# Proposition 504. A common local frequency representation at ordinary contacts without any supporting-plane assumption

## statement

Use a smooth source point of one actual physical wall as origin. Write its coordinates as \(X=g(Y,Z)\) in the orthonormal frame \(n,v_0,u_0\), with \(n\) pointing into the fluid and \(g(0)=dg(0)=0\). Suppose there are finitely many nonzero \(b_i\) giving ordinary single contacts on the ruling
\[
         x_i^0=(b_i/2)(n+i v_0),\qquad
         \Re(1/b_i)>g_{ZZ}(0)/2 .                                  \tag{504.1}
\]
Here the characteristic circle meets the wall only at zero, and the fields are the actual signed layers of Proposition 256 on the indicated incident-side germs with their common square-root determination at each contact. The incident side means the locally clear side, entered by displacement of positive real normal component in the \(a=X+iY\) coordinate. The lifts at distinct contacts may be different.

There is **one** complex conformal change of target coordinates in which all these \(b_i\) move into \(\Re b>0\). Up to holomorphic nonzero scalar factors common to both entries at each contact, the transformed fields have, modulo analytic germs, the following representation for every nearby unit tangent \(v\), with perpendicular tangent \(u\) near \(u_0\):
\[
  -{1\over8\pi^2}\int_{\lambda\ge\lambda_0,\ |\xi|\le c_*\lambda}
   e^{-\lambda a-b\mu+i\xi z}H(x,p)\,\mathcal C_\pm(p)
                     {d\lambda\,d\xi\over\lambda},
 \quad \mu={\xi^2\over4\lambda},\quad p=(\lambda-\mu)v-\xi u.          \tag{504.2}
\]
Here \(x=(t,T)\) is the transformed target in normal and tangential coordinates, \(a=t+i v\cdot T,\ b=t-i v\cdot T,\ z=u\cdot T\). The same two spectra \(\mathcal C_\pm\) work for all these rotations and endpoints. The factor \(H\) is holomorphic, \(1+O(|p|^{-1})\) on fixed complex neighborhoods of the target segments and frequency cone. In a cone about \(v_0\) the spectra are holomorphic at large frequencies and satisfy for all \(m\)
\[
 |\mathcal C_\pm(p)|\le C_m (1+|p|)^{-m}
                 \exp(C|\Im p|^2/|\Re p|).                           \tag{504.3}
\]
The integral with \(a=ih,\ z\) real can also be replaced modulo analytic germs by its rectangular frequency sampling \((\lambda,\xi)=(\omega l,j)\), \(l\ge N,\ j\in\mathbb Z,\ 1\le\omega\le2\), with weight \(\omega\). One may treat \(x\) in the symbol \(H(x,p)\) as an independent nearby holomorphic parameter until after sampling.

## proof

Use
\[
 x={x^0-c(x^0)^2\over 1-2c\cdot x^0+c^2(x^0)^2},\qquad
 x^0={x+c x^2\over D(x)},\qquad c=\alpha n+i\beta v_0 .
\]
Choose \(c_-=\alpha-\beta\) with real part strictly between \(g_{ZZ}(0)/2\) and all the \(\Re(1/b_i)\). Choose its imaginary part avoiding the finitely many forbidden values for which \(c_- b_i\) is real, choosing the real part off any exceptional vertical lines as well. The transformed ruling values are \(b_i'=b_i/(1-c_-b_i)\) and \(\Re b_i'>0\). On the ruling \(D=1+c_- b\), which has no zero on the straight segments to these values since \(c_- b_i\) is nonreal.

For the transformed source \(y=(l,\eta)\), using the original wall coordinates \(Y,Z\), the degree-two expansion is
\[
 \Re(l+i v_0\cdot\eta)
      = g(Y,Z)-\Re(\alpha+\beta)Y^2-\Re(c_-)Z^2
                              +O((|Y|+|Z|)^3).
\]
Consequently \(\Re(\alpha+\beta)\) sufficiently large gives strict negative quadratic upper control, including when \(g_{YZ}\ne0\). The first derivative of the transformation at the origin is the identity. Thus on a fixed small patch, for **every** \(v\) in a small tangent arc,
\[
       \Re(l+i v\cdot\eta)\le-c_1(Y^2+Z^2),
       \qquad |\Im\eta|\le C(Y^2+Z^2).                              \tag{504.4}
\]
This is the extra degree of freedom absent in the real inversion test of native 74-LocF.

Near each target separate the source by a smooth cutoff \(\chi\) equal to one near zero, supported inside that patch. The rest is holomorphic by the single-contact assumption on the given determination. The squared distance before transformation is
\((x-y)^2/(D(x)D(y))\), by substitution. Multiply the field by \(D(x)^{-1/2}\), using a local choice. The singular parts of the two layers are therefore the cosine kernels
\[
       {\cos\sqrt{K(x,y)(x-y)^2}\over4\pi\sqrt{(x-y)^2}}
\]
against the respective original densities \(\chi q_\pm\sqrt{D(y)}\,dS_{y^0}\), up to a single common sign at that endpoint, removed by a constant multiplier of the field. Use \(\sqrt{D(0)}=1\) on the source patch. The sine terms are analytic across zero squared distance. To verify the determination locally use the Gaussian branch in Proposition 265. With \(B=b-b(y)\), one has \(\Re B\) bounded below and
\[
 \Re\left(a-a(y)+(z-z(y))^2/B\right)
        \ge \Re a+c_2(Y^2+Z^2)+c_3(z-\Re z(y))^2
\]
for real \(z\), by (504.4), absorbing a multiple of \(|\Im z(y)|^2\) on the small patch. Thus for \(\Re a>0\) the branch is regular and agrees up to the stated common sign on the connected patch. The inverse transform maps this open side to the original clear side locally: \(Q=(x-y)^2/(D(x)D(y))\) cannot vanish there, and at the ruling \(d a^0/d a=1\) at \(z=0\) since \(a^0=(a+c_- x^2)/D(x)\) in the central frame. For rotated frames the same formula uses \(c\cdot(n+i v)\) instead. All choices persist on sufficiently small rotation and endpoint neighborhoods.

Use first the fixed frame \(v_0\). The Gaussian computation of Proposition 265 applies with \(k^2\) replaced pointwise by \(K(x,y)\); the entire remainder series there is normally convergent for bounded complex \(K\). This gives \(F\) of Proposition 503. The part \(|\xi|\ge c_*\lambda\) is analytic through the center for any fixed small \(c_*>0\), by the real Gaussian in \(\xi\) and (504.4): a term \(C|\xi|(Y^2+Z^2)\) can be absorbed by a fraction of \(\xi^2/\lambda\) and the negative source quadratic after shrinking the patch. In the remaining cone apply (503.1). The frequency divergence gives only analytic terms. Indeed for \(\Re a>0,\ z\) real in the central chart the upper truncation vanishes in the limit by exponential decay, and the lower and side faces are compact or have strict exponential damping uniformly on a complex neighborhood of the central contact. This also treats the exponential error by shrinking that neighborhood. The calculation is first made on the clear side and passed to its limit. Integration against the source now gives
\[
 \mathcal C_\pm(p)=
    \int_\Gamma\chi q_\pm\sqrt{D(y)}\, C(y,p)
                  \exp(\rho l+i p\cdot\eta)\,dS_{y^0}.
\]
For real \(p\) in the cone the exponent has real part at most \(-c_1 |p|(Y^2+Z^2)\) and its derivative along the real direction \(p/|p|\) in source coordinates has modulus at least \(|p|/2\). For complex perturbations of small relative size the latter remains comparable, and the former is at most
\(-c_4|\Re p|(Y^2+Z^2)+C|\Im p|^2/|\Re p|\)
by completing the square. All fixed source derivatives of the amplitude are bounded uniformly and derivatives of the exponent cost \(O_j(|p|)\). Repeated integration by parts proves (504.3).

Returning from \(p\) to \(\lambda,\xi\) using the rotated real frame gives (504.2), with the same symbol and spectra. Discarding or adding narrow outer cone strips and bounded frequencies in this change is analytic by the strict damping at their positive angular distance from the new central ray. One can first change variables at a common interior point displaced a fixed small amount into the clear side, and then use the convergent representation on the rotated side. Both formulas continue the same local germ. All involved complex target neighborhoods, including those for the analytic remainders, may be chosen uniform on a smaller closed arc.

For sampling, freeze the \(x\)-argument of \(H\) independently near the target, keeping \(b\) in a small complex neighborhood of the specified endpoint. In the frequency cone the remaining symbol with \(e^{-b\mu}\) has the estimates of Proposition 265, now with \(k^2=0\) in \(\mu\). On complex shifts of size at most \(\eta_0\lambda\) the bound is
\[
 C_m(1+\lambda)^{-m}
          \exp(C\eta_0^2\lambda-c_5\xi^2/\lambda)
\]
by (504.3), taking the cone smaller inside the domain of the factors. Smooth the lower cutoff and use a smooth angular cutoff equal to one on a slightly smaller cone, supported strictly inside the available one. The changes cost analytic terms for the inverse integral and for its sampled series. The full smoothed symbol is Schwartz. Its inverse Fourier integral is analytic away from the real origin with the uniform inverse fourth-power decay on small complex neighborhoods used for periodization in Proposition 265. For precision, integrate by parts first for the fixed polynomial weight \((1+h^2+z^2)^2\). The transition strips of the cutoffs are compact or exponentially decreasing, hence after these derivatives their inverse integrals converge on a complex strip. On the remaining sharp inner cone deform by the imaginary vector \(-i\eta_0\lambda(h,-z)/|(h,z)|\) for real center \(|(h,z)|\ge r_0>0\). The sides swept by this deformation still have strict exponential damping for sufficiently small \(\eta_0\), the bottom is compact and the real-center phase is nonincreasing there. On the displaced cone the gain \(-\eta_0\lambda r_0\) dominates the quadratic cost; on the moving upper truncation the displayed estimate for every intermediate displacement and arbitrarily large \(m\) gives vanishing at the real centers. Thus the weighted inverse integral is uniformly analytic there. Dividing by the weight and periodizing as in Proposition 265 proves the sampling assertion. These arguments and the fixed parameter Cauchy estimates are uniform on smaller neighborhoods. Substitution of the actual \(x\) preserves the local analytic remainders.

# Proposition 505. Two independent ordinary returns remove every ordinary single contact on the same oriented ruling

## statement

At any smooth point of the true physical reference use the coordinates of Proposition 504. Suppose two distinct ordinary single contacts there, at \(b_1,b_2\) satisfying (504.1), carry simple common root graphs of the two true fields arriving from the open side, as in Proposition 268. Require
\[
           \det(\partial_b Y(b_1),\partial_b Y(b_2))\ne0,
                 \qquad Y=(U^+,U^-)
\]
for their limiting ruling derivatives. Then the arriving fields extend holomorphically at both points. They also extend at **any other** ordinary single contact on the same oriented ruling satisfying (504.1), on either available common signed determination there. No condition on that third contact being a root is needed.

In particular the removal conclusion of Proposition 268 for almost every parameter carrying two simple returns, under its noncharacteristic hypothesis, now holds at arbitrary smooth physical source points for these ordinary single contacts. We require no supporting plane, no sign of the curvature transverse to the circle, and no connectedness of the clear part of the ruling between the contacts.

## proof

Apply Proposition 504 to the two endpoints, including any specified third one in its finite list. Use different analytic nonvanishing scalar factors at the endpoints as supplied there. Each derivative column at a common zero is changed only by a nonzero scalar, including the change of parameter along the ruling. Make a fixed constant change of the two field components so the first has nonzero ruling derivative at both marked points. Let \(\gamma_i\) be disjoint small circles about their transformed values, inside the right half-plane. The first component has one simple zero inside each and is bounded away from zero on each. For \(a=ih,\ z\) real small and all sufficiently close tangent directions \(v\),
\[
              \int_{\gamma_i} Y_2/Y_1\,db=0                         \tag{505.1}
\]
where \(Y\) now denotes the changed pair in its corresponding chart. Indeed on a slightly inward parameter patch \(\Re a>0\) in the clear side, the root graphs are parametrized by \(a,z\). The physical face has differential \(d\Re a\) up to positive scale, so the open-side graph is locally connected at the limiting point as in Proposition 267. Its common identity persists for nearby frames, first on an interior open box and then by continuity and analytic identity across the connected smaller parameter patch with real \(z\) and \(\Re a>0\). The first-component root stays simple by shrinking. Taking the smooth limit proves (505.1). There is no assumption that a trace on one determination remains zero on the other.

Here are the details of applying the nonlinear estimate of Propositions 266–267 to (504.2). Use \(a=ih\) and the same periodic variables as there, \(Z_1=e^{-i\omega h}-1,\ Z_2=e^{iz}-1\). The sampled tail starting at index \(N\) now also contains the symbol \(H(x,p)\). It is a uniformly bounded holomorphic function of the **independent** target on a smaller fixed neighborhood, so upon substitution it has a Taylor series in \(Z_1,Z_2\) with coefficients bounded by \(K D_0^s\) for degree \(s\), holomorphic in the same smaller frequency cone. The constant coefficient is \(1+O(|p|^{-1})\). By Proposition 504 the spectrum times any such coefficient divided by \(K D_0^s\) satisfies (504.3) with uniform constants, and obeys the same real-frequency bootstrap bound as the spectrum. Every frequency rectangle in Proposition 266 lies within this cone whenever it needs complex interpolation, by taking the sampling cone and rotation interval strictly smaller. The estimate there uses only the real bootstrap bound and the complex bound with rapid prefactor, and the Gaussian \(e^{-\Re b\,\xi^2/(4\lambda)}\). Its proof therefore holds with these factors, with \(k^2=0\) in the frequency substitution and with the bootstrap required only on the larger cone. In particular the physical \(k\) is unchanged.

For clarity, write \(Y=J+\mathcal T\), where \(\mathcal T\) is the sampled vector tail with the substituted symbol, and \(J\) is holomorphic on a neighborhood of the real patch. The absolute tail tends to zero uniformly there for real \(h,z\) by rapid decay. On the circles expand the ratio in (505.1) as in (2) of Proposition 267, now with \(J\) as analytic part. Its Taylor multipliers of degree \(s\) against \(j\) tails are bounded by \(K_1^{j+1}D_N^s\); \(K_1\) is independent of large \(N\), since the denominators stay separated on the real patch and one may shrink the complex neighborhood for each \(N\). Taylor expand also the \(j\) copies of the symbol. For total degree \(s\) all resulting coefficient products, after removing the normalized frequency factors just described, cost at most \(K_2^{j+1}(D'_N)^s\), including the number of allocations by the binomial bound. This estimate also follows by taking Cauchy bounds with the \(j\) frequency arguments fixed independently.

Use the cutoff and truncation proof of Proposition 267 at frequency \((L,0)\). On the localized patch the cost of truncating the total Taylor degree beyond \(S\) is geometrically small by shrinking the real box, since the absolute sums of the unmultiplied tails are small. Off the box the periodic tails with each normalized symbol coefficient are uniformly analytic by the sampling proof in Proposition 504 applied to those coefficients. Hence the error of removing the cutoff on the finite Taylor products is exponentially small for \(j,s\le\kappa L\), with \(\kappa\) sufficiently small after the cutoff derivative constants are fixed. In particular this step does not assume the substituted \(H\) is globally periodic.

Take the saturated bootstrap weight of Proposition 266 supported in the rotation interval, with a nonnegative homogeneous angular function positive about \(v_0\). With the same notation \(A,\beta\) there, the sum at \(j\ge2\) or \(j=1,s\ge1\) is bounded by
\[
 C_0(A^2+A\beta D'_N)(1+L)^{-d_0-1}W(\omega L v)^{-1}
\]
apart from the exponentially small errors. The constant is independent of the saturation radius and of large \(N\). In the linear degree-zero term at \(P=\omega L\) the vector is **the same** \(\mathcal C(Pv)\) in the changed component basis, multiplied up to \(-\omega/(8\pi^2P)\) by the two rows
\[
 {1\over2\pi i}\int_{\gamma_i}
 H(x(0,b,0),Pv)
     \left(-{J_2(0,b,0)\over J_1(0,b,0)^2},
                     {1\over J_1(0,b,0)}\right)db .
\]
These rows tend at the original frame to the two independent residue rows of Proposition 267 as \(N,P\to\infty\). Indeed the symbol tends to one and the subtracted tails tend to zero. Their inverse stays uniformly bounded in the smaller frame interval.

Thus precisely the bootstrap improvement in Proposition 267 holds: first take \(A\) small, then \(N\) large for unweighted rapid decrease, then \(\beta N\le1\) with \(\beta D'_N\) small, then the cutoff and small truncation proportion, and finally the positive exponent in \(W\) small enough for all finite frequencies and the localization errors. All large \(P\) occur as \(\omega L\). The assumed weighted bound with constant \(A\) improves to \(A/2\); continuity at each finite saturation radius followed by increasing that radius gives exponential decay of both spectra on a smaller arc. On this arc the representation in Proposition 504 extends through \(a=z=0\). Outside the arc in the remaining integration cone one has \(|\xi|\ge c\lambda\) at the original frame and exponential damping from the strictly positive real part of \(b\). Thus the integral extends at all the selected endpoints. Invert the holomorphic coordinate and scalar changes. This proves the assertion, including the third endpoint, and the almost-everywhere version follows from the independence assertion of Proposition 268.

The argument needs two independent equations on the **same** direction of the same anchor. An ordinary contact on each of two distinct real source walls or a continuum with only one return per anchor and direction has not supplied these equations.
