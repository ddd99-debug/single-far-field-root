# B03 complete exposed-author nonauthor reconstruction — sub40

Execution backend: PHAROS. Actor: sub40. This is independent mathematical advice after exposure to the complete author proof. It is neither a blind reconstruction, a fact submission, a native verifier verdict, nor a proof of general CB uniqueness.

## 1. Conclusion and exact object

**Favorable at the exact stated scope: I found no substantive mathematical gap in the frozen B03 finite-jet exclusion.** The full three-pass source, the two uniquely determined intermediate amplitudes, the reference evaluation, and the uniform finite-jet transfer can all be reconstructed. No author-file correction is required by this audit.

The conclusion applies only to an original pair having the displayed exposed orthogonal curve and the exact geometric jets through \(N=P+13\), with \(P>0\) odd and \(3\nmid P\), \(S\ne0\), and \((\xi,D_5)\ne(0,0)\). It does not prove that a general CB pair has any of these features. Equality of a finite jet is not a small-neighborhood theorem, and this audit supplies no continuity, genericity, density, or realization assertion.

The audited frozen files, all under stages/20261013T170103Z/authors/B/round03, are:

| File | Bytes where prescribed | SHA-256 actually read |
| --- | --- | --- |
| STATEMENT.md | 3615 | affb89d5b195ade4d2d6dfde9368f0dd0192081d76ce529fec89ff7b9fe5ab4b |
| PROOF.md | 44817 | 8ba1b9eb5542b32113fb0412fa2abb85c3eb9425e4aad7ff403343cc72085f74 |
| DEPENDENCIES.md | — | 27c0e758e337af9f05abc6f6528d852c83171f72ab1e6c42282ca0ba5ff278c1 |
| SOURCE_LEDGER.json | — | e169185ea3b2630f11b5a2483fca91fd2bf2f9e0e96d2319645d289cae4cab12 |

All 992 lines of PROOF.md were subsequently read in untruncated consecutive ranges. READ_LOG.md records those ranges, the exact assignment hash, all actual graph-file hashes, cache comparisons, and the one failed native retrieval. No mathematical computation was run.

## 2. Carrying inputs, their complete proofs, and their permitted use

The complete current fact-graph bodies were read for all four required inputs. A single native fact_get returned an error, so the authorized actual graph/cache fallback was used without repeating the failing call. The mathematical cache bodies agree with the actual graph bodies, apart from wrapper headings and terminal newlines.

1. **e134fee5ad2d6fa8:** common full one-sided jets on the exposed curve and the undivided first transport. The original coordinates are \((u,v)=(Y,X)\), its twist is \(-\tau\), and its cubic difference is \(6(b+f)=6\delta\). For even \(n\), its harmonic polynomial is \(-(-1)^{n/2}H_n\). Its transport therefore becomes
   \[
   T_nA=\tau A'+[\tau'/2+(n+1)\delta]A=0.
   \]
   No nowhere-zero-loop consequence is needed here.

2. **2c98210dc59fde04, parts 1 and 4:** finite full boundary order for every nonzero actual real phase, and the lawful common-jet entrance. Its carrying proof obtains finite order on each original smooth wall, without analyticity across that wall; it uses a harmonic lift and a one-sided weighted-frequency argument. Its same-data identification is confined to \(E\). The rank-two/full-current, area, periodic, and local-diagnostic conclusions elsewhere in this fact are not being promoted to a new exclusion.

3. **352e15c5acb74e86, part 1:** the finite-order-zero arithmetic, the one-dimensional smooth local leading kernel, and the actual two-distinct-origin consumer. For \(h=1,Q=3\), this gives precisely \(n=6r+2\) and the generators below. Its separate \(Q=1\) successor residue does not supply the delayed \(Q=3\) formula. B03 derives that delayed formula internally.

4. **5c672a0e2a039ba2:** its local metric, gauge, finite polynomial algebra, and raw transport coefficient are applicable as calculations without division by \(\tau\). Its full periodic theorem assumes nowhere-zero twist on the entire loop. That theorem, its periodic inverse, and its loop weight are not applied at the present zero. The local algebra is reproduced and checked below.

The proof does not infer novelty or general CB coverage from these facts' acceptance. Their complete carrying proofs have been read, but this report is an audit of B03's use of them, not a re-submission or re-verification of every unused theorem in those predecessors.

## 3. Actual fields, local germs, and both physical origins

Assume identical complete far fields for contradiction. The common-fluid quadrant near a transverse exposed point is connected and meets \(E\), hence is in \(E\). Equality there, followed by continuous own-fluid limits of every derivative, supplies the common one-sided jet. Both original wall substitutions are legitimate. A smooth extension may name the jet; it is not used as a Helmholtz solution inside material.

The real space \(V=\operatorname{span}_{\mathbb R}\{\Re U_1,\Im U_1\}\) has dimension two. Any nonzero real coefficient vector gives a nonzero-amplitude incident sine along \(Rd\), plus \(O(R^{-1})\), and cannot be the zero field. This uses the given single plane, with its coefficient one. Algebraically normalizing a leading real amplitude does not change the physical incident datum.

For a nonzero phase, finite full boundary order at \(s_0\) ensures some transverse section has a nonzero germ there. Choose the least such degree \(n\). Finitely many lower zero germs vanish on a common arc. The lowest PDE and both tangent-wall values give \(A H_n\), with \(n\ge2\) even. This is an origin of a section germ, not necessarily the order of its value at \(t=0\).

Write \(\tau=t\kappa\), with \(\kappa(0)=\kappa_0\ne0\), and
\[
\mu=\delta/\tau+P/(6t),\quad M(t)=\int_0^t\mu,\quad
m_j=|\kappa|^{1/2}e^{(j+1)M},\quad
\alpha_j=\frac{P(j+1)/3-1}{2}.
\]
The numerator defining \(\mu\) vanishes at zero after a smooth division, so it is smooth. Direct product differentiation gives, including variable \(\kappa\),
\[
T_jz=f
\quad\Longleftrightarrow\quad
(t\partial_t-\alpha_j)(m_jz)=m_j f/\kappa.
\]
In particular, the term \(t\kappa'/2+\kappa/2=\tau'/2\) is retained; replacing \(\kappa\) by its value before this conjugation would be unjustified.

