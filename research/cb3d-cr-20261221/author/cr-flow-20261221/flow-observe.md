# Finite complex observations of the actual far-field difference can vanish on the same port sequence

This author proof extends YP1–YP7 in the port coefficient calculation. It uses the finite-parameter weighted port construction Z7 and the actual room limit \(S\cup\Omega\) of Z1–Z6. It imposes finite observations on the **true physical pair**, simultaneously with the exact reentrant conditions and the exact room doublet. The envelope still has a strict obstruction to every matching completion.

## FO1. Assertion

In addition to the countable list of seam tests in YP1, specify

* any countable list of complex distributions \(\ell_j\) on the observation sphere \(S^2\),
* any countable list of smooth complex functions \(b_j\) compactly supported in the open test face \(\Sigma\).

Write \(\chi_j=U_{A_j}|_\Sigma\) and \(\Delta F_j=F_{A_j}-F_{MA_j}\) in the FF4 convention. The port sequence of YP1 can be chosen with
\[
            \ell_l(\Delta F_j)=0,\qquad
            \int_\Sigma b_l\chi_j\,dS=0
                          \qquad(1\le l\le j).                         \tag{FO1}
\]
For example the first list may prescribe values and all finite jets in a running sequence of observation charts, or arbitrary angular moments. The equalities are complex, with no free incident amplitudes. Each finite member still has \(\Delta F_j\not\equiv0\). The exact conditions increase along distinct finite geometries.

Fix a finite stage and reduce the two lists by complex-linear dependence, restricting the first list to odd functions under \(M\) on the observation sphere. Equivalently replace every \(\ell\) by the odd distribution \(\ell^-(h)=\ell((h-h\circ M)/2)\), deleting dependencies among these. This does not change the constraints since the true difference is odd. Denote by \(q\) the total number of remaining observations of these two kinds.

## FO2. The physical transfer limit

Use \(\mathcal V\), \(g=g_1+i g_2\), \(X\), \(\mathcal R=g-p_1-i p_2\) and the collar and gap assumptions of YP1–YP2. Let \(T_0 f\) be the derivative into \(E\) on \(\Sigma\) of the outgoing solution \(W_f^0\) in \(E\) with trace \(f\) on \(\Sigma\) and trace zero on \(M\Sigma\). For each actual room \(Q\) the physical total \(U_A\) has precisely the form
\[
       U_A=Z+W_\chi^0\ \text{ in }E,\qquad
       U_A=v_\chi+\alpha_*^{-1}\sum_i c_i e_i\ \text{ in }Q ,
         \quad \chi=U_A|_\Sigma\in\mathcal V .
\]
Here \(v_\chi\) is orthogonal to the entire doublet in volume. Thus, in the notation of (YP3),
\[
     \int_\Sigma \chi p_i=0,\qquad
         (\Lambda_Q-T_0)\chi+\sum_i d_i p_i=\mathcal R ,
             \qquad d=(c_1,c_2)-(1,i).                                \tag{FO2}
\]
The estimate (YP4) holds with \(f=\chi\) and this one-sided exterior map. The proof is identical with the factor two removed from the flux and truncated exterior energy formulas. In particular
\[
            \|\chi\|_\mathcal V+\|v_\chi\|_{H^1(Q)}+|d|
                                 \le K\|\mathcal R\|_2 .
\]
The actual far-field difference is the value at \(\chi\) of the fixed bounded map
\[
          \mathcal F f=F_{W_f^0}-(F_{W_f^0}\circ M)
                              \quad\text{from }\mathcal V
                                         \text{ to }C^\infty(S^2).
\]
Boundedness in every angular seminorm follows from the exterior energy bound and the Green representation at a fixed large sphere with smooth parameter kernel. This also checks its action on arbitrary distributions on the compact sphere.

