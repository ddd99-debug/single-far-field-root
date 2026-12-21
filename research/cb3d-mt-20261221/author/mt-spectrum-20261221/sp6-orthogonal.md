# Orthogonal circular crossing forces the entire rotational meridian jet to be parabolic

This consequence of the true complex plane and the full-circle exterior connection uses the parabolic meridian expansion of **../mt-edge-20261221/edge-orders.md**. Its formulas (C5)–(C8) apply to general smooth coefficient functions. We derive below the constant-coefficient specialization needed here and use it simultaneously in every integer azimuthal mode.

## 1. Scope and conclusion

Let \(A\) be a legal three-dimensional smooth material, with connected true exterior \(G\), and \(U\) its actual sound-soft total at \(K>0\) under the specified unit plane with direction parallel to the mirror \(M:x\mapsto-x\). Use \((x,\rho,y)\) around the \(x\)-axis, allowing translation of the transverse origin. Suppose a complete circle \(x=0,\rho=b>0\) has a rotational wall patch of \(A\), with its mirror meeting it orthogonally. Orient the \(x\)-axis if needed so the local wall has the form
\[
       1+u=\sqrt{(|X|-x)/b},\qquad 1+v=\sqrt{(|X|+x)/b},
       \qquad u=h(v),\quad h(0)=h'(0)=0 .                       \tag{O1}
\]
The Euclidean norm uses the translated origin. Assume a meridian fluid neighborhood on the true side of this wall is in the unbounded component \(\mathcal G_\infty\) of the full-circle meridian exterior defined in **sp6-tworoots.md**. A free mirror annulus \(\rho>b,\ x=0\) with the outer fluid orientation suffices. Assume the entire true complex fluid-side jet at the seam is mirror even. In particular this last hypothesis holds under a mirror far-field match if the entire transverse seam is exposed to the unbounded common exterior: on that open wedge the actual total and its reflected evaluation agree by incident symmetry and Rellich, and smooth one-sided derivatives extend to the seam. The geometric hypotheses do not impose global rotational symmetry of \(A\).

Then \(h\) is flat at zero. If the meridian wall is real analytic there, it is exactly the parabolic patch \(u=0\) near the seam. In the analytic case the match is therefore impossible whenever the companion surface \(v=0\) has an exposed local open patch in the actual exterior whose connected surface component there is unbounded. This includes the unit-plane radial setup \(A=\{r\omega:0\le r<b\exp[\kappa \omega_x+\omega_x^2 H(\omega)]\}\), \(\kappa=1,\ \|H\|_\infty<1\), if the specified wall patch is rotational and real analytic. Smooth finite deviations from the parabolic Taylor series are all excluded under the preceding full-circle and even-jet hypotheses.

## 2. Two distinct leading orders in every angular mode

Use the Fourier coefficient \(U_j\) of the true total on \(\mathcal G_\infty\), for any integer \(j\), including zero. Its real and imaginary parts are independent on the true meridian collar. Indeed the proof of §1 of **sp6-tworoots.md** needs no analytic continuation through the wall for that assertion. A phase making \(U_j\) real there would make its incident coefficient \(c_j J_{|j|}(K\rho)\) real in that phase by the limit at fixed radius and \(x\to+\infty\). Its real outgoing scattered coefficient times \(\cos(jy)\) then vanishes by flux and Rellich. This would force \(J_{|j|}(K\rho)=0\) along the wall, where \(\rho=b(1+h(v))(1+v)\) ranges over an interval. The contradiction also shows the coefficient is nonzero.

Every nontrivial real linear combination of those two parts has finite meridian vanishing order at the seam. Multiply it by \(\cos(jy)\) to obtain a true local real Helmholtz solution in the rotational collar with zero trace on its smooth wall. If its meridian jet were flat, its full spatial jet at azimuth zero would be flat. The boundary finite-order lemma in **../mt-edge-20261221/edge-orders.md** §1 applies to this local solution: the harmonic lift \(e^{Ks}\) in an extra real coordinate \(s\), smooth boundary normal coordinates and odd reflection with reflected metric coefficients give a uniformly elliptic divergence equation with Lipschitz matrix. The local frequency bound in that proof forces a power lower bound on the mass of a nonzero solution, precluding a flat jet. Local nontriviality here follows from independence and meridian analytic continuation in the genuine fluid. No global boundary data for the lifted solution are used.

