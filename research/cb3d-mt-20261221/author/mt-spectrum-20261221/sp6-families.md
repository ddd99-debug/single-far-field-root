# Two families of genuine denominator-six geometries

Here we realize the algebraic tests of **sp6-six.md** and **sp6-contact.md** on legal materials for the prescribed \(K>0\) and the same unit incident wave. The first family passes both vertical lines and preserves the material reflection forced by (T3). It is excluded by (V4). The second passes (V4) as well as the two vertical lines. It is excluded by the true material reflection requirement. Passing a polynomial test means that the indicated *necessary condition on a wall jet* holds, without claiming that the physical pressures vanish there.

## 1. Two calibrated jets

Choose coordinates with \(d=e_y\), mirror \(x=0\), and let \(\rho=\sqrt{y^2+z^2}\). In this note \(y,z\) are Cartesian coordinates, and azimuth is denoted by \(\varphi\). Use \(\alpha=\pi/6\), the chart and coefficients (V1)–(V3), and set
\[
       F(w)=w+a w^2+b_3w^3+b_4w^4+b_5w^5,\qquad f=F/(1-F),
       \qquad b=\sqrt L/K .
\]
For signed small real \(u\) take
\[
         (\rho-b+i x)/(2b)=f\big(u e^{i(\alpha+\kappa u^6)}\big).
                                                                  \tag{E1}
\]
Both calibrations enforce
\[
                 B(X,D)=\kappa(X-36)(X-144),\quad \kappa\ne0.     \tag{E2}
\]
Indeed this is precisely the condition for the two orders \(3,9\) in (T2). With (V3) the \(D\)-dependence has already disappeared. Let
\[
\begin{split}
   f_4&=b_4+a^2/3+3a+1,\\
   f_5&=b_5+2b_4-2a^3/3+2a^2+4a+1,\\
   D_1&=6(a+1)f_4+L(8a+4),\qquad D_4=-12 f_5+L(8a+4).
\end{split}
\]
By expanding \(f=F+F^2+\cdots\), the first two quantities are its coefficients at orders four and five. Evaluating (V1) at \(X=1,4\) gives \(B(1,D)=\sin(2\alpha)L D_1,\ B(4,D)=\sin(2\alpha)L D_4\). Since the leading \(X^2\)-coefficient is \(\kappa\), (E2) follows from
\[
          5005 D_4=4480 D_1,\qquad
               \kappa=\sin(2\alpha)L D_1/5005\ne0.               \tag{E3}
\]

**Family I.** Take \(a=1,\ L=16696/7715\) and (V3), (E3) as in §5 of **sp6-six.md**. Then \(G=8+231L>0\) in (V4).

**Family II.** Let \(a\) vary in \([-374/1000,-373/1000]\). Set
\[
                L=\frac{8a^2(3-4a^2)}{21(8a+3)}>0 .
\]
This enforces \(G=0\), and (V3) gives \(b_4=a(32a^2-45)/126,\ b_5=2a^2(3-4a^2)/63\). Throughout the interval \(b_4>119/1000,\ a^2/3>46/1000,\ 3a+1\ge-122/1000\), so \(f_4>0\) and \(D_1>0\). Direct substitution at the left and right endpoints gives the respective values of \(5005D_4-4480D_1\)
\[
                        \frac{4266087599}{1171875},
               \qquad -\frac{236653478123}{300000000}.
\]
Fix its smallest zero in this interval, which exists by continuity. Equations (V3) and (E3) give a real jet with (E2) and \(G=0\).

In both families \(a,L,b,\kappa\) are fixed for the chosen frequency throughout the geometric scale changes below.

## 2. Embedding in three transverse circles