Smooth homogeneous solutions require \(\alpha_n\in\mathbb Z_{\ge0}\). Since \(P\) is odd and coprime to three, and \(n\) is positive even, this is equivalent to
\[
n=6r+2,\qquad
\alpha_n=Pr+(P-1)/2,\qquad r\ge0.
\]
The generator is \(h_n=t^{\alpha_n}/m_n\). Its \(\alpha_n\)-th derivative matches the two side constants, giving one real smooth kernel and nonvanishing on both punctured halves. A flat or one-sided extra homogeneous germ is unavailable.

If two independent physical phases start at the same \(n\), their leading germs are real constant multiples of this same \(h_n\). Subtract that constant ratio. The resulting nonzero physical phase has a later finite origin. Thus two distinct admissible origins \(n,m\) are required. This conclusion is local at the twist zero and does not use the nowhere-zero full-loop theorem.

## 4. Complete smooth and Laurent inverses

For nonintegral \(\beta\), Taylor-expand a smooth germ as
\[
g=\sum_{r=0}^{L}g_rt^r+t^{L+1}H,\qquad L\ge0,\quad L>\beta.
\]
Then
\[
\mathcal S_\beta g
=\sum_{r=0}^{L}\frac{g_rt^r}{r-\beta}
+t^{L+1}\int_0^1 u^{L-\beta}H(ut)\,du.
\]
Applying \(t\partial_t-\beta\) to the remainder is integration of
\(\partial_u[u^{L+1-\beta}H(ut)]\). The endpoint at zero vanishes. Every further \(t\)-derivative of the integral is convergent. The two-sided smooth homogeneous kernel is zero, so the result is independent of \(L\). The same proof covers negative integral \(\beta\) when only the smooth space is in use.

The two actual intermediate inverses are consequently
\[
(T_j)^{-1}_{\rm sm}f=m_j^{-1}\mathcal S_{\alpha_j}(m_jf/\kappa),
\qquad j=n+2,n+4.
\]
Their exponents are \(\alpha_n+P/3,\alpha_n+2P/3\), both nonintegral. There is no free smooth side constant in either inverse.

For normalization by the common leading generator \(h_n\), set
\[
L_\ell=\tau\partial_t+2\ell\delta.
\]
The exact identity is \(T_{n+2\ell}(h_nZ)=h_nL_\ell Z\). Thus
\[
I_\ell g=e^{-2\ell M}\mathcal S_{\ell P/3}
                   (e^{2\ell M}g/\kappa),\qquad \ell=1,2.
\]
For a Laurent-smooth germ,
\[
\mathcal S_\beta(t^{-q}G)=t^{-q}\mathcal S_{\beta+q}G.
\]
This retains every negative integer power. Uniqueness holds because a nonintegral homogeneous power times a smooth unit cannot be a finite Laurent-smooth germ. In particular, the normalized actual smooth inverses and these Laurent inverses agree; they are not independently selectable conventions.