Put \(D=1/4-j^2,\ \lambda=(Kb)^2>0\). For each such real meridian solution multiply by \(\sqrt{\rho/b}\), preserving the even jet under \(u,v\) interchange. The resulting scalar jets \(W\) satisfy
\[
   (\partial_u^2+\partial_v^2+V(u)+V(v))W=0,\qquad
   V(w)=\lambda(1+w)^2+D(1+w)^{-2},\qquad W(h(v),v)=0.           \tag{O2}
\]
This follows from (A5), since the change in (O1) gives \(x/b=((1+v)^2-(1+u)^2)/2,\ \rho/b=(1+u)(1+v)\), with both meridian metric factors squared equal to \(b^2((1+u)^2+(1+v)^2)\). All equations below are finite Taylor computations, so smooth wall regularity suffices.

The leading term of degree \(m\) is harmonic, symmetric in \(u,v\), zero on both axes. Thus \(m=2\bmod4\), and after multiplication by a nonzero scalar its polynomial is \(\Im(v+i u)^m/m\). The leading space is one-dimensional. If the two real parts start in the same degree, subtract a multiple to cancel that polynomial; the remaining combination is nonzero and has a higher finite first degree. Hence for each **fixed** \(D=1/4-j^2\) there are at least two distinct positive \(m\)'s of this type satisfying every ensuing leading-order test. In particular the two-order requirement also holds for the zeroth angular mode.

## 3. Reduction to a scalar polynomial of degree at most two

For the calculations put
\[
          X_0=\lambda+D,\qquad Y=2(\lambda-D),\qquad Z=-4D .
\]
To check the formal reduction, take \(T_l(w)\) with the two initial data at zero of \(w^l\) solving
\[
          T_l''+V T_l=l(l-1)T_{l-2},
\]
with zero right side for \(l=0,1\). The map \(w^l\mapsto T_l\) is triangular with unit diagonal and intertwines \(\partial_w^2\) with \(\partial_w^2+V\). Thus every formal jet of (O2) comes from a symmetric harmonic series by this map in each variable. For \(t_{l,h}=[w^{l+h}]T_l\), coefficient comparison gives
\[
 (l+h)(l+h-1)t_{l,h}
       =l(l-1)t_{l-2,h}-\sum_{i=0}^{h-2}[w^i]V\,t_{l,h-2-i}.
\]
In the sum \([w^i]V\) means the scalar coefficient of \(V\). Starting with \(t_{l,0}=1,\ t_{l,1}=0\), the entries needed here are
\[
 \begin{split}
 t_{l,2}&=-X_0/(2(l+1))\quad(l\text{ even}),\qquad
             -X_0/(2(l+2))\quad(l\text{ odd}),\\
 t_{l,3}&=-Y/(4(l+2)),\qquad
 t_{l,5}=[X_0Y-(l+3)Z]/[8(l+2)(l+4)]
                                               \quad(l\text{ odd}). \tag{O3}
 \end{split}
\]
The last line is only used at odd \(l\); substitution in the recurrence verifies the entries by induction in \(l\). In degrees \(l\not\equiv2\bmod4\) denote the trace coefficient of the underlying symmetric harmonic on \(u=0\) by \(B_l\). Its \(u^i v^{l-i}\) coefficient is
\[
                   B_l\binom li
                        \frac{\cos((2i-l)\pi/4)}{\cos(l\pi/4)} .
\]
At degrees \(l\equiv2\bmod4\) the free harmonic has zero trace and is divisible by \(u\); the triangular map preserves zero trace. When the wall starts at order \(k\ge2\), substitution of \(h\) for \(u\) in any monomial divisible by \(u\) adds at least \(k-1\) in degree. This controls which subsequent free harmonics can enter.

Suppose \(h\) has a first nonzero Taylor coefficient of degree \(k\). We give the resulting tests in all four congruence classes.

### 3.1. First degree \(4l+1\), \(l\ge1\)

In degree \(m+4l\) the leading normalized linear term in \(u\) produces the first coefficient of \(h\). No earlier forced trace occurs and a new free harmonic of this degree has zero trace. Thus that coefficient must be zero, a contradiction.

### 3.2. First degree \(4l-2\) or \(4l-1\), \(l\ge1\)

