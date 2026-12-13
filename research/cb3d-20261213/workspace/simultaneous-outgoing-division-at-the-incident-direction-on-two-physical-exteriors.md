# Simultaneous division of the measured angular germ on two exteriors

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Let \(A,B\) be two such bodies, at first with no data assumption. Write \(E\) for the unbounded component of \(G_A\cap G_B\). Work at the fixed real \(k>0\). Let \(M\) be the space of scalar Helmholtz fields outgoing at infinity which have a single-valued continuation throughout \(G_A\) and a single-valued continuation throughout \(G_B\). More precisely an element is a pair \(s_A,s_B\) solving Helmholtz smoothly on the **open** exteriors, outgoing and agreeing on \(E\). There is no requirement of agreement in the bounded overlap components. Denote its common FF4 by \(F_s\); it determines both entries by Rellich and continuation. The auxiliary fields in \(M\) need not be scattering solutions or have any given regularity up to the walls.

For each piecewise smooth one-cycle \(\gamma\) in \(E\) null homologous in both own exteriors, take piecewise smooth two-chains \(T_A,T_B\) in the respective exteriors with \(\partial T_A=\partial T_B=\gamma\). Use complex homology, ordinary finite chains. Write
\[
    \omega_\theta(s) =
     -e^{-ik\theta\cdot x}(\nabla s+ik\theta s)\cdot n\,dS,\qquad
    P_T(s;\theta)=\int_{T_A}\omega_\theta(s_A)
                             -\int_{T_B}\omega_\theta(s_B).           \tag{1}
\]
These two-forms are understood via contraction with Euclidean volume, using each chosen orientation. They are closed. All patterns in (1) and \(F_s\) extend holomorphically to the affine complex unit quadric. An outward large sphere has period \(F_s\).

Let \(a\) be any point on the complex unit quadric, in particular \(a=d\), and \(m\ge1\) an integer. The following are equivalent.
* \(F_s\) and every \(P_T(s;\cdot)\) have vanishing Taylor coefficients in degrees below \(m\) at \(a\), using two local quadric coordinates.
* There are fields \(s_\alpha\in M\), \(\alpha\in\mathbb N^3,\ |\alpha|=m\), such that on the whole angular quadric
\[
            F_s(\theta)=\sum_{|\alpha|=m}
                           (\theta-a)^\alpha F_{s_\alpha}(\theta).    \tag{2}
\]
Equivalently the corresponding identity of fields with \(\theta\) replaced by \((ik)^{-1}\nabla\) holds on both complete exteriors, using the same pairs \(s_\alpha\). In particular the factors can be divided off without enlarging either excluded material in real continuation. For every neighborhood of either closed material each factor has a compact smooth equivalent source in that neighborhood. The sources in the two neighborhoods can differ.

When the closures meet, let
\[
   W=\ker\big[H_1(E;\mathbb C)\longrightarrow
                      H_1(G_A;\mathbb C)\oplus H_1(G_B;\mathbb C)\big].
\]
It suffices to take one choice of the chains for each cycle representing a basis of \(W\), in addition to the large sphere. For finite dimension \(b=\dim W\), the resulting \((1+b)m(m+1)/2\) scalar jet conditions are independent on \(M\). For \(W=0\) this is just the angular jet test. For strictly nested bodies \(W=0\) by the identity map on the larger body's exterior, with no topological restriction. With disjoint closures, \(M=0\).

For a pair of physical realizers of one original column \(F\), all these constructions apply to their scattered pair \(s\). The incident field is fixed and no other incoming waves are part of the measurement. In (1) the scattered pair may then be replaced by the true totals with the **same** \(P_T\). In particular, at \(a=d\), every \(h\in M\) can be written
\[
   F_h(\theta)=\frac{F_h(d)}{F(d)} F(\theta)
                   +\sum_{j=1}^3(\theta_j-d_j)F_{v_j}(\theta),
                       \qquad v_j\in M,                             \tag{3}
\]
if and only if for the indicated cycles
\[
                  F(d)P_T(h;d)=F_h(d)P_T(s;d).                      \tag{4}
\]
This is a restriction on operations that retain both exteriors. It does not force \(W=0\) or exclude a match.

## Proof

### Smooth forms on the two open sets

We first give the argument with arbitrary smooth coefficients, using all degrees of differential forms and the ordinary exterior derivative \(d_x\). Denote by \(X\) the complex of pairs of smooth forms in \(G_A,G_B\) agreeing on \(E\). Restriction and subtraction give a short exact sequence
\[
       0\longrightarrow X\longrightarrow
       \Omega(G_A)\oplus\Omega(G_B)\longrightarrow\Omega(E)
                                                   \longrightarrow0. \tag{5}
\]
Surjectivity uses extension by zero to the other components of \(G_A\cap G_B\), smooth since \(E\) is open and closed in this intersection, then a partition of unity on \(G_A\cup G_B\). In detail if \(\chi_A+\chi_B=1\) is subordinate to the cover, use \(\chi_B f\) on \(G_A\) and \(-\chi_A f\) on \(G_B\), extending each by zero where its factor has support away. All choices are on open sets. In particular no finite number of hidden chambers, transversality of walls or angle bound has been used.