Let \(s=\omega_x\) on the unit sphere, and write the local radius given by (E1) as \(b\exp\gamma(s)\). Here \(r=\sqrt{x^2+\rho^2}\), \(s=x/r\). At \(u=0\), \(ds/du=2\sin\alpha=1\), so \(\gamma\) exists and is analytic, with \(\gamma(0)=0,\ \gamma'(0)=\sqrt3\). Denote its Taylor coefficients by \(\gamma_i\). Set \(s_*=\sqrt3/2,\ t_*=s_*^2\), and choose
\[
\begin{split}
    E(s)&=\gamma_2s^2+\gamma_4s^4+\gamma_6s^6+e_8s^8,
                                   && E'(s_*)=0,\\
    O(s)&=\sqrt3\,s(1-s^2/t_*)\exp P(s^2),\\
    \Phi(s)&=s^{10}(1-s^2/t_*)^2 .
\end{split}
\]
The constant \(e_8\) is uniquely determined. Take \(P(t)\) of degree at most four matching through degree three at zero the power series
\[
            \log\frac{1+(\gamma_3 t+\gamma_5 t^2+\gamma_7 t^3)/\sqrt3}
                            {1-t/t_*},
\]
with \(P(t_*)=-\log(3)/2\). The last coefficient is fixed uniquely since \(t_*>0\). Then \(O'(\pm s_*)=-2\).

Use \(\chi(z)=0\) for \(z\le0\), \(\chi(z)=e^{-(\log z)^2}\) for \(z>0\). This smooth function is flat at zero since every derivative on the positive side is a polynomial in \(\log z\) times a fixed inverse power of \(z\) and \(e^{-(\log z)^2}\). Fix \(0<\tau<s_*\), \(\delta_1>0\), and a sufficiently small \(\delta_2>0\) as below. In family I set \(\eta=\omega_y\). In family II set \(\eta=\omega_z\). For \(H\ge0\) take the material inside the positive radial graph
\[
\begin{split}
 r_H(\omega)=b\exp\big\{\, &E(s)+O(s)+H\Phi(s)\\
      &+(2+\eta)\left[\delta_1\chi(s^2-t_*)
                 +\delta_2(s^2-t_*)^2\chi(-s-\tau)\right]\,\big\}.
                                                                    \tag{E4}
\end{split}
\]

This graph is smooth and embedded. The interior is bounded and contains a ball about the origin. It is path connected by radial segments. The entire boundary is a connected smooth one-sided sphere, and the exterior is connected by outward rays and a large surrounding sphere. The reflected material is equally legal. At \(s=0\) all perturbations involving \(\eta\) vanish on a neighborhood, and the log radius matches \(\gamma\) through degree seven. The shift into the chart (E1) is analytic with nonzero first derivative. Matching through degree seven gives a displacement \(O(u^8)\), so the polar angle in that chart is \(\alpha+\kappa u^6+O(u^7)\) on the selected ray, with the corresponding signed-parameter expansion. Thus (B2) uses the same \(\kappa\) and all coefficients needed in (V1)–(V4). Higher meridian coefficients were not fixed in the proof of (V4).

The mirror replaces \(s\) by \(-s\) without changing \(\eta\). In the log-radius difference, the term involving \(\delta_2\) is zero near zero, vanishes quadratically at both outer roots of \(O\), and is bounded elsewhere. Its absolute value divided by \(\delta_2 |O(s)|\) is therefore bounded off the three roots, uniformly in \(H\). Choose \(\delta_2>0\) so this term is everywhere bounded in absolute value by \(|O(s)|\). The log-radius difference now has the sign of \(O\) away from the three roots. Thus the two materials are distinct and have exactly three crossing circles. The difference has derivatives \(2\sqrt3,-4,-4\) at \(0,s_*,-s_*\) respectively, hence all crossings are transverse. At the outer rims the two tangential gradients of log radii are opposite with length one because \(E'\), \(\Phi'\) and the perturbation gradients vanish and \(|\nabla_{S^2}s|=1/2\) there. In particular these two additional crossings are orthogonal.

The common exterior is connected above the maximum radial graph. The true ring at \(x=0,\rho=b\) is exposed and the outer annulus \(x=0,\rho>b\) is free, giving the full-circle fluid connection. If the prescribed far fields agreed, the actual total would have even jets on the central ring by equality with its reflected evaluation on the common wedge. The local one-sided smoothness suffices for this limit. The true collar is analytic near \(s=0\), and the formal tests apply there also by **sp6-arc.md** §4.

## 3. Physical exclusion and scope

For family I the reflection through the plane spanned by the rotation axis and \(d\) is \(z\mapsto-z\) and preserves the material. But the two even leading orders \(3,9\) necessarily pass (V4) by **sp6-six.md** §§2–4, whereas \(G>0\). Thus the true far fields are different. Only finite meridian jets enter that contradiction, and the two different real meridian orders in each mode follow from the physical field and the full-circle connection as in **sp6-arc.md** §4.

For family II, (V4) has been arranged. Equations (E2) and (T3) force symmetry of the actual material under \(z\mapsto-z\) by **sp6-contact.md** §4. But (E4) depends strictly on \(\omega_z\) on every interior cap latitude off its pole. The material is not preserved by this reflection. Again the prescribed far fields differ.

In both families the exposed faces of either material split into a belt and a separate cap. Propagation of rotational tangency across the connected central open exposed face alone does not yield symmetry of the whole envelope. No individual difference chamber is rotational: its nonsmooth boundary locus consists of its rim circle or circles, which would each have to be fixed as a set under a continuous group of axial rotations. Thus the only possible axis is the \(x\)-axis. On the belt one of the two radial endpoints varies with \(\eta\) at \(\tau<|s|<s_*\), and the analogous variation on both caps also excludes this axis. The angular perturbation of the negative belt is on a hidden face. It does not spoil the rotational central collar. The exposed cap is analytic on its interior.

Each difference chamber contains arbitrarily large balls along \(H\to\infty\), with \(K\) unchanged. Indeed each strict sign band is connected and the chamber over it consists of radial intervals. Choose one fixed interior angle in the band with \(\Phi(s)>0\). The ratio of the outer and inner radii there is fixed and greater than one, independent of \(H\). The spherical gradients of both log radii are bounded by \(C(1+H)\). Consequently, on an angular disk of sufficiently small radius \(c/(1+H)\) about that angle, the radial intervals still contain a common interval about the geometric mean \(R_H\) of the two radii at the central angle, of relative half-width bounded below independently of \(H\). A ball about the point of radius \(R_H\) on that ray and of radius \(c'R_H/(1+H)\) is contained there for sufficiently small fixed \(c'>0\), by the elementary bounds on angular and radial variation of points in a ball. Since \(R_H\) grows exponentially in \(H\), this radius tends to infinity. There are only finitely many bands.

Thus the examples avoid a uniformly small-room condition, a rotational chamber argument, and inference of a single rotational outer envelope from the central exposed face alone. They do not assert that all other previously available exclusions fail for every individual member. Neither family is a matched physical pair or a claim about the value of the conjecture for arbitrary materials.
