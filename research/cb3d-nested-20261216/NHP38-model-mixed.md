# NHP38-7. Repair of all fixed mixed powers in the terminal-law countertest

This strengthens **only the model** NHP38-6. Keep its physical-magnitude contour \(A\), odd root map \(A_*\), lifted variables \(U,V_{\rm lift}\), parameter disk \(K\) of radius \(d\), starting conjugate coordinates \(U_0,V_0\), and the unaltered geometry of its two contact laws. Choose the odd integer \(l\) between \(N\) and \(N+3\). We give one sequence of positive laws that retains the angular moment estimates there and in addition has
\[
  \mathbf E\, U^a V_{\rm lift}^{\,m}
                 =U_0^a V_0^m+o(1)
                \quad\text{for every fixed pair }a,m\ge0.             \tag{1}
\]
In particular the previous \(XY\) objection to the **old density** is resolved at the level of these limits. A separate mixed holomorphic identity fails decisively. No claim of genuine joint Brownian or Helmholtz realization follows.

## 1. Frequency placement

On the first face put
\[
   \alpha=A_*^{-1}(V_0),\qquad \beta=U_0/\sqrt d,\qquad
   w_Y(\eta)=p+2\Re\sum_{\substack{b\ge1,\ 0\le a\le l-2\\ a\le b}}
                   c_{ab}\,\alpha^b\beta^a\,\eta^{a-bl},
 \qquad
 c_{ab}=\begin{cases}1,&a<b,\\1/2,&a=b.\end{cases}                   \tag{2}
\]
On the other face interchange the starts. Here \(p\) is as before. Since \(\alpha=O(N^{-1/2})\), \(|\alpha\beta|=O((dN)^{-1/2})\), the sum converges absolutely and uniformly and the perturbation beyond \(p\) is \(o(p)\). To see it sum \(|\alpha|^{b-a}|\alpha\beta|^a\) first over \(b-a\). All nonconstant frequencies have nonzero indices and the negative frequencies are distinct. The \(a=0\) part is exactly \(P_\alpha(\eta^l)-1\). The \(a=b=1\) part equals
\[
                 \Re(\alpha\beta\eta^{1-l})
       =\frac{r_0}{\psi(0)\sqrt{dh}}\cos((l-1)\theta)
                                      +O(N^{-3/2}/\sqrt d).
\]
The rest beyond these two terms has sup norm \(O(1/(dN))\). This tends to zero even after multiplication by \(\sqrt{dh}\), preserving all the uniform scaled angular tests of NHP38-2–4. The positive bank and lifted spin readings on either high face depend only on \(\eta^l\); the newly inserted frequencies are all nonmultiples of \(l\) and therefore make exactly zero change there. In particular every separate positive power of the high lifted coordinate still has its exact initial moment on its own high face. The remainder density in NHP38-6 §3 is now chosen with the **new** completed high-face law. Its positivity and all the mixed positive angular moments follow by the same argument because the new densities are still \(O(p)\). The low principal coupling and its typical sign and squared-phase tests are unaltered.

## 2. Fixed physical powers

For fixed \(m\ge1\) write \(A_*(w)^m=\sum_{b\ge m} k_{bm} w^b\). The uniform estimate
\[
                   |k_{bm}|\le C_m N^{m/2}
\]
follows from the strip tail on the circle for \(A\) in NHP38-6. For fixed \(a\ge0\) and \(l>a+1\), all frequencies \(bl-a\) in \(\eta^{-a}A_*(\eta^l)^m\) are positive. Formula (2) therefore gives, exactly on this high face,
\[
 \int U^a V_{\rm lift}^{\,m}\, w_Y dm
       =U_0^a \sum_{b\ge\max(a,m)}
                    c_{ab} k_{bm}\alpha^b .                         \tag{3}
\]
Indeed reduction modulo \(l\) fixes the index \(a\) in (2); there is no frequency alias. For \(a<m\) the right side is \(U_0^a V_0^m\) exactly. For \(a=m\) it is \(\frac12 U_0^a V_0^m+O_m(N^{-1/2})\), since all terms beyond degree \(m\) cost \(O_m(N^{-1/2})\). For \(a>m\) it is \(O_{a,m}(N^{-(a-m)/2})\). The opposite face gives the complementary result. If one exponent is zero, the face on which that opposite coordinate alone is lifted to a high value supplies the exact moment and the small-coordinate and low-face contributions are \(o(1)\). The case of both zero follows from normalization. The entire low contribution when the total degree is positive has modulus at most \(d^{(a+m)/2}\). This proves (1).

## 3. A mixed analytic identity still fails

Write \(\eta=\sqrt d/U\) at any actual point of this model. On the common exterior of its disk in the first coordinate, \(A_*(\eta^l)\) is an analytic bounded function for each fixed \(N\). Consider the test
\[
          T_N=\left(V_{\rm lift}/V_0\right)^l
                        \big[V_{\rm lift}-A_*(\eta^l)\big].           \tag{4}
\]
At the fixed start it tends to \(V_0\ne0\) because \(A_*((\sqrt d/U_0)^l)=o(1)\), by the coefficient bound with \(m=1\) and the choice \(l\ge N\). On the first contact face (4) vanishes identically. Everywhere else in the model \(|V_{\rm lift}|=\sqrt d\). The angular marginal has bounded Poisson density after completion. The subharmonic inequality therefore gives \(\mathbf E|A_*(\eta^l)|\le C\sqrt N\) before completion as well, using the mean bound in §2. Consequently
\[
           \mathbf E|T_N|\le
            (\sqrt d/|V_0|)^l\big(\sqrt d+C\sqrt N\big)=o(1).
\]
The claimed start and terminal values cannot be those of an actual conformal martingale on a joint exterior satisfying all the necessary mixed tests with the NHP38-1 moment bounds, since (4) is holomorphic on the lift, is bounded in its angular factor at every fixed \(N\), and has only fixed finite growth in the physical height during that individual experiment. This refutes such a realization of this model. In particular proving (1), even for a single sequence and every preassigned fixed degree, would still miss an infinite-dimensional condition. The analytic graph \(A_*(\eta^l)\) used to obtain the failure is an explicit feature of this model. It is not assumed for the true high labels.