Write
\[
       h=L v^{4l-2}+R v^{4l-1}+E v^{4l}+H v^{4l+1}
                                      +O(v^{4l+2}),
\]
so at least one of \(L,R\) is nonzero. Let \(a=m+1,\ c=m+4l-1,\ d=c-a,\ \iota=\mathbf 1_{\{l=1\}}\). The shifted trace at degree \(m+4l\) after eliminating the earlier free traces requires
\[
   [H+\iota(-2LE-3L^2R+2L^4)]\,ac
      -\frac d2\left[(R-2\iota L^2)(\lambda+D)+L(\lambda-D)\right]=0.
                                                                    \tag{O4}
\]
For \(l\ge2\), the forced traces that feed this row are exactly the earlier terms with coefficients \(-L,-R\) at degrees \(m+4l-3,m+4l-2\). Use (O3) and \(hT_{m-1}\) from the leading term. The next forced trace has no first correction, and two substitutions cost more than \(4l\). No later resonant harmonic can feed this row. For \(l=1\) the three intervening traces by ascending degree are
\[
  -L,\quad -R-(m+1)L^2,\quad
 -E-(m+1)LR-\tfrac{m^2+3m-1}3 L^3
                       +LX_0/(2a)-LX_0/(2c).
\]
For a direct check the leading contribution to the target coefficient is
\(H-RX_0/(2a)-LY/(4a)-(m-1)(m-2)L^2R/2\).
The three displayed traces multiply, respectively,
\[
 \begin{split}
 &-Y/(4c)-(m+1)E+LX_0/2-m(m+1)LR+m(m^2-1)L^3/6,\\
 &-X_0/(2c)-(m+2)(m+1)L^2/2,\qquad (m+3)L .
 \end{split}
\]
These entries follow from the symmetric harmonic coefficients above through \(u^3\) and (O3). Adding and multiplying by \(ac\) yields (O4).

Since \(ac=(m+2l)^2-(2l-1)^2\), the two distinct \(m\)'s required for each \(j\) force both the linear coefficient and constant term in (O4) to vanish for every \(D=1/4-j^2\). Equating the constant and \(D\) terms in the bracket, using \(\lambda>0\), gives \(L=0\) and \(R=0\), impossible.

### 3.3. First degree \(4l\), \(l\ge1\)