Let \(\Lambda_S f\) be the room-outward derivative on \(\Sigma\) of the Helmholtz solution in the fixed layer \(S\) with value \(f\) there and zero on the other walls. The first Dirichlet eigenvalue of \(S\) exceeds one, so this is a bounded map \(\mathcal V\to\mathcal V'\). Put
\[
                \mathcal V_0=\{f\in\mathcal V:\ \int_\Sigma f g_i=0,
                                                        \ i=1,2\}.
\]
For \(H\in\mathcal V'\) define \(K H=f\in\mathcal V_0\) by
\[
          (\Lambda_S-T_0)f+\sum_i d_i^0 g_i=H .                         \tag{FO3}
\]
Use linear distribution pairings, or conjugate the test in the variational form. The two conventions agree through the real pressure rows.

This solution is unique and bounded in \(\mathcal V_0\), and \(K\) maps \(\mathcal V'\) onto \(\mathcal V_0\). Indeed on the restricted test space \(\mathcal V_0\) the last two terms drop out. The imaginary part of the kernel equation paired against \(\bar f\) gives zero outgoing flux of \(W_f^0\), hence \(f=0\). For the Fredholm property, the real energy form is the sum of the layer and truncated exterior gradient energies minus both mass terms and the real exterior sphere term. Adding the two mass forms and the full sphere term gives a bounded form with real part the sum of the gradient energies. The layer gradient controls the trace norm by Poincaré on the layer with a nonempty zero side and the lift norm definition. The added forms are compact from \(\mathcal V_0\) to its dual by compact volume embeddings and interior smooth estimates at the enclosing sphere. The coercive form inverse and the Fredholm alternative prove solvability, and the residual functional annihilating \(\mathcal V_0\) is a linear combination of the two independent \(g_i\). Surjectivity follows by taking \(H=(\Lambda_S-T_0)f\). In particular \(K\) applied to smooth data supported compactly in the open face has dense range in \(\mathcal V_0\). Indeed such data are dense in \(\mathcal V'\), since any annihilator in the reflexive dual would be a \(\mathcal V\) function vanishing as a distribution on the open face.

Suppose a family of port approximations is chosen on a fixed compact parameter ball, with a fixed continuous finite-dimensional family \(H(c)\) of smooth compactly supported face data and numbers \(\epsilon_j\downarrow0\), so that
\[
               \mathcal R_j(c)=\epsilon_j H(c)+o_X(\epsilon_j)          \tag{FO4}
\]
uniformly. Take the port degenerations as in Z1–Z7, uniformly on the ball. In particular the room volume outside \(S\cup\Omega\) tends to zero and every compact subset of their interiors eventually lies in the rooms. The two bodies are separated. These choices are allowed also with changing targets in (FO4), by first fixing each finite affine family and requested accuracy, then choosing the port, window, web and rounding sizes sufficiently small for that stage. Only convergence of the sets and the fixed spectral gap are needed here.

For every fixed continuous linear observation \(L\) on \(\mathcal V\),
\[
              L(\chi_j(c))/\epsilon_j-L(KH(c))\longrightarrow0         \tag{FO5}
\]
uniformly. To prove it take any convergent subsequence of parameters \(c_j\to c\). The estimate following (FO2) gives boundedness of \(\chi_j/\epsilon_j\) in \(\mathcal V\), \(v_{\chi_j}/\epsilon_j\) in room energy and \(d_j/\epsilon_j\) in \(\mathbb C^2\). Extract weak limits of the first and last and denote them by \(f,d^0\). For the room part subtract the linear fixed-collar lift of the scaled trace and extend the difference by zero to a large ball. Its bounded energy gives a weak \(H^1\) limit supported on \(\bar S\cup\bar\Omega\), using compactness in \(L^2\) and vanishing additional volume. Thus the restriction of the difference limit to \(S\) has zero trace on its full boundary by Lipschitz regularity and the separation. Add back the weak lift limit there. The result has data \(f\) on \(\Sigma\), zero on the other sides and solves the homogeneous equation by compact interior testing. Hence it is exactly the layer solution defining \(\Lambda_S f\). The volume form paired with any fixed lift supported in the common collar therefore gives
\[
             \Lambda_{Q_j}(\chi_j/\epsilon_j)
                               \rightharpoonup\Lambda_S f
                                      \quad\text{in }\mathcal V' .
\]
Also \(p_{i,j}\to g_i\) strongly in \(L^2\). Passing to the limit in (FO2) after division by \(\epsilon_j\) gives the compatibility conditions and (FO3) with \(H=H(c)\). Uniqueness identifies \(f=K H(c)\). This proves (FO5) by subsequences and continuity of the limit map. No choice of a uniformly bounded operator inverse for high angular orders is involved.

## FO3. Independence of the far-field and face observations

Write \(\mathcal B f\in\mathbb C^q\) for the finite observations of \(\mathcal F f\) and the open-face moments of \(f\) after deletion of dependencies. We prove
\[
                    \mathcal B(\mathcal V_0)=\mathbb C^q .            \tag{FO6}
\]
For the far-field row use the bilinear identity, valid for each direction \(\omega\),
\[
         F_{W_f^0}(\omega)
             =\int_\Sigma f\,\partial_\nu Z(\cdot;-\omega)\,dS ,
\]
where \(Z(\cdot;-\omega)\) is the auxiliary fixed-envelope total with plane \(e^{-i\omega\cdot X}\) and the same outgoing sign. Indeed Green's identity with this total and \(W_f^0\) gives the boundary term in the direction into the exterior, while the outgoing parts have zero bilinear sphere pairing and the incident plane gives the FF4 coefficient from the sphere representation. In detail the sphere integral of \(W_f^0\partial_r Z-Z\partial_r W_f^0\) equals \(F_{W_f^0}(\omega)\), and the fluid-outward wall integral is the negative of the displayed face integral. The identity is valid for \(\mathcal V\) traces by the energy formula. Applying a sphere distribution to it is legitimate since the incident plane and the corresponding fixed exterior solution depend smoothly in all angular orders, including local \(H^2\) bounds and conormals at the right angle by G2.

Suppose a combination annihilates \(\mathcal V_0\). Let \(\ell\) be the corresponding linear combination of retained odd distributions and \(b\) the corresponding combined face test. Put \(Z_\ell=\ell_\omega(Z(\cdot;-\omega))\). It is odd under \(M\) in \(E\), by envelope symmetry and oddness of \(\ell\). The observation of the difference doubles the odd row. Thus
\[
            2\partial_\nu Z_\ell+b=d_1 g_1+d_2 g_2
                                      \quad\text{on }\Sigma
\]
for some complex constants, since the annihilator of \(\mathcal V_0\) is spanned by \(g_1,g_2\). On an open subpatch outside the compact support of \(b\), the field
\[
                  2 Z_\ell-d_1\Re Z-d_2\Im Z
\]
has zero Dirichlet and Neumann values. By boundary Cauchy uniqueness and continuation it vanishes in \(E\). The first summand is odd and the other two are even, so \(Z_\ell=0\). The entire plane superposition \(P_\ell(X)=\ell_\omega(e^{-i\omega\cdot X})\) is therefore outgoing on the full exterior of a large sphere, being the negative of the scattered part. The outgoing property for a distribution superposition follows from the fixed-sphere representation with the tested Cauchy data. An entire outgoing homogeneous solution is zero by the imaginary flux identity on balls and Rellich. Consequently \(\ell=0\). For example the distribution supported on \(S^2\) in \(\mathbb R^3\) defined by applying \(\ell\) to restrictions has Fourier transform \(P_\ell\), and Fourier inversion against Schwartz tests gives its vanishing. Restriction realizes every smooth sphere test by a smooth compactly supported extension.

The even-field relation now implies \(d_1=d_2=0\) by the pressure independence. Hence \(b=0\). The separate list independence proves the original combination trivial, proving (FO6). Only a bilinear adjoint calculation used the auxiliary planes. The physical experiment throughout has one fixed incident \(e^{iz}\).

By (FO6) and density from FO2 there is a fixed complex-linear map \(H_1:\mathbb C^q\to C_c^\infty(\Sigma;\mathbb C)\) with
\[
                            \mathcal B K H_1=\mathrm{Id}.
\]
Indeed the image of the smooth data is a dense linear subspace of a finite-dimensional space, so one can take preimages of the coordinate vectors.

## FO4. Common finite restoration

Use the \(m\) independent edge tests remaining from a finite stage of YP and their vector \(a\). Take the profiles \(H_\delta:\mathbb C^m\to C_c^\infty(\Sigma)\) of (YP7), so that
\[
       \mathcal T H_\delta=\mathrm{Id},\qquad
                \|H_\delta\|_{\mathbb C^m\to L^2}\le C_m\delta^{1/6}.
\]
On the closed Euclidean unit ball in \(\mathbb C^m\times\mathbb C^q\), with parameters \(c=(u,v)\), choose
\[
                    H(c)=H_\delta(u)+\eta H_1(v),\qquad \eta>0 .
\]
First choose \(\eta\) small, then \(\delta\) small, as detailed below. These are fixed positive numbers at this finite stage. Apply the weighted port construction to the affine targets \(g-\epsilon_j H(c)\) with arbitrarily small \(\epsilon_j\downarrow0\), achieving uniform error \(o(\epsilon_j)\) in \(X\) and the geometric choices of (FO4). The uniform threshold of YP is met for sufficiently late members.

The vector of the actual physical observations is \(\mathcal B\chi_j(c)\). By (FO5),
\[
  \left|\frac{\mathcal B\chi_j(c)}{\epsilon_j\eta}-v\right|
      \le C\eta^{-1}\delta^{1/6}+o(1)
\]
uniformly. Here \(K\) is bounded on \(L^2\) into \(\mathcal V\), since \(L^2\hookrightarrow\mathcal V'\). On the same parameter ball (YP6) gives
\[
     \left|\frac{a(Y_j(c))}{\epsilon_j}-u\right|
          \le C'\eta+C''\delta^{1/6}+o(1).
\]
The \(\eta\) term includes the fixed \(\mathcal T H_1\) and the ordinary \(L^2\) cost of \(H_1\). All three constants are independent of \(\eta,\delta\) under the stated threshold. The little-oh terms are for fixed \(\eta,\delta\). Choose \(\eta\) then \(\delta\) so each bound is strictly below \(1/3\) for late members. If either list is empty omit its coordinates and terms.

Subtract the two normalized actual observation vectors, in the order edge then physical, from the identity map of the parameter ball. This gives a continuous self-map by the two estimates, the port chart continuity and the continuity of each actual exterior inverse at each finite geometry. The edge coefficient dependence follows from (F3) on a fixed collar. Brouwer yields a common zero of both observation vectors. Choosing a sufficiently late member also ensures any prescribed positive tolerance for \(\|\mathcal R\|_X\), the port cost lower bound and the scale and geometry choices for the prescribed finite stage.

Repeat for the first \(j\) rows of each list, with tolerances decreasing to zero. Restore the deleted dependencies by linearity. This proves (FO1) jointly with (YP1) and the other port conclusions. The physical difference is nonzero by the fixed housing exclusion while the finite observations vanish exactly. Hence even the simultaneous increasing exact observations, reentrant constraints and the true full doublet are consistent with diverging geometric cost. They do not imply a single admissible limit with equality in all directions.