For \(\ell=3\), put \(W_3=t^{-P}e^{6M}\). Since
\(W_3'/W_3=6\delta/\tau\),
\[
\operatorname{Res}_0[(W_3/\tau)L_3Z]
 =\operatorname{Res}_0[(W_3Z)']=0
\]
for every finite Laurent-smooth \(Z\). A derivative has no \(t^{-1}\) coefficient, including when its primitive has negative powers. This is a real finite-Taylor residue; no holomorphic extension is used.

## 5. Exact tube operator and every \(Q_0,\ldots,Q_6\)

The frame derivatives give
\[
d\Phi^2=h^2ds^2+(dX-\tau Yds)^2+(dY+\tau Xds)^2,\quad
h=1-\rho,\quad \rho=xX+yY.
\]
The volume density is positive \(h\) after shrinking the tube. With
\(J=-Y\partial_X+X\partial_Y\) and \(D=\partial_s-\tau J\),
\[
\Delta=\Delta_\perp-h^{-1}(x\partial_X+y\partial_Y)+h^{-1}Dh^{-1}D.
\]
Set \(\beta=D\rho=\xi_1X+\xi_2Y\) and
\(D\beta=\eta_1X+\eta_2Y\), with the author's signs for \(\xi,\eta\).
Conjugation by the real unit \(W=h^{1/2}U\) cancels the transverse first derivatives. The transverse scalar remainder is \(K_c/(4h^2)\). Using
\[
D(h^{-1/2})=\beta h^{-3/2}/2,\quad
D^2(h^{-1/2})=(D\beta)h^{-3/2}/2+3\beta^2h^{-5/2}/4
\]
gives the longitudinal first derivative \(2\beta h^{-3}D\) and the scalar coefficient \(5\beta^2/(4h^4)\). Therefore the exact operator is
\[
\Delta_\perp+D(h^{-2}D)+k^2+\frac{K_c}{4h^2}
+\frac{D\beta}{2h^3}+\frac{5\beta^2}{4h^4}.
\]

Expanding only as far as the finite row needs gives:

\[
\begin{aligned}
Q_0={}&D^2+k^2+K_c/4,\\
Q_1={}&2\rho D^2+2\beta D+K_c\rho/2+(D\beta)/2,\\
Q_2={}&3\rho^2D^2+6\rho\beta D+3K_c\rho^2/4
             +3\rho D\beta/2+5\beta^2/4,\\
Q_3={}&4\rho^3D^2+12\rho^2\beta D+K_c\rho^3
             +3\rho^2D\beta+5\rho\beta^2,\\
Q_4={}&5\rho^4D^2+20\rho^3\beta D+5K_c\rho^4/4
             +5\rho^3D\beta+25\rho^2\beta^2/2,\\
Q_5={}&6\rho^5D^2+30\rho^4\beta D+3K_c\rho^5/2
             +15\rho^4D\beta/2+25\rho^3\beta^2,\\
Q_6={}&7\rho^6D^2+42\rho^5\beta D+7K_c\rho^6/4
             +21\rho^5D\beta/2+175\rho^4\beta^2/4.
\end{aligned}
\]

These agree with the author's general formula. For example, the last coefficient comes from
\((5/4)\binom{7}{3}=175/4\). Operator order matters: \(D\) differentiates the functions to its right. The final source has degree \(n+6\), so an operator degree above six cannot contribute when the field begins at \(n\).

## 6. Both signed walls, complete polynomial inverse, and the low origin

For a degree \(d=n+j\) and frequency \(\nu=n+q\), use
\[
\zeta^a\bar\zeta^b,\quad
a=n+(j+q)/2,\quad b=(j-q)/2.
\]
Its real and imaginary parts give the cosine and sine components. The inverse of the transverse Laplacian on a particular mode has denominator
\[
4ab=(j-q)(2n+j+q).
\]
For the particular list \(2-j\le q\le j-2\), in steps of two, \(a\ge n+1\) and \(b\ge1\), so every denominator is strictly positive even at \(n=2\).

The tag list is closed under the entire recursion. \(Q_a\) changes angular frequency by at most \(a\), with the corresponding parity, and preserves the tag under each longitudinal derivative. Applied to \(V_{j-2-a}\), its highest source tag is \(j-2\); the lowest possible tag is \(2-j\), reached from \(Q_{j-2}V_0\). The other lower sections have no smaller tag. The only additional homogeneous modes are the cosine/sine pair at tag \(j\). Thus the finite lists contain every generated source mode and every harmonic freedom; they do not impose a physical mode cutoff.

On wall 1, the complex factor after removing the power of the signed wall parameter is
\((1+iu)^a(1-iu)^b\). Its coefficient at \(u^h\) is \(i^hD_{j,q,h}\), where
\[
D_{j,q,h}=\sum_{v=0}^h(-1)^{h-v}\binom av\binom b{h-v}.
\]
On wall 2, \(\zeta=ir(1+iu)\), so the additional factor is
\[
i^{a-b}=i^{n+q}=\sigma_n i^q,\qquad \sigma_n=(-1)^{n/2}.
\]
This proves the distinct wall phases \(h\pi/2\) and \((q+h)\pi/2\) in Part I (2.5), including the sign caused by \(X=-f_2\).

The coefficients of \(u^h=(f_i/r)^h\) are exactly the finite composition sums
\[
\sum_{a_1+\cdots+a_h=k-j,\ a_\ell\ge1}
       \prod_\ell f_{i,a_\ell+1}.
\]
Thus all wall terms through normal order nine are present for \(k\le8\). A wall coefficient of order ten costs at least nine relative degrees and cannot enter this row. No normal Taylor convergence is needed.

The derivative and multiplication pair maps follow directly from differentiation and product-to-sum:
\[
D(c,s)=(c'-\tau\nu s,\ s'+\tau\nu c),
\]
and multiplication by \(uX+vY\) gives the two frequencies \(\nu\pm1\) with exactly the four halves in Part I (2.4).

At each degree the harmonic-free particular polynomial is fixed by the positive denominator above. The first ray fixes its additional cosine. At odd relative degree the second ray independently fixes the sine with the sign \(-\sin(j\pi/2)\); at even relative degree a free sine remains, and the next even compatibility will constrain it. This accounts for every sine and cosine, rather than selecting a family of physical angular modes.

For \(n=2\), tags of zero or negative frequency can occur in the general curved calculation. The identity \(\cos(-m\theta)=\cos(m\theta)\), \(\sin(-m\theta)=-\sin(m\theta)\), with \(H_0=0\), identifies duplicate polynomials. Their inverse denominator is \(d^2-\nu^2\), unchanged by \(\nu\mapsto-\nu\); hence combining them commutes with inversion and with wall evaluation. No negative-frequency term is discarded.

A concrete final-row check at \(n=2\): the tags \(q=-6\) and \(q=2\) both represent cosine frequency four, and both have the same denominator in the residual, \(42\). The zero-frequency \(q=-2\) term has denominator \(50\). Its raw projection is \(10/50=1/5=\int_0^{\pi/2}\sin(10\theta)\,d\theta\). This confirms the endpoint convention without a limiting argument.

## 7. All three passes and the precise residual normalization

For even target degree \(r\), integration by parts gives
\[
\int_0^{\pi/2}\sin(r\theta)\Delta_\perp P_r
 =r[P_r(1,0)-(-1)^{r/2}P_r(0,1)].
\]
For \(|m|\le r-2\) of the same parity, sine projections vanish. The cosine projection is \(2r/(r^2-m^2)\) when \(r-m\equiv2\pmod4\), and zero otherwise. This holds for \(m=0\) and negative \(m\) as well.

Consequently the complete lower-source compatibilities, divided by their target degree, are exactly
\[
\begin{aligned}
E_1={}&U_{1,4}-U_{2,4}
 +G^c_{4,-2}/[6(n+1)]+G^c_{4,2}/[2(n+3)],\\
E_2={}&U_{1,6}+U_{2,6}
 +G^c_{6,-4}/[10(n+1)]+G^c_{6,0}/[6(n+3)]
 +G^c_{6,4}/[2(n+5)],\\
E_3={}&U_{1,8}-U_{2,8}
 +G^c_{8,-6}/[14(n+1)]+G^c_{8,-2}/[10(n+3)]\\
 &+G^c_{8,2}/[6(n+5)]+G^c_{8,6}/[2(n+7)].
\end{aligned}
\]
In each case \(G_j=-\sum_{a=0}^{j-2}Q_aV_{j-2-a}\), with the full coefficient maps just checked.

Changing a free section by \(zH_j\) induces the entire odd response
\[
-jz[aC_{j+1}+eH_{j+1}].
\]
Its two quadratic-wall products cancel in the raw residual. The cubic shifts contribute \(j(j+2)\delta z\). The cosine source from \(-Q_0(zH_j)\) contributes
\[
\frac{j(j+2)}{j+1}(\tau z'+\tau'z/2).
\]
Thus the total raw contribution is \(K_jT_jz\), where \(K_j=j(j+2)/(j+1)\). This calculation is valid at \(\tau=0\); it contains no divided transport.

It follows that:
\[
z_1=-\frac{n+3}{n+2}(T_{n+2})_{\rm sm}^{-1}E_1,
\quad
z_2=-\frac{n+5}{n+4}(T_{n+4})_{\rm sm}^{-1}E_2,
\]
and
\[
T_{n+6}z_3=-\frac{n+7}{n+6}E_3.
\]
The second pass rebuilds all sections through relative degree five after inserting \(z_1\). The third rebuilds all sections through relative degree seven after inserting \(z_2\). Thus neither the descendants of \(z_1\) nor the cosine and odd descendants of \(z_2\) are omitted.

The last coefficient \(z_3\) has an integer indicial exponent \(\beta_n=\alpha_n+P\). Its necessary and, for this one row, sufficient smooth compatibility is the zero coefficient at that exponent. The author normalization is therefore
\[
\mathrm{Ob}_n=\frac1n[t^{\alpha_n+P}]
                   \frac{m_{n+6}E_3}{\kappa}
 =\operatorname{Res}_0\frac{t^{-P-1}e^{6M}}{\kappa}
                   \frac{E_3}{nh_n}.
\]
The equality follows because \(m_{n+6}=e^{6M}m_n\). No factor of \(n+6\), \(n+7\), \(\kappa\), or \(|\kappa|^{1/2}\) is missing. The nonzero multiplier in the final transport does not alter the zero test.

The homogeneous \(z_3\) constant and the next free \(H_{n+8}\) section remain available. Neither can change this necessary row condition.

## 8. Auxiliary Part I wall and cascade checks

These checks concern complete coefficients of the general functional, not just its final restricted evaluation.

- **Ninth wall:** only the first shift of \(AH_n\) contains \(f_{i,9}\), so its contribution to \(E_3/(nA)\) is \(D_9=f_{1,9}-f_{2,9}\).

- **Eighth wall:** its first induced section is
  \(nA[-f_{1,8}C_{n+7}+f_{2,8}H_{n+7}]\).
  Its quadratic shifts contribute
  \(n(n+7)A(ef_{1,8}+af_{2,8})\).
  The eighth shifts of the original degree \(n+1\) section contribute
  \(-n(n+1)A(ef_{1,8}+af_{2,8})\).
  The second normal derivative of \(H_n\) on either ray is zero, and neither earlier inverse nor the bulk source contains an eighth coefficient. Hence the complete normalized contribution is \(6(ef_{1,8}+af_{2,8})\).

- **Mixed fifth/seventh coefficient:** let \(U=I_1(D_5)\), \(V=I_2(S_7)\), and
  \(a_j=j(j+3)/(j+2)\), \(b_j=j(j+5)/(j+4)\).
  The two induced normalized free sections are \(-a_nU\) and \(-b_nV\). Degree counting leaves exactly two mixed paths at the last row. For
  \(g_3=-(n+7)E_3/[(n+6)A]\), their sum is
  \[
  a_{n+4}b_nD_5V+b_{n+2}a_nS_7U.
  \]
  The identity \(L_3(UV)=D_5V+S_7U\) removes only a total derivative after applying the residue. The coefficient difference is
  \(2n(n+7)/(n+6)\). After the displayed normalization the surviving contribution is
  \[
  -2\operatorname{Res}_0[(W_3/\tau)D_5I_2(S_7)].
  \]
  For constant \(D_5=c_0\), \(S_7=s_Pt^P\), \(\tau=\kappa_0t\), this is
  \(-6c_0s_P/(P\kappa_0^2)\), for either sign of \(\kappa_0\).

- **Cubic fifth-wall coefficient:** \(L_2(U^2)=2D_5U\), so the quadratic intermediate part is \(a_{n+2}a_nU^2/2\). The final cubic forcing is
  \[
  -a_{n+4}a_{n+2}a_nD_5U^2/2
  =-a_{n+4}a_{n+2}a_nL_3(U^3)/6.
  \]
  Its residue is zero. Three direct fifth-wall shifts cost twelve relative degrees, while the row has only eight; direct nonleading columns cannot create another cubic path. Thus the stated cancellation is complete.

At \(n=2,P=1\), the exponents are \(0,1/3,2/3,1\). The mixed coefficient products are \(63/4\) and \(45/4\), with difference \(9/2\); their normalization again gives the preceding \(-6c_0s_1/\kappa_0^2\). These auxiliary results alone are not a general two-origin exclusion because other complete terms may cancel them. Part I states this limitation correctly.

## 9. Independent full reference-state reconstruction

This section gives a compact reconstruction of **all** reference lower sine/cosine states. It also makes explicit the part of the second inverse that parity eventually annihilates in the residue. Nothing in that part is set to zero.

Write
\[
b=-P\kappa_0/12-\xi,\quad f=-P\kappa_0/12+\xi,\quad
d_*=D_5/2,\quad \varsigma=(S/2)t^P,\quad
\tau=\kappa_0t,\quad A=t^\alpha/|\kappa_0|^{1/2}.
\]
The reference walls are \(br^3+d_*r^5+\varsigma r^7\) and
\(fr^3-d_*r^5+\varsigma r^7\), through the required normal order.
Because \(x=y=0\), the tube gauge is one and \(Q_a=0\) for \(a\ge1\). The operator is exactly
\[
\Delta_\perp+\mathcal L,\qquad \mathcal L=(\partial_t-\tau J)^2+k^2.
\]
The odd normal sections through those in use are zero: the operator preserves normal parity, the wall jets are odd, and the two odd-degree harmonic endpoint values determine both coefficients.

For a frequency \(\nu\), the complete coefficient matrix of \(\mathcal L\) is
\[
\mathcal L_\nu(c,s)=
\begin{pmatrix}
c''+(k^2-\nu^2\tau^2)c-\nu(2\tau s'+\tau's)\\
s''+(k^2-\nu^2\tau^2)s+\nu(2\tau c'+\tau'c)
\end{pmatrix}.
\]
For \(j=0,1,2,3\), set \(m_j=n+2j,\ \nu_h=n+2h\), and write
\[
W_{m_j}=\sum_{h=0}^{j}(X^2+Y^2)^{j-h}
          [c_{j,h}C_{\nu_h}+s_{j,h}H_{\nu_h}].
\]
Start with \((c_{0,0},s_{0,0})=(0,A)\). For \(h<j\), the exact entire particular pair is
\[
(c_{j,h},s_{j,h})
=-\frac{\mathcal L_{\nu_h}(c_{j-1,h},s_{j-1,h})}
        {4(j-h)(n+j+h)}.                                      \tag{R1}
\]
Write the harmonic pair as \((c_{j,j},s_{j,j})=(B_j,Z_j)\).
These denominators come directly from the radial Laplacian identity; in particular they include all radial descendants of all prior harmonics.

At the first correction,
\[
P_j[Z]=-\frac{Z''+(k^2-j^2\tau^2)Z}{4(j+1)},\quad
Q_j[Z]=\frac{j(2\tau Z'+\tau'Z)}{4(j+1)},
\]
and
\[
(c_{1,0},s_{1,0})=(Q_n[A],P_n[A]),\qquad B_1=n\xi A.
\]
The relation \(Q_n[A]=-n\delta A/2\), from \(T_nA=0\), is what gives this \(B_1\) after imposing wall 1; wall 2 gives the same leading compatibility.

The complete first raw load is
\[
E_1=nD_5A+\frac{n\xi}{(n+1)(n+3)}
       [A''+k^2A+((n+1)(n+3)-1)\tau^2A].             \tag{R2}
\]
Indeed the wall difference is \(nD_5A-2n\xi P_n[A]\). Radial frequency \(n\) has zero projection against the target \(n+4\). The harmonic \(n\xi A C_{n+2}\) contributes
\[
-\frac{n\xi}{2(n+3)}
       [A''+(k^2-(n+2)^2\tau^2)A].
\]
Adding gives (R2), including the full \(k^2\) coefficient and the curvature-free \(\tau^2\) coefficient.

Let \(a_n=n(n+3)/(n+2)\), \(d_n=n/((n+1)(n+2))\), \(N_n=(n+1)(n+3)\). The unique first forced germ is exactly
\[
\begin{aligned}
Z_1={}&\frac{3}{P\kappa_0}(a_nD_5+d_n\xi k^2)A\\
&-\frac{n+3}{n+2}\frac{n\xi}{\kappa_0N_n}
 \left[\frac{\alpha(\alpha-1)At^{-2}}{-2-P/3}
       +\frac{(N_n-1)\kappa_0^2At^2}{2-P/3}\right].   \tag{R3}
\end{aligned}
\]
All three monomial powers have been retained. The denominators are nonzero for the stated \(P\). When \(\alpha=0\) or \(1\), the potentially nonsmooth first monomial is identically zero because of its displayed coefficient, not because negative powers were truncated.

For the next harmonic cosine, wall 1 gives the complete formula
\[
B_2=-nd_*A-b[nP_n[A]+(n+2)Z_1]-c_{2,0}-c_{2,1}.     \tag{R4}
\]
Here the two particular pairs are already fixed by (R1). In particular \(B_2\) is not omitted and contains the differentiated lower responses.

For a degree \(m_j\), define the second and third wall-expansion coefficients of an individual mode by
\[
\eta_{j,h}=\frac{m_j-\nu_h^2}{2},\qquad
\theta_{j,h}=\frac{\nu_h(3m_j-\nu_h^2-2)}{6}.
\]
They follow by expanding
\((1+u^2)^{j-h}(1+iu)^{\nu_h}\); the cosine \(u^2\) coefficient is \(\eta_{j,h}\), and the sine \(u^3\) coefficient is \(\theta_{j,h}\).
The second-wall multiplier of mode \(h\), after division by \(\sigma_n\), is \((-1)^h\).

These formulas give the following **complete \(S\)-independent second load**, with \(Z_2\) omitted at that row:
\[
\begin{aligned}
E_2^{(0)}={}&-\binom n3(b^3+f^3)A+(n+2)D_5Z_1\\
&+\eta_{1,0}(b^2+f^2)Q_n[A]
  +\eta_{1,1}(b^2-f^2)B_1\\
&+n(b+f)s_{2,0}+(n+2)(b-f)s_{2,1}\\
&-\frac{(\mathcal L_n(c_{2,0},s_{2,0}))_c}{6(n+3)}
 -\frac{(\mathcal L_{n+4}(B_2,0))_c}{2(n+5)}.        \tag{R5}
\end{aligned}
\]
The only additional \(S\)-dependent load is \(nSt^PA\). Thus the entire second amplitude is
\[
Z_2=-\frac{n+5}{n+4}(T_{n+4})_{\rm sm}^{-1}
                         [E_2^{(0)}+nSt^PA].         \tag{R6}
\]
Equations (R1), (R3), (R4), (R5), and (R6) specify every term of this inverse, including all derivatives of \(Z_1\). There is no unknown old amplitude on the right.

For completeness, after this inverse, the full first-wall shift at degree \(n+6\) is
\[
\begin{aligned}
U_{1,6}={}&n\varsigma A-\binom n3 b^3A
 +d_*[nP_n[A]+(n+2)Z_1]\\
&+b^2[\eta_{1,0}Q_n[A]+\eta_{1,1}B_1]\\
&+b[ns_{2,0}+(n+2)s_{2,1}+(n+4)Z_2].
\end{aligned}
\]
The last lower cosine is therefore
\[
B_3=-U_{1,6}-c_{3,0}-c_{3,1}-c_{3,2},\qquad Z_3=0
\]
when computing the source for the final unknown. All three particular pairs at \(j=3\) are fixed by (R1) with the full \(Z_2\).

One can now write the **whole final reference load**, including its \(S\)-independent part, without a long expanded differential polynomial:
\[
\begin{aligned}
E_3^{\rm wall}={}&
 -3\binom n3d_*(b^2+f^2)A+(n+2)St^PZ_1\\
&+2d_*\sum_{h=0}^{1}(b+(-1)^hf)\eta_{1,h}c_{1,h}\\
&+\sum_{h=0}^{1}(b^3-(-1)^hf^3)\theta_{1,h}s_{1,h}\\
&+D_5[ns_{2,0}+(n+4)Z_2]\\
&+\sum_{h=0}^{2}(b^2-(-1)^hf^2)\eta_{2,h}c_{2,h}\\
&+\sum_{h=0}^{2}(b-(-1)^hf)\nu_hs_{3,h},\\
E_3^{\rm bulk}={}&
 -\frac{(\mathcal L_{n+2}(c_{3,1},s_{3,1}))_c}{6(n+5)}
 -\frac{(\mathcal L_{n+6}(B_3,0))_c}{2(n+7)},\\
E_3={}&E_3^{\rm wall}+E_3^{\rm bulk}.                \tag{R7}
\end{aligned}
\]
The successive lines of the wall expression come from \(W_n,W_{n+2},W_{n+4},W_{n+6}\). In the \(W_n\) line, the factor three is the coefficient of \(b^2d_*\) in the cubic wall shift. All second derivatives of its leading sine on the rays vanish. The absent fourth shift is likewise a sine even derivative. The bulk projection retains frequencies \(n+2,n+6\); frequencies \(n,n+4\) have zero projection. This is a finite reconstruction of every lower state and every reference source term, not a definition based on the target obstruction formula.

## 10. The entire \(S\) response and the forced cosine cancellation

The \(S\) part of (R6) is
\[
Y=-\frac{3b_nS}{P\kappa_0}At^P,\qquad
b_n=\frac{n(n+5)}{n+4},\qquad
T_{n+4}Y=-b_nASt^P.
\]
This is the unique smooth response because its exponent relative to \(A\) is \(P\), while the normalized inverse has exponent \(2P/3\).

Put \(j=n+4\). In (R1), only the radial pair at mode \(j\) obtains an \(S\) part:
\((Q_j[Y],P_j[Y])\). The harmonic cosine is
\[
B_3^S=-jbY-\frac n2ASt^P-Q_j[Y].
\]
Using the **inhomogeneous** equation, rather than a homogeneous replacement,
\[
Q_j[Y]=\frac{jT_jY}{2(j+1)}-\frac{j\delta Y}{2}
       =-\frac n2ASt^P-\frac{j\delta Y}{2}.
\]
Thus \(B_3^S=j(\delta/2-b)Y=j\xi Y\). This verifies the author's delicate cancellation with the correct \(n/2\) coefficient and both wall signs. The second wall is paid by the very equation determining \(Y\).

It follows that the complete \(S\)-dependent degree \(n+6\) state, with the final free sine omitted only for source computation, is
\[
(X^2+Y^2)(P_j[Y]H_j+Q_j[Y]C_j)+j\xi YC_{j+2}.
\]
In (R7), its complete final contribution is
\[
E_3^S=jD_5Y+\frac{j\xi}{(j+1)(j+3)}
 [Y''+k^2Y+((j+1)(j+3)-1)\tau^2Y]
 +(n+2)St^PZ_1.                                    \tag{R8}
\]

There are no hidden \(S\) paths. The direct seventh-wall shifts of the radial \(P_n[A]H_n\) cancel between the equal seventh coefficients; cosine first derivatives are zero on both rays. A direct cubic/seventh shift of \(AH_n\) has its zero second derivative. In the bulk, the radial mode \(j\) has zero projection, while the harmonic cosine \(j+2\) supplies the displayed denominator. A second \(S\) factor would first act on the induced degree \(n+4\) amplitude with a further cost of six, reaching \(n+10\). Thus (R8) is the full \(S\) dependence, not just a linearized fragment.

## 11. Parity removes the retained non-\(S\) source; the \(k^2\xi\) normalization

At \(S=0\), every reference wall coefficient is constant in \(t\). The operator
\(D=\partial_t-\kappa_0tJ\) reverses tangential parity, so \(D^2+k^2\) preserves it. Wall substitution and the transverse inverse preserve parity. Each nonresonant Euler inverse preserves each integer monomial exponent; equivalently it commutes with reflection. Starting from \(A\), every coefficient in (R1)–(R7) that is independent of \(S\) therefore has parity \((-1)^\alpha\). In particular the full \(E_2^{(0)}\), its full inverse, and all their propagated cosine/radial states are retained in this induction.

The tested exponent is \(\alpha+P\), of opposite parity because \(P\) is odd. Hence the entire non-\(S\) contribution to the resonant coefficient is zero. This argument would fail if one inserted an arbitrary intermediate homogeneous constant; uniqueness of the two inverses is essential.

In (R8), the \(Y''\) and \(\tau^2Y\) powers are \(\alpha+P-2\) and \(\alpha+P+2\). The two offset terms of (R3), after multiplying by \(St^P\), have the same offsets. They cannot contribute to the coefficient at \(\alpha+P\). If any apparent negative unnormalized power occurs at a small \(\alpha\), its falling-factorial coefficient is zero. The Laurent powers have not otherwise been deleted.

The remaining coefficient before residue normalization is
\[
\frac{3S}{P\kappa_0}At^P
\left[
 ((n+2)a_n-(n+4)b_n)D_5
 +\left((n+2)d_n-\frac{(n+4)b_n}{(n+5)(n+7)}\right)\xi k^2
\right].
\]
The two exact differences are
\[
-2n,\qquad
\frac{n}{n+1}-\frac{n}{n+7}
=\frac{6n}{(n+1)(n+7)}.
\]
Multiplying by \(|\kappa_0|^{1/2}/(n\kappa_0)\), and using the coefficient of \(A=t^\alpha/|\kappa_0|^{1/2}\), gives
\[
\boxed{\mathrm{Ob}_n=
 \frac{S}{P\kappa_0^2}
 \left[-6D_5+\frac{18k^2\xi}{(n+1)(n+7)}\right].}     \tag{R9}
\]

This establishes the complete \(k^2\xi S\) term, including both contributions that differ by \(n/(n+1)-n/(n+7)\). The final denominator is \(\kappa_0^2\), so no sign assumption on \(\kappa_0\) was introduced. The argument uses arbitrary allowed \(P,n\); it is not rational interpolation from finite checks.

At \(P=\kappa_0=1\), \(D_5=0\), the \(n=2,8,14\) values are respectively \(2k^2\xi S/3,\ 2k^2\xi S/15,\ 2k^2\xi S/35\), as quoted in Part II §7. Those historical computational runs were not rerun or used as proof; these values follow by direct specialization of (R9).

## 12. Uniform finite-jet transfer: variable coefficients, inverse normalization, and every loss

Use the author's integer filtration \(F_r=t^rC^\infty\), including negative \(r\), on two-sided Laurent-smooth germs. It obeys
\[
\partial_tF_r\subset F_{r-1},\quad F_rF_s\subset F_{r+s},
\quad F_{r+1}\subset F_r.
\]
A geometric match through derivative order \(N\) means difference in \(F_{N+1}\), not merely \(F_N\).

From the hypotheses,
\[
\begin{aligned}
\tau-\kappa_0t&\in F_{N+1},&
\kappa-\kappa_0&\in F_N,\\
\delta+P\kappa_0/6&\in F_{N+1},&
\mu&\in F_{N-1},&
M&\in F_N.
\end{aligned}                                                   \tag{J1}
\]
The order \(N-1\) for \(\mu\) is necessary: the change of \(\kappa\) contributes one division by \(t\). Integrating from the fixed origin restores order \(N\), with no free primitive constant.

Normalize every state of an origin by its **same** actual generator \(h_n\), and reference states by \(h_n^0\). The initial normalized pair is exactly \((0,1)\) in both constructions. The logarithmic derivative satisfies
\[
\ell_n=\alpha_n/t-\kappa'/(2\kappa)-(n+1)\mu,\qquad
\ell_n-\alpha_n/t\in F_{N-1}.                        \tag{J2}
\]
This explicitly retains the variable indicial coefficients. Its constants can depend on \(n\), but its order cannot.

For each angular pair, the normalized derivative is
\(\partial_t+\ell_n-\tau J\). Denote actual and reference versions by \(D_n,D_n^0\). Then
\[
D_n:F_r\to F_{r-1},\quad
D_n-D_n^0:F_r\to F_{r+N-1}.
\]
Writing
\(D_n^2-(D_n^0)^2=D_n(D_n-D_n^0)+(D_n-D_n^0)D_n^0\)
shows
\[
D_n^2-(D_n^0)^2:F_r\to F_{r+N-2}.                  \tag{J3}
\]
In particular differentiating the coefficient difference loses one further order, and this loss is included.

For the frame multipliers, the coefficients of \(\rho,\beta,D\beta\) differ from their reference values by orders at least \(N+1,N,N-1\), respectively. Here \(D\beta\) contains second derivatives of \(x,y\) and first derivatives of \(\tau\); these are not treated as undifferentiated data. Inspecting **every** term of the displayed \(Q_0,\ldots,Q_6\), with at most two normalized derivatives, gives
\[
\widehat Q_a:F_r\to F_{r-2},\qquad
\widehat Q_a-\widehat Q_a^0:F_r\to F_{r+N-2}.        \tag{J4}
\]
The \(K_c\) and \(k^2\) terms cause no larger loss. Products of smooth geometric coefficients cannot worsen these conservative bounds.

The transverse inverses and all ray/projection denominators are constants in \(t\), so they preserve the filtration. A wall substitution is a finite polynomial in wall coefficients times a lower state; it hides no tangential differentiation. Its coefficient differences are in \(F_{N+1}\), so it preserves the claimed \(N\)-order improvement in a lower-state difference.

The normalized forced operators are
\[
A_\ell=\tau\partial_t+2\ell\delta,\qquad \ell=1,2.
\]
Their variable-coefficient inverses are the \(I_\ell\) of §4, not constant-coefficient inverses transplanted to the actual germ. For every integer \(r\), writing a load as \(t^rG\) shifts the Euler exponent to \(\ell P/3-r\), still nonintegral. Therefore
\[
A_\ell^{-1}:F_r\to F_r.
\]
Also
\[
(A_\ell-A_\ell^0):F_r\to F_{r+N};
\]
the \(\tau\) difference times \(Z'\) has order \(N+1+r-1=N+r\), while the \(\delta\) difference times \(Z\) has the better order \(N+1+r\).

For actual/reference loads \(g,g^0\) with difference in \(F_{r+N}\), their full solutions satisfy
\[
Z-Z^0=A_\ell^{-1}
 \{g-g^0-(A_\ell-A_\ell^0)Z^0\}\in F_{r+N}.         \tag{J5}
\]
This is the complete inverse stability step. It includes the variable normalization, every forcing term, and all Laurent powers; no hidden homogeneous constant or convergence assertion is needed.

Here is the entire conservative order induction, with every state divided by its leading generator:

| Pass | \(V_0\) | \(V_1\) | \(V_2\) | \(V_3\) | \(V_4\) | \(V_5\) | \(V_6\) | \(V_7\) | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Before first inverse | 0 | 0 | -2 | -2 | — | — | — | — | \(E_1/h_n\ge-4\) |
| After first inverse, before second | 0 | 0 | -4 | -4 | -6 | -6 | — | — | \(E_2/h_n\ge-8\) |
| After second inverse | 0 | 0 | -4 | -4 | -8 | -8 | -10 | -10 | \(E_3/h_n\ge-12\) |

For an explicit check of the possible worst path: the first \(Q_0V_2\) loses two orders, giving \(-4\); its inverse preserves \(-4\). Rebuilding \(V_4\) loses two to \(-6\), and \(Q_0V_4\) gives \(-8\) for the second load. Its inverse preserves \(-8\). Rebuilding \(V_6\) gives \(-10\), and the final \(Q_0V_6\) gives \(-12\). Odd sections inherit the worst preceding boundary order and do not incur an extra unlisted derivative. The other \(Q_aV_{j-2-a}\) terms are no worse; all remain in the source.

By (J4), wall polynomial differences, and (J5), the same induction gives an improvement by \(N\) for every actual/reference difference relative to its displayed bound. In particular,
\[
E_3/h_n\in F_{-12},\qquad
E_3/h_n-E_3^0/h_n^0\in F_{N-12}.                    \tag{J6}
\]
The scalar factors depending on \(n\), including angular frequencies and inverse denominators, do not change an integer order. Thus this is uniform **in required jet order** for every allowed \(n\), including \(n=2\); it is not an assertion of uniform numerical constants as \(n\to\infty\).

The actual/reference residue weights are
\[
\omega=t^{-P-1}e^{6M}/\kappa,\qquad
\omega^0=t^{-P-1}/\kappa_0.
\]
By (J1),
\[
\omega\in F_{-P-1},\qquad
\omega-\omega^0\in F_{N-P-1}.                       \tag{J7}
\]
There are two difference terms in the weighted load:
\[
\omega(E_3/h_n-E_3^0/h_n^0)
       +(\omega-\omega^0)E_3^0/h_n^0.
\]
The first has order at least \(-P-1+N-12\); the second has order at least \(N-P-1-12\). Both therefore lie in
\[
F_{N-P-13}=F_0\quad\text{when }N=P+13.              \tag{J8}
\]
Their \(t^{-1}\) coefficients vanish, so the entire actual residue equals the reference residue (R9).

This comparison treats the full possible weighted pole range, down to \(-P-13\). It does not silently discard excess negative powers. Constructed normalized states are allowed to be Laurent-smooth; when the source is an actual phase, its actual unnormalized states are smooth and uniqueness identifies them with the construction. Permitting a larger Laurent class for a necessary comparison creates no physical realization assumption.

No geometric derivative beyond the prescribed finite order is needed in this filtration argument. No wall coefficient above nine can reach the row, by the earlier normal-degree count. The large tested exponent \(\alpha_n+P\) in the unnormalized notation is paid by factoring the entire \(t^{\alpha_n}\) generator before counting losses; it does not force a tangential jet order growing with \(n\).

## 13. The original-pair contradiction and exact limitations

For each of the two actual distinct origins \(n,m\), the smooth final row requires the same finite-jet formula (R9) to vanish.

If \(\xi S\ne0\), subtraction gives
\[
\frac{18k^2\xi S}{P\kappa_0^2}
 \left[\frac1{(n+1)(n+7)}-\frac1{(m+1)(m+7)}\right]=0.
\]
This is impossible: \(k>0\), the prefactor is nonzero, and the positive denominator is strictly increasing for \(n\ge2\). No sign of \(\xi,S,\kappa_0\) was required. If \(\xi=0\), \(D_5\ne0\), and \(S\ne0\), every admissible origin already has a nonzero residue. These are exactly the parameter alternatives in the statement.

The proof is therefore a scoped exclusion for the original full-field pair. It retains the two original real phases and both actual walls; it does not prescribe independent amplitudes or sources, and it does not assume nonresonance of an obstacle. Higher resonant homogeneous freedoms cannot repair a failed earlier necessary row.

The reference germ is used only for a finite algebraic comparison. A bounded physical obstacle realizing that germ is not asserted or needed. The proof neither requires a straight arc in the actual finite-jet theorem nor forces actual curvature to vanish on a punctured neighborhood. Finite-order equality at one point cannot be replaced by small \(C^N\) error using this argument: the exact residue equality would be lost, and no all-origin stability estimate has been established.

General geometry lacking these exact jets, general denominator-three geometry, other angles, the nested branch, simultaneous flat twist/cubic behavior, and general N/X/CB/SC uniqueness remain outside the result.

## 14. Section coverage, gaps, and completion status

| Frozen proof portion | Reconstruction outcome |
| --- | --- |
| Part I §1 | Variable simple-zero conjugation, smooth inverse, arithmetic, and matching of both side constants checked. |
| Part I §2 | Full gauged operator, \(Q_0\)–\(Q_6\), both signed walls through nine, complete angular inverse, and \(n=2\) tags checked. |
| Part I §3 | Every pass, rebuilt lower state, raw residual factor, and forced transport normalization checked. |
| Part I §4 | Smooth/Laurent inverse agreement, residue shift, final-row necessity/sufficiency, and derivative residue checked. |
| Part I §5 | Ninth/eighth terms and both mixed fifth/seventh paths checked, including their unequal transport coefficients. |
| Part I §6 | Complete cubic fifth-wall cascade and its total-derivative cancellation checked. |
| Part I §7 | Low-origin constants, two actual origins, and the stated general-geometry limitation checked. |
| Part II §§1–2 | Exact reference scope, actual entrance, undivided operator, and all-origin arithmetic checked. |
| Part II §3 | All of \(Z_1\), including offset powers and \(k^2\), checked. |
| Part II §4 | Complete \(Z_2\), full \(S\)-response, forced cosine cancellation, and path completeness checked. |
| Part II §5 | Parity of every retained non-\(S\) state and exact normalized coefficient checked. |
| Part II §6 | Both physical origins and both parameter alternatives checked. |
| Part II §7 | Printed specializations agree with the proved formula; historical computation execution/provenance not independently audited and not relied upon. |
| Part II §§8–9 | Exact finite-jet statement, all variable coefficient losses, both full inverse bounds, pole table, both weight-error terms, and uniform \(N=P+13\) checked. |

**Substantive mathematical gaps found:** none.

**Required mathematical corrections:** none identified.

**Unchecked mathematical sections of B03:** none. Historical computational provenance and unused predecessor claims have not been independently re-verified; neither is needed for the proof reconstruction reported here.

**Authority boundary:** this favorable exposed-author report is advice only. B03 acquires no native acceptance, fact_id, submission authorization, novelty claim, or general-uniqueness coverage from it. Main retains the subsequent decision specified in the assignment, after this helper has exited and the complete report has been read.

All audit artifacts are confined to stages/20261013T170103Z/independent/B03/sub40. No author edit, fact submission, worker assignment, descendant/helper, model/account/Goal/Git change, external publication, or mathematical computation was performed.