In degree \(m+4l\) the coefficient at \(v^{4l+1}\) of \(h\) must vanish. Indeed the first forced trace at \(m+4l-1\) has no first-order correction, and two substitutions cost more than \(4l\). Thus put
\[
       h=P v^{4l}+L v^{4l+2}+R v^{4l+3}
                    +E v^{4l+4}+H v^{4l+5}+O(v^{4l+6}),\qquad P\ne0 .
\]
Use \(N=m+4l+4,\ a=m+1,\ c=N-1,\ d=c-a=4l+2,\ \iota=\mathbf 1_{\{l=1\}}\), and write
\[
     X=(m+2l+2)^2,\qquad
     A_0=ac=X-d^2/4,\qquad C_0=(a+2)(c-2)=X-(d-4)^2/4 .
\]
The equation in degree \(N\) is
\[
 \begin{split}
 \mathscr B(X,D):={}& (H+2\iota PL)A_0C_0\\
   &-\tfrac d2 C_0\left[(R+4\iota P^2)(\lambda+D)+L(\lambda-D)\right]\\
   &+\tfrac P8(d-2)
            \left[2(d-4)(\lambda^2-D^2)+4(A_0+d)D\right]=0 .   \tag{O5}
 \end{split}
\]
Here is the calculation, including the low-order substitution terms. The following three forced traces can feed degree \(N\), in respective degrees \(N-5,N-3,N-2\):
\[
 \begin{split}
 B&=-P,\\
 C&=-L+P X_0/(2a)-P X_0/[2(c-2)],\\
 D_*&=-R+P Y/(4a)-P Y/[4(c-2)]-\iota(m+3)PB .
 \end{split}
\]
The free harmonic of degree \(m+4\) can first contribute at \(N-1\); its next term gives nothing because the wall coefficient of degree \(4l+1\) and every \(t_{l',1}\) vanish. A forced trace in degree \(N-1\) has no first correction either. The leading harmonic at degree \(N\) contributes
\[
       H+P\,t_{m-1,5}+L\,t_{m-1,3}+R\,t_{m-1,2}.
\]
Its cubic and higher \(u\)-powers cost at least \(3(4l-1)>4l+4\). The three earlier forced traces contribute
\[
 B\left[t_{N-5,5}+\iota((m+3)L-P X_0/2)\right]
 +C\left[t_{N-3,3}-\iota(m+5)P\right]+D_*t_{N-2,2}.
\]
Indeed a second wall substitution can enter only at \(l=1\); the relevant first \(u\)-coefficients have opposite signs for \(N-5=m+3\) and \(N-3=m+5\) in that case. These are all terms by the degree count. Insert (O3) and multiply by \(A_0 C_0\). The two identities
\[
 \begin{split}
 c(c-2)+a(a+2)-2(a+2)(c-2)&=(d-2)(d-4),\\
 -(a+1)c(c-2)+(c-1)a(a+2)&=-(d-2)(ac+d)
 \end{split}
\]
give the last line of (O5), and the remaining terms give its first two lines. This is the scalar form of (C8) in the cited meridian calculation.

The polynomial \(\mathscr B(X,D)\) has total degree at most two and
\[
                    [D^2]\mathscr B=-P(d-2)(d-4)/4\ne0 .         \tag{O6}
\]
We show that it cannot have the two orders required for every integer \(j\). If the \(X^2\) coefficient vanishes, the remaining polynomial is at most linear in \(X\); two distinct roots for every \(j\) force the coefficients in \(X\) to vanish identically as polynomials in \(D\), contradicting (O6).

If the \(X^2\) coefficient is nonzero, let \(Y_1(j)<Y_2(j)\) be the two positive integers \(m+2l+2\) obtained for each \(j\ge0\), so their squares are the two roots. The sum and product of the squares are a polynomial of degree at most one and a polynomial of degree exactly two in \(j^2\), respectively, by (O6) and the quadratic formula. For large positive \(j\), the product thus grows as a positive constant times \(j^4\), while the positive sum is \(O(j^2)\). Both squares are bounded above and below by positive multiples of \(j^2\). The discriminant is a nonzero polynomial of degree at most two in \(j^2\), positive at all these integers. Its square root on that half-line has an expansion \(d_2 j^2+d_1 j+O(1)\) by factoring its highest power of \(j\) (including the constant discriminant case). The quadratic formula and the positive lower bound now give
\[
                     Y_i(j)=a_i j+b_i+O(1/j),\qquad a_i>0 .
\]
Their consecutive differences are integers tending to \(a_i\). Each difference is therefore eventually constant, so \(a_i,b_i\) are integers and \(Y_i(j)=a_i j+b_i\) exactly for all sufficiently large \(j\).

The polynomial in \(X,j\) must equal its nonzero leading coefficient times
\[
                 (X-(a_1 j+b_1)^2)(X-(a_2 j+b_2)^2)
\]
identically, by agreement at infinitely many \(j\). It is even in \(j\). Hence negating \(j\) permutes the two monic linear factors in \(X\) over the polynomial ring, by uniqueness of factorization. If both are fixed then \(b_1=b_2=0\). If interchanged then \(b_1^2=b_2^2\). In both cases at \(j=0\) there is just one distinct \(X\)-root, contradicting the two orders required for the zero mode. This excludes the last possible finite order of departure from the parabola.

## 4. Exact parabolic patches and the outside test

The preceding proof gives flatness in (O1) for a smooth rotational patch. If \(h\) is analytic, it is zero near zero. The actual total then continues analytically across the local analytic Dirichlet patch, and its even mirror jets imply equality with its mirror in a neighborhood by analytic Taylor expansion. It consequently vanishes on the local piece of the companion paraboloid \(v=0\) on the physical side. The trace on this analytic surface is real analytic wherever the field is in the true exterior. Thus it vanishes on that connected surface component. If this component is unbounded, the outgoing \(O(1/|X|)\) decay contradicts the unit modulus of the pure plane along points going to infinity.

In particular take the radial class of §1 with \(\kappa=1\), so that for directions with \(\omega_x<0\) its radial function is strictly below \(b\). Indeed \(\omega_x+\omega_x^2H(\omega)<0\) by the strict bound on \(H\). In these coordinates the wall has tangent \(u=0\) and fluid toward \(u>0\). The companion surface is
\[
                 x=(b^2-\rho^2)/(2b),\qquad
                 |X|=(b^2+\rho^2)/(2b).
\]
For \(\rho>b\) one has \(x<0,\ |X|>b\), so the whole outward part belongs to the true exterior. The free annulus and exposure are immediate from the radial graph and its mirror. Therefore no such material with an analytic rotational collar can have the mirror far-field equality. The smooth collar conclusion without analyticity is only flatness; this argument does not turn an arbitrary smooth flat perturbation into a zero analytic function.

## 5. Scope comparison and a three-circle family passing the first angular test

The single-circle radial example at the end of §4 is a calibration of the argument. In that geometry the rotation propagation and nonaxial outer-envelope argument of **../ht-20261220/one-patch.md** §§1–2 also apply after replacing the half-turn by the mirror on the two connected exposed faces. The proof above instead only needs the indicated rotational collar and a path of complete exterior circles. Other exposed components may have no such symmetry. Here is a family illustrating these differences and the need for the two real meridian solutions in a fixed mode.

Use a radial graph with \(\omega=X/|X|\), \(s=\omega_x\), \(s_*=\sqrt3/2\), and the same scale \(b>0\) and wave number \(K\). Fix a constant \(\delta_0>0\) and set
\[
  L=\delta_0/(1+\lambda),\qquad R=L+2L^2,\qquad
  H=3L^2 R-2L^4+2\lambda L/15,\qquad \lambda=(Kb)^2 .
\]
First prescribe the local meridian in (O1) by \(u=h_*(v)=Lv^2+Rv^3+Hv^5\). The corresponding log radius relative to \(b\), as an analytic function \(\gamma(s)\) near zero, is found by eliminating \(v\) from
\[
     s=\frac{(1+v)^2-(1+h_*)^2}{(1+v)^2+(1+h_*)^2},\qquad
     \gamma=\log\frac{(1+v)^2+(1+h_*)^2}{2}.
\]
Here \(ds/dv=1\) and \(d\gamma/ds=1\) at zero. Write \(\gamma_i=[s^i]\gamma\). Set
\[
   E(s)=\gamma_2s^2+\gamma_4s^4+e_6 s^6,\qquad
   O(s)=s(1-s^2/s_*^2)\exp P(s^2).
\]
In this display \(E\) is polynomial and \(O\) is the specified odd analytic function of a polynomial \(P\). Choose \(e_6\) by \(E'(s_*)=0\). Take a polynomial \(P(t)\) of degree at most three with \(P(s_*^2)=0\) whose series through \(t^2\) at zero agrees with
\[
             \log\frac{1+\gamma_3 t+\gamma_5 t^2}{1-t/s_*^2}.
\]
The coefficient of \(t^3\) is uniquely determined since \(s_*\ne0\). This yields the required local log-radius jet through degree five.

Define \(\chi(z)=0\) for \(z\le0\), \(\chi(z)=\exp(-(\log z)^2)\) for \(z>0\). This function is smooth and flat at zero, by differentiation and the Gaussian bound in \(\log z\). For any fixed \(\delta_1>0\) use the radius
\[
      b\exp\big[E(s)+O(s)+\delta_1(2+\omega_y)\chi(s^2-s_*^2)\big].
                                                                    \tag{O7}
\]
This is a positive smooth graph on the unit sphere, hence gives a legal body (a smooth embedded radial sphere with connected bounded inside and connected exterior). The mirror replaces \(s\) by \(-s\) only. The log-radius difference is \(2O(s)\) and vanishes exactly at the three circles \(s=0,\pm s_*\), with nonzero derivatives there. At the two outer circles \(O'(\pm s_*)=-2\), and \(E'\) and all derivatives of the cap perturbation at first order vanish there. At the center circle \(O'(0)=1\). At each of the three circles the tangential gradients on the unit sphere of the two log radii are opposite vectors of length one, since \(|\nabla_{S^2}s|=\sqrt{1-s^2}\). The normals proportional to \(\omega-\nabla_{S^2}\log(\text{radius})\) therefore meet orthogonally. The common exterior, outside the larger of two radial graphs, is connected and exposes each seam. There is a positive volume difference. The free mirror annulus reaches the center seam.

The center collar is rotational, but the two exposed open faces of a single body occur in separate components: the order is determined by \(\operatorname{sign} O(s)\), positive on the belt \(0<s<s_*\) and the cap \(s<-s_*\). On the caps in the pair, the outer envelope is not rotational about the \(x\)-axis because of \(\omega_y\). Thus propagation of rotational tangency on the central exposed component alone does not give that axis of symmetry on the entire outer envelope. The new cap displacement is flat at its rim and need not satisfy a quasianalytic endpoint bound. Moreover at fixed \(K,\delta_0,\delta_1\) and \(b\to\infty\), every component of either material difference contains balls of radii tending to infinity. Indeed the coefficients \(\gamma_i\) through degree five are bounded as \(b\) grows, by the displayed analytic elimination at derivative one with \(L,R,H\) bounded. Hence the coefficients of \(E,P\) are bounded. On a fixed small angular patch inside each strict sign region, the relative radial gap divided by \(b\) is uniformly bounded below, with both radii divided by \(b\) bounded above, away from zero, and uniformly Lipschitz. The midpoint of a radial gap on a smaller patch therefore has a ball of fixed positive scaled radius inside that component. Each sign region is connected and the radial gaps are intervals, giving all components. This avoids a uniformly small-room premise.

On the central collar the jet in (O1) is exactly the prescribed one through degree five, by the invertible change of parameters above. For \(l=1\) the left side of (O4) reduces to
\[
                      2\lambda L\big((m+1)(m+3)/15-1\big).
\]
At \(m=2\) it vanishes identically in \(D\), permitting arbitrary angular coefficients in that first test, including two real phases with unrelated angular functions. It has no other positive root. Thus neither the first angular test at \(m=2\) alone nor a finite-support deduction from that row suffices. Two independent real solutions in the *same* Fourier mode are incompatible with the example, and §3.2 excludes a mirror far-field match for every member of (O7). The example is a family of excluded geometries, not a construction of a prescribed true pressure on them.

### A variation with no rotational difference chamber

The central difference chamber in (O7) by itself is rotational. This gives a separate exclusion of (O7): a Dirichlet eigenfunction in that chamber has only finitely many azimuthal modes, since in mode \(j\) the angular energy alone is at least \(j^2/\sup \rho^2\) times the squared norm. The chamber is a bounded Lipschitz region between transverse walls, and a matched total in it would give such an eigenfunction by the zero traces on the two faces. Finite angular support there contradicts the prescribed nonaxial field by **sp6-angular.md**, or by applying the finite annihilating polynomial in the rotation derivative.

One can remove this independent explanation. Keep (O7), choose \(0<\tau<s_*\), and add to the exponent in (O7)
\[
          \delta_2(2+\omega_y)(s^2-s_*^2)^2\chi(-s-\tau),
                     \qquad 0<\delta_2\ll1 .                     \tag{O8}
\]
The added function is zero on every central collar \(|s|<\tau\) and on the positive belt. Its value and first derivative vanish at both outer rims. The ratio of the absolute change in the log-radius difference to \(\delta_2 |O(s)|\) is uniformly bounded off the original zero set. Indeed near zero the change vanishes, near the outer simple zeros the numerator vanishes quadratically, and the remaining set is compact. The bound is uniform along \(b\to\infty\), since \(P\) has bounded coefficients. Thus \(\delta_2\) can be chosen so the change has absolute value at most \(|O(s)|\). This retains all three transverse orthogonal crossings, the two exposed components of each body, the common exterior geometry needed at the central ring and the large-ball property in every difference chamber. The exposed cap is analytic on its open interior, and the angular variation on the negative belt is on the hidden face of the corresponding material.

No individual difference chamber of (O8) has a continuous rotational symmetry. Its boundary has non-smooth locus precisely its rim circle or circles, by transversality and smoothness of the two radial graphs away from the rims. Such a symmetry would preserve each rim circle, by connectedness of the rotation group and the finite set of disjoint rims. The only possible axis is therefore the \(x\)-axis. On the belt one radial endpoint varies with \(\omega_y\) for \(\tau<|s|<s_*\). On each cap at least one radial endpoint varies with \(\omega_y\) at every interior latitude off the pole, by positivity of \(\delta_1\) and nonnegativity of the additional term. Hence none is rotational about that axis. The central first-row calibration and the two-root contradiction of (O7) are unchanged. This comparison makes no claim that unrelated higher-order tests cannot exclude these same examples.