On \(X\) the componentwise operator \(L=-\Delta-k^2\) is onto. For a given right hand side use surjectivity on arbitrary open sets of real Euclidean space for a constant-coefficient elliptic operator in smooth functions (the Malgrange surjectivity theorem, for example the formulation for \(P\)-convexity for supports in J. Bonet, *Parameter dependence of solutions of differential equations*, https://www.uv.es/functanalys/encuentros/2009/2009/Bonet.pdf). Solve first independently on the two open sets. Their difference on \(E\) solves the homogeneous equation. Any such difference can be realized as the restriction difference of **homogeneous** solutions on the two sets. Indeed extend it by zero over the hidden components and split by the partition above. Applying \(L\) to those two pieces gives equal right hand sides on the entire overlap, hence a smooth function on the union. Solve \(L\) there and subtract the same solution from both pieces. This proves the assertion by subtracting the resulting homogeneous corrections.

We recall the ordinary cohomology information needed from (5). For any one of our connected own exteriors \(G\), \(H^2(G)\) is one-dimensional, measured by the large sphere. When the closures meet, \(H^2(E)\) is likewise one-dimensional. To check the latter, the compact complement of \(E\) in real space is connected: the union of the two closed materials is connected, and every bounded complementary component has nonempty boundary in that union. Adjoining all those components preserves connectedness. Alexander duality in the compact three-sphere, adding the point at infinity to the compact complement, gives \(H_2(E;\mathbb C)\) of dimension one; only degree-zero Čech cohomology of that compact set enters. The large sphere is nontrivial by its index about a material point. The same reasoning applies to \(G\), and in degree three ordinary homology vanishes. We use de Rham cohomology and its integration pairing on the open manifolds. All algebraic duals here are over \(\mathbb C\). Restriction difference from the two \(H^2(G)\)'s onto \(H^2(E)\) is onto, so (5) gives \(H^3(X)=0\).

The group \(H^2(X)\) is measured by precisely the large sphere and the difference of fillings in (1), now integrating the two entries of any closed pair. In fact after testing the sphere to be zero the closed forms have individual primitives \(b_A,b_B\) of degree one. The remaining obstruction to equal primitives on \(E\) is the closed form \(b_A-b_B\) there modulo restrictions of closed one-forms on either side. Its pairing with \(\gamma\) is the difference of fillings by Stokes. Vanishing on \(W\) means this functional factors through the image in \(H_1(G_A)\oplus H_1(G_B)\), and extends linearly to that sum. Thus closed forms on the two sides remove the discrepancy in cohomology, by de Rham's theorem. The remaining exact discrepancy is removed by splitting its zero-form primitive by (5) and subtracting the two differentials. Conversely an exact pair clearly has all the stated integrals zero. These period coordinates are independent: a closed pair with nonzero sphere integral is given by the restriction of the unit monopole flux form about any point of \(\bar A\cap\bar B\). For arbitrary assigned periods on a basis of \(W\), extend the functional to \(H_1(E)\), take a closed one-form on \(E\) representing it, split by (5) and differentiate both parts. This gives exactly those periods with zero sphere value. Thus, fixing the fillings, these coordinates identify \(H^2(X)\) with \(\mathbb C\oplus W^*\).

If the two closed materials are disjoint, their joint exterior is connected. For example, each has connected exterior, so by Alexander duality each closed material has zero second Čech cohomology, as does their disjoint union. Removing the point at infinity from the connected open complement in the sphere preserves connectedness. The two members of an outgoing pair then glue to an entire outgoing solution, zero by uniqueness. Below we consider the case of intersecting closures.

### Division once

For the fixed \(a\) put \(z=k a,\ p_z=e^{iz\cdot x}\) and use the two operations
\[
       D=\sum_j dx_j\wedge(\partial_j-i z_j),\qquad
       C=-\sum_j \iota_{e_j}(\partial_j+i z_j).
\]
Here \(\iota\) is contraction. Then \(D=p_z d_x p_z^{-1}\), \(D^2=C^2=0,\ DC+CD=L\) by the exterior algebra relations and \(z\cdot z=k^2\). Both commute with \(L\). Write a scalar \(s\) as a top form \(\sigma=s\,dx_1\wedge dx_2\wedge dx_3\). If \(L\sigma=0\), then \(D C\sigma=0\); the ordinary closed pair \(p_z^{-1}C\sigma\) is the flux in (1). Integrating at a large sphere gives the outgoing normalization by Green representation, first for real directions, then on the complex quadric by holomorphic extension. The extensions are entire in the ambient wave vector in the integral formulas and the real sphere is totally real of maximal dimension. For the incident plane the corresponding form is closed on all of real space; the integral on the difference of the two chains is zero, as it is on the large sphere.

Suppose all periods at \(a\) are zero. Since \(H^3(X)=0\), write \(\sigma=D\beta\) with \(\beta\) a paired two-form, at first without an equation. The identity
\[
                         L\beta=C\sigma+D C\beta
\]
and vanishing of the periods give \(L\beta=D\lambda\) for a paired one-form \(\lambda\), by the description of \(H^2(X)\) and multiplication by \(p_z\). Solve \(L\eta=\lambda\) in \(X\) and put \(\beta'=\beta-D\eta\). Then \(D\beta'=\sigma,\ L\beta'=0\). Conversely any such primitive gives \(C\sigma=-D C\beta'\), hence zero periods.

One can take the primitive outgoing. On the common end cut \(\beta'\) off to zero inside a large sphere, retaining its values near infinity. Subtract the outgoing potential of \(L\) applied to this cutoff extension; the difference is an entire homogeneous solution \(\beta_0\). Thus \(\beta'-\beta_0\) is outgoing on the end. Since \(D\beta_0\) is entire and outgoing, using \(D\beta'=\sigma\) and outgoing differentiation, it vanishes. Subtract \(\beta_0\) on both open sets. All these decompositions work componentwise. Writing the outgoing two-form by contraction of a vector with volume now gives the decomposition by \(\partial_j-i z_j\). Absorbing constants \(ik\) gives exactly the multiplier normalization in (2).

Every single-point period vector is attained on the outgoing fields. Indeed, for any ordinary closed two-form pair \(\tau\), solve \(L\beta=p_z\tau\) in \(X\). Then \(\sigma=D\beta\) is homogeneous, and \(C\sigma=L\beta-D C\beta\) gives the prescribed flux class. Subtract the common entire part of \(\sigma\) at infinity as above. Its flux form is globally closed and has zero periods, so this changes none of them. In particular the cycle conditions are genuine additional obstructions when \(W\ne0\); a single scalar normalization of the FF4 cannot remove them.

### Higher angular jets

For \(s\in M\) let \(\Pi_\theta(s)\) denote the vector of all the selected periods including the sphere. The map \(T_j=(ik)^{-1}\partial_j\) preserves \(M\). We have exactly
\[
                            \Pi_\theta(T_j s)=\theta_j\Pi_\theta(s).
\]
Indeed differentiating the coefficients in (1) spatially in direction \(e_j\) gives \(\omega_\theta(\partial_j s)-ik\theta_j\omega_\theta(s)\). This Lie derivative of a closed pair is exact by Cartan's formula; the primitives by contraction agree on \(E\). The period equality follows, including on fillings separately ending at the same cycle.

Let \(R=\mathbb C[\theta_1,\theta_2,\theta_3]/(\theta\cdot\theta-1)\), acting by \(T_j\) since each field solves Helmholtz. Let \(\mathfrak m_a\) be the ideal generated by \(\theta_j-a_j\). We proved that the kernel of the period evaluation at \(a\) equals \(\mathfrak m_a M\). Suppose inductively that zero jets below degree \(j\) are equivalent to membership in \(\mathfrak m_a^j M\). Choose two ambient affine linear coordinates \(r_1,r_2\) vanishing at \(a\) whose differentials are a basis on its tangent space, for example two coordinate differences with remaining coordinate \(a_3\ne0\) after permutation. Modulo \(\mathfrak m_a^2\) every coordinate difference is their linear combination by the quadratic equation. Thus modulo \(\mathfrak m_a^{j+1}M\) any member of \(\mathfrak m_a^j M\) is
\[
                        \sum_{l=0}^j r_1^l r_2^{j-l}s_l.
\]
If the period jets vanish also at degree \(j\), the coefficient of each corresponding monomial gives \(\Pi_a(s_l)=0\). Thus each \(s_l\in\mathfrak m_a M\), proving the induction step. The converse is immediate from the multiplier law. All jets can be prescribed in order, correcting each homogeneous degree by this same sum and the surjectivity already proved at a single point. This proves the dimension assertion and (2). Equality of far patterns is equivalent to the field identity by Rellich and connectedness of each own exterior. For each factor one may place a compact source in any specified neighborhood of either closed material by cutting the field off to zero near that material with the whole transition in the neighborhood. No assertion of one common supporting distribution is used.

Finally the physical forward value is nonzero. The optical identity reads \(\Im F(d)=k\|F\|_2^2/(16\pi^2)\), and \(F\equiv0\) would force the plane to vanish on the wall. Apply the order-one test to \(h-F_h(d)s/F(d)\). This proves (3)–(4).

