# Proposition 410. A rational change of axial position on even a small fluid patch is a translation

## statement

Use coordinates \((b,t)\in d^\perp\times\mathbb R\). Let \(f=e^{-ikt}U_D\) in the connected true own exterior of any original body. On an open product box there, let
\[
                 z=P(b,t), \qquad P_t\ne 0,
\]
where \(P\) is a real rational function of \(t\) with smooth real coefficients depending arbitrarily on \(b\), with finite degree bound and denominator nonzero on the box. Suppose the field defined there in the new coordinates by
\[
                  \widetilde U(b,P(b,t))=e^{ikP(b,t)} f(b,t)
\]
satisfies the free Helmholtz equation. Then \(P(b,t)=t+c\) for a real constant \(c\). The hypothesis is local and also applies with the two physical fields interchanged if the opposite change is rational. Only two derivatives of the coefficients are needed.

The known transverse shifts of a real quadrature in native 69-AP12–13 do not include this variable complex modulation of the actual wave or a general rational motion of each track.

## proof

Write \(H=f_t,\ R=P_t,\ p_0=\nabla_b P,\ Q=(1+|p_0|^2)/R-R\). The reduced equation is \((\Delta+2ik\partial_t)f=0\). In the new variables the derivatives are \(R^{-1}\partial_t\) and \(\partial_{b_i}-(p_{0i}/R)\partial_t\). Subtract the old equation and multiply by \(R\). At \(H\ne0\) the result is
\[
 -2p_0\cdot L+Q D-\Delta_b P+
       2p_0\cdot\nabla_b R/R-(1+|p_0|^2)R_t/R^2+2ik(1-R)=0,
 \qquad L=\nabla_b H/H,\quad D=H_t/H .                         \tag{410.1}
\]

We first justify using (410.1) on **both** distant ends at the given \(b\), even if a solid lies between the patch and an end. After multiplying by \(H\) and clearing rational denominators the equation is a linear combination of a finite list
\[
         t^j H,\quad t^j H_t,\quad t^j\partial_{b_i}H
\]
with coefficients depending only on \(b\). Form the matrix of all their longitudinal derivatives, with the undifferentiated list as first row. Every finite minor is real analytic in the connected true exterior. Let the maximum rank be \(r\), and fix a nontrivial \(r\)-row minor. For any fixed \(b\), the row span is constant along a connected interval in the exterior by one-variable analytic continuation of each scalar relation. For almost every \(b\) in the given box its rank there is \(r\), by nonvanishing of the chosen minor almost everywhere and Fubini. For the same full-measure set, reduced if necessary, this is also true in fixed positive and negative remote boxes over the same bounded base.

The two remote row spans are equal. Indeed, a relation using any \(r+1\) rows drawn from both remote ends is tested by the corresponding minors on the whole transverse plane, keeping the remote heights fixed beyond a ball containing the body. All these minors vanish for large \(|b|\), where the line is unobstructed, so they vanish everywhere. To compare with the local box, fix remote rows at a single positive height and take other rows at the variable local point \((b,t)\). Every such \(r+1\) minor is analytic throughout the own exterior and vanishes for large \(|b|\), hence identically. If \(r\) is the number of columns, the rank assertion alone suffices. This proves coincidence of the row spans almost everywhere, and consequently the polynomial identity with the **original coefficients at that base point** on both ends. By continuity it holds everywhere in the box's base after clearing denominators. This argument never continues \(P\) in the transverse coordinates through an unknown wall.

Here are the end expansions used below. The outgoing single layer on the compact smooth wall, expanded in reciprocal radius with its positive square root on the respective end, gives
\[
 e^{-ikt}s_D(b,t)=t^{-1} \sum_{j\ge0}a_j(b)t^{-j}\quad(t\to+\infty),
 \qquad
 e^{-ikt}s_D(b,t)=e^{-2ikt}t^{-1}\sum_{j\ge0}a^-_j(b)t^{-j}
            \quad(t\to-\infty).
\]
They converge with derivatives locally in \(b\), with polynomial coefficients. The first forward coefficient \(a=F(d)/(4\pi)\) is nonzero by the optical identity and nonzero scattering (otherwise the plane would vanish on the wall). On the negative end at least one polynomial is nonzero by analyticity and nonzero scattering. On a dense open base set the first such polynomial is nonzero, so \(D=-2ik+O(1/t),\ L=O(1)\) there. On the positive end \(H=-a t^{-2}(1+O(1/t))\), hence \(D,L=O(1/t)\).

Work first on open bases where all necessary degrees and leading orders of the rational functions are constant. Splitting off the interiors where a leading coefficient vanishes identically and disregarding boundaries of such zero sets is legitimate since the finite splittings leave a dense open set. Suppose \(P\) is bounded at infinity. Then \(p_0,\Delta_bP\) are bounded, \(R\to0\), \(\nabla_b R/R=O(1)\), \(R_t/R=O(1/t)\), and \(|Q|\to\infty\). The negative end of (410.1) divided by \(Q\) is impossible. For \(P\sim a_*(b)t^n,\ n\ge1\), on a patch with \(\nabla_b a_*\ne0\), \(Q\) has exact order \(n+1\), whereas all terms except \(QD\) on the negative end have order at most \(n\). Thus \(a_*\) is locally constant. Now \(Q,p_0=O(t^{n-1})\). Taking the imaginary part on the positive end leaves \(2k(1-R)=O(t^{n-2})\). This gives \(n=1,\ a_*=1\). The constant-order real equation gives
\[
              P=t+g(b)+\sum_{j\ge1}g_j(b)t^{-j},\qquad
              \Delta_b g=0 .                                      \tag{410.2}
\]

For clarity, we give the needed high transverse degrees of the forward coefficients. Put \(u=ik|b|^2/2\). For \(j=1,2,3\), \(a_j/a\) has degree at most \(2j\), highest homogeneous part \(u^j/j!\), and next part \(u^{j-1}C_*\cdot b/(j-1)!\) for a fixed complex vector \(C_*\). Indeed in the kernel with source \(y=(y',y_3)\) the phase correction after the constant term \(-ky_3\) begins with \(ik|b-y'|^2/(2t)\). At orders \(t^{-l}\), \(l\ge2\), the exponent has transverse degree at most \(l+1\), and at order two at most two by the square-root expansion. The reciprocal distance after factoring \(1/t\) has degree at most \(l\) at order \(l\), at order one only a constant. Thus only powers of the first phase term contribute to the top two degrees, giving the assertion after integration. Translate \(b\) by a real constant so that the linear coefficient of \(a_1/a\) becomes real, denoted by \(C\). This preserves the equation and the two-degree assertion. With
\[
       L=\sum_{j\ge1} L_j t^{-j},\qquad D=-2/t+\sum_{j\ge2}D_j t^{-j},
\]
we have
\[
 \begin{split}
 L_1&=2C+2ik b,\quad D_2=-2a_1/a,\quad
       \Im D_2=-k|b|^2+\mathrm{constant},\\
 \Re L_2&=\tfrac12 k^2|b|^2 b+\text{terms of degree at most two},
       \qquad \deg\Im L_2\le2,\\
 \Im L_3&=-\tfrac14 k^3|b|^4 b+\text{terms of degree at most four}.
 \end{split}                                                       \tag{410.3}
\]
In fact the top degrees in \(\log(H/(-a t^{-2}))\) are the coefficients of
\(u/t+\log(1+u/t)=2u/t-u^2/(2t^2)+u^3/(3t^3)+\cdots\).

Put \(r=|b|,\ E=b\cdot\nabla_b\), and work on a local polar rectangle \(r>0\). The imaginary part at \(t^{-1}\) gives \(Eg=0\), so harmonicity implies \(g=A\arg b+B\) on the rectangle. At orders \(t^{-1}\) real and \(t^{-2}\) imaginary, respectively, we obtain
\[
 \Delta_b g_1=-4C\cdot\nabla_b g-2|\nabla_b g|^2,\qquad
 2k(1-2E)g_1=2\nabla_b g\cdot\Im L_2-|\nabla_b g|^2\Im D_2.
\]
The right side of the second equation is a finite sum of integer powers of \(r\) with periodic trigonometric polynomial coefficients. Thus \(g_1\) is a sum of those powers with such coefficients plus \(r^{1/2}\) times an angular function. Taking the coefficient at power \(-2\) in the first equation, the second angular derivative of the periodic degree-zero coefficient must equal \(-2A^2\). The identity on the angular interval is an identity of trigonometric polynomials, so integration over a whole period gives \(A=0\). In particular no assumption about full physical annuli is required.

Remove the additive constant \(g\). If a negative power remains, let \(h=g_m\), \(m\ge1\), be the first nonzero coefficient on a smaller open base. Set \(p_*=m/2\). At order \(m\) real and \(m+1\) imaginary, (410.1) gives
\[
                         \Delta_b h=0,\qquad Eh=p_* h .
\]
The imaginary equation at order \(m+2\) is
\[
         2k(m+1-2E)g_{m+1}=2\nabla_b h\cdot\Im L_2.
\]
It gives a finite sum of radial powers of degree at most \(p_*+1\) for \(g_{m+1}\), including the free homogeneous term of degree \(p_*+1/2\). Here degree means a power of \(r\) with an angular coefficient. The imaginary equation at order \(m+3\) is
\[
  2k(m+2-2E)g_{m+2}
   =2\nabla_b h\cdot\Im L_3+2\nabla_b g_{m+1}\cdot\Im L_2
                       -[Q\Im D]_{m+3},
\]
where brackets denote a coefficient in \(1/t\). Since \(Q=O(t^{-m-1})\) with leading coefficient \(2m h+{\bf1}_{m=1}|\nabla_b h|^2\), the last term has degree at most \(p_*+2\). By (410.3) the top power \(p_*+4\) on the right equals \(-k^3p_* r^4 h/2\). The Euler equation therefore fixes the term of this degree in \(g_{m+2}\) to be
\[
                              k^2p_* r^4 h/24 .
\]
All other powers are lower, even allowing a logarithm at the homogeneous degree \(p_*+1\).

On the other hand, at order \(m+2\) in the real equation the term of degree \(p_*+2\) in \(\Delta_b g_{m+2}\) is \(-k^2p_* r^2h\), from \(-2\nabla_b h\cdot\Re L_2\). Indeed \(\nabla_b g_{m+1}\cdot\Re L_1\) has degree at most \(p_*\), and the contributions from \(QD,\ p_0\cdot\nabla_bR/R,\ (1+|p_0|^2)R_t/R^2\) at this order have degree at most \(p_*\). But \(\Delta_b(r^4 h)=8(p_*+2)r^2h\), giving the opposite sign. The powers and powers times a logarithm used here are independent on every open radial interval by setting \(r=e^s\). This contradiction eliminates all negative powers.

Consequently \(P=t+\mathrm{constant}\) locally on the dense set of regular bases. On the original box continuity gives \(P_t=1,\ \nabla_bP=0\) everywhere. This proves the claim.

# Proposition 411. A single real quadrature with a fixed real exponential weight

## statement

In Proposition 410 one can replace the complex demodulated track \(f\) by the single real track
\[
              a(b,t)=e^{\lambda t}\Re(\alpha U_D(b,t)),
              \qquad \lambda\in\mathbb R\setminus\{0\},\quad
                     \alpha\in\mathbb C\setminus\{0\}.
\]
Here the requirement is that \(\widetilde u(b,P(b,t))=e^{-\lambda P(b,t)}a(b,t)\) solve the real Helmholtz equation locally. The conclusion is again \(P=t+c\).

## proof

The scalar track solves \((\Delta-2\lambda\partial_t+k^2+\lambda^2)a=0\). Use the derivation and notation of (410.1), before division by \(H\), now with \(H=a_t\) and \(2ik(1-R)\) replaced by \(-2\lambda(1-R)\). The relation transfers to the positive end by the same polynomial row proof. There we can use the complex field \(H=\alpha\partial_t(e^{\lambda t}U_D)\) in place of the real derivative. Indeed after clearing denominators and dividing by \(e^{\lambda t}\), the known real relation says the real part of \(e^{ikt}\) times a convergent Laurent series in \(1/t\) with finite principal part vanishes. Looking at the first nonzero order on two sequences of axial phases a quarter turn apart shows the whole series vanishes. This uses the actual forward expansion. For this complex \(H\) we have
\[
        H=\alpha(\lambda+ik)e^{(\lambda+ik)t}(1+O(t^{-1})),\quad
        L=O(t^{-2}),\quad D=\lambda+ik+O(t^{-2}),
\]
since the first outgoing coefficient is independent of \(b\).

The imaginary part consequently gives \(Q=O(|p_0|/t^2)\), with the bound pointwise for each base. Work on regular bases as in Proposition 410. Bounded \(P\) is impossible, and if \(P\sim a_*t^n,\ n\ge1\), a nonzero gradient of \(a_*\) would make \(Q\) have order \(n+1\). Thus \(a_*\) is locally constant and \(p_0=O(t^{n-1})\). If \(n>1\), the real term \(-2\lambda(1-R)\) has exact order \(n-1\). Every term other than this and \(-\Delta_bP\) has order at most \(n-2\): in particular \(2p_0\cdot\nabla_bR/R=O(t^{n-2})\). Write \(P=a_*t^n+g(b)t^{n-1}+O(t^{n-2})\). The leading imaginary and real conditions give
\[
                    |\nabla_b g|^2=n^2 a_*^2,\qquad
                    \Delta_b g=2\lambda n a_* .
\]
These are incompatible. A function with constant Laplacian is smooth locally by harmonicity after subtracting a quadratic polynomial, and taking the Laplacian of the squared gradient gives \(2|\nabla_b^2g|^2=0\).

For \(n=1\) the corresponding conditions on the constant term \(g\) are \(1+|\nabla_b g|^2=a_*^2\) and \(\Delta_b g=2\lambda(a_*-1)\). Thus \(a_*=1\) and \(g\) is constant. If \(h(b)t^{-m}\) is the first remaining term, \(m\ge1\), then \(Q=O(t^{-m-2})\) gives \(2m h+{\bf1}_{m=1}|\nabla_b h|^2=0\). The real equation at order \(m\) gives \(\Delta_b h=0\). Taking the Laplacian of the first identity when \(m=1\) forces \(h\) affine, hence zero by the same identity. This eliminates every tail and proves the assertion by continuity. The real weight here is solely a choice of recorded scalar, with no change of the incident field.

# Proposition 412. Mutually singular axial records of the two entire upper caps for every transverse direction

## statement

Assume that two distinct original bodies \(A,B\) have identical FF4. Choose any unit \(n\perp d\) and put \(h=\max_{\bar A\cup\bar B} n\cdot x\). For some \(\delta>0\) the strip \(S=\{n\cdot x>h-\delta\}\) has disjoint closed materials relative to \(S\). Use either
\[
       v_j=e^{-ikt} U_j,\qquad\text{or}\qquad
       v_j=e^{\lambda t}\Re(\alpha U_j)
       \quad(\lambda\ne0\text{ real},\ \alpha\ne0),
       \qquad x=b+td,\quad b\perp d .
\]
Define \(\Xi_j=(b,v_j,|\partial_t v_j|)\). Then the two positive finite measures
\[
              (\Xi_A)_*(1_{S\cap B}\,dx),\qquad
              (\Xi_B)_*(1_{S\cap A}\,dx)                          \tag{412.1}
\]
are mutually singular. At least one is nonzero. The measures give zero mass to zero values and to zero speeds. No separation of the two silhouettes in the transverse plane is required.

More generally, in that strip no open set inside either material can be paired to an open set in the other material over the same transverse base with the same recorded values by any rational change of axial position as in Propositions 410–411. These conclusions apply to every direction \(n\) in the transverse circle, including tied supports, with a common sufficiently small \(\delta\).

## proof

By the complete entrance theorem in reference 27 (native fact e069ec44db95bf21), for two smooth compact connected one-sided original walls with equal prescribed-plane columns, an accessible contact on the unbounded common-fluid boundary with equal outward normals forces identical bodies. There is no common material-closure point at height \(h\), since both normals would equal \(n\) and the outward ray is above the materials. By compactness the closed materials in a thin strip are disjoint. On all their wall points in the strip the outward normals have positive dot product with \(n\). Both facts are uniform in \(n\) by subsequences on the compact circle and continuity of the support function. Every fluid point in that strip escapes along \(+n\) in the same own fluid, since a first wall hit would require nonpositive normal component. The joint liquid there therefore belongs to the unbounded joint exterior. In particular (412.1) uses genuine fluid fields through each opposite cap. At least one cap has nonempty interior by definition of \(h\).

Suppose \(v_A(b,t)=v_B(b,P(b,t))\) on paired open patches as in the more general assertion. Propositions 410 and 411 apply to the indicated physical field of \(A\), whose transformed wave is supplied by \(B\). Thus \(P=t+c\). This identity of values propagates by analyticity throughout the intersection of the two shifted **own** fluids in the strip. In fact each paired fluid point reaches the open half-space above \(h\) along \(+n\), unchanged in height by the shift parallel to \(d\). There is no use of continuation across a buried joint wall. In the weighted real case divide by \(e^{\lambda t}\) and let the transverse distance go to infinity at fixed \(t\), giving
\[
              \Re(\alpha e^{ikt})
                       =e^{\lambda c}\Re(\alpha e^{ik(t+c)})
\]
for all \(t\). Equality of amplitudes gives \(c=0\). In the complex case subtract the constant incident contribution. On the half-space above \(h\) the two scattered fields agree after translation and multiplication by \(e^{-ikc}\). Taking far fields gives \(F(\theta)=e^{ikc(\theta\cdot d-1)}F(\theta)\) for \(\theta\cdot n>0\). Nonzero analytic scattering gives \(c=0\) here too. Disjointness of the materials in the strip now contradicts the pairing.

For the singularity assertion, neither \(v_j\) nor \(\partial_t v_j\) vanishes identically on any open own-fluid set by the forward expansions in Propositions 410–411 and analyticity. Hence their zero sets are null. At a potential common image with both velocities nonzero choose a real linear functional \(\ell\) on the value plane, from a countable dense set, nonzero on both velocity vectors. For real values take the identity. Cover by countably many analytic inverse charts for \((b,\ell(v_j))\). In these coordinates the remaining value components and the speed are analytic graphs, and the projected volume measures are absolutely continuous. If the measures in (412.1) are not mutually singular then some pair of charts has overlap of positive measure in these coordinates. Indeed one may restrict first to a pair of inverse charts with nonzero overlapping image measure, or use the countable union over all admissible chart pairs of their common graph sets. A graph intersection of zero projected volume has zero measure from either of the two charts. If all chart pairs have this property, the preimage in any one regular source chart of the union of opposite images is null, using the common choices of \(\ell\) locally. Analyticity on connected subcharts therefore forces identical graphs on a nonempty open set in the nonsingular-overlap case.

The resulting change \(t\mapsto P(b,t)\) satisfies \(v_A=v_B\circ P\) at fixed \(b\), with equal nonzero speed. Differentiation gives \(|P_t|=1\), hence \(P=\pm t+g(b)\) locally. This is already excluded above. This proves mutual singularity without assuming injective tracks, finitely many line intersections, or nonvanishing pressure on a supporting generator.

# Proposition 413. A single mixed value without derivatives distinguishes the cap intervals line by line

## statement

Use the same strip and bodies as in Proposition 412. There is one real-analytic Helmholtz wave \(U_*\) in the **full strip**, agreeing with both true fields wherever they are defined there. Choose a sufficiently small nonzero complex \(c\) and put
\[
                 V=p+cU_*,\quad p=e^{ikt}.
\]
For **every** transverse base \(b\) in this strip the curve \(t\mapsto V(b,t)\) is an immersion and is one-to-one outside a countable set of real parameters. In particular in (412.1) one may replace both \(\Xi_j\) by \((b,p+cU_j)\). Even for individual lines, the positive value measures from the two cap intervals are mutually singular, with arbitrary absolutely continuous positive weighting on the line. All \(c\) in a sufficiently small punctured disk work simultaneously, and no derivative measurement enters the labels. This is a mathematical combination of the known incident and the actual field.

## proof

Proposition 412 showed that the two open own exteriors cover the strip and agree on every overlap in it. This gives \(U_*\), analytic because the free equation holds locally on this cover. The field and its first derivatives are bounded uniformly using the two smooth physical fields, including on their bounded portions. Along every line the positive and negative far expansions are those of their common outgoing end.

For \(|c|\) small enough the field is nonvanishing and the lift
\[
      \phi(b,t)=kt+\Im\log(1+c e^{-ikt}U_*(b,t))
\]
with the logarithm near one has \(\partial_t\phi>k/2\). Thus \(\phi\) is an increasing analytic coordinate onto the whole real line at each \(b\). Write \(V=R_b(\phi)e^{i\phi}\). The positive analytic function \(R_b\) has limits \(|1+c|\) at both ends, and is not constant for any \(b\). Indeed on the negative end,
\[
        e^{-ikt}U_*(b,t)=1+e^{-2ikt}\big(A_b t^{-j}+O(t^{-j-1})\big)
\]
for some \(j\ge1,\ A_b\ne0\). If the whole convergent series vanished at this base, \(U_*=p\) on this entire line by real analyticity. That contradicts the positive-end coefficient \(F(d)/(4\pi)\ne0\). The cross term with \(\overline{1+c}\,c A_b\) in \(|V|^2\) has nonzero leading oscillation. This proves nonconstancy.

For each nonzero integer \(m\) the function \(R_b(\phi+2\pi m)-R_b(\phi)\) has only isolated zeros, since a periodic function with the specified end limit would be constant. Their countable union contains every possible repeated parameter in these coordinates. Hence disjoint axial sets have mutually singular push-forwards of absolutely continuous measures. The same holds simultaneously with \(b\) recorded: the images of open cap sets are countable unions of compact sets, and on each line the common images have only countably many preimages, so their full inverse images have zero volume by Fubini.

In particular, if the two complete zero-extended fields are used instead, between them the common fluid parts cancel. In a cap where one field is extended by zero its recorded values lie on the unit circle. The true mixed values meet that circle on at most countably many parameters on each line, by nonconstancy and analyticity. Thus deleting the unit circle in the compact difference of value measures retains both cap measures in full. The remote data give the common analytic curve in the strip by continuation, without marking the parts which either material replaces by the unit circle.

# Proposition 414. Strict transit delay with exact total on the whole omitted fluid

## statement

In an original equal-data comparison take one own exterior \(G\), its true unit-plane total \(U\), and the unbounded joint exterior \(E\). Let \(W=G\setminus\bar E\), assumed nonempty, or any component thereof. No identification of actual fluids on the two sides of a hidden chamber is needed. Write \(t=d\cdot x\) and for any sufficiently small nonzero complex \(c\) define
\[
         V=p+cU=\rho e^{i\phi},\quad
         \phi=kt+\Im\log(1+cU/p),\quad b=\nabla\phi,\quad J=\rho^2 b .
\]
Use the time variable \(s\) in \(\dot x=b(x)\), with entry point \(x\), first exit \(y\), time \(T\) and entry flux \(d\mu=|J\cdot n_W|dS\) where \(J\cdot n_W<0\). Almost every such transit has
\[
 \begin{split}
 0<T-\frac{d\cdot(y-x)}{k}
    &=\frac1{k^2}\int_0^T |b(x(s))-kd|^2\,ds,\\
 \int_{\rm entries}\left(T-\frac{d\cdot(y-x)}{k}\right)d\mu
    &=|c|^2\int_W |U|^2 dx .                                    \tag{414.1}
 \end{split}
\]
The same total times \(k^2\) equals \(\int_W|\nabla\rho|^2\). In particular all orders above two cancel in the flux-weighted total even though the paths and end points vary.

There is also a line comparison in the transverse support strip of Proposition 413. On a line of base \(u\) put \(z=\phi(u,t)/k\) and \(T_u(z)\) for the inverse axial position. This increasing change fixes every wall endpoint and preserves every cap interval \(I\). On **each** such interval
\[
        \int_I \left(\frac{k}{\phi_t}-1\right) dt
               =\int_I \frac{(\phi_t-k)^2}{k\phi_t}\,dt >0.       \tag{414.2}
\]
The corresponding straight-line delay densities pushed onto the mixed values on the two sets of opposite caps are mutually singular, using the positive integrand on the right.

## proof

The true \(U\) is smooth on its full own fluid side and vanishes on the complete frontier of \(W\). At a frontier in the own fluid this follows by equality on \(E\) and the other hard trace. At the own wall it is immediate. In particular \(U|_W\in H^1_0(W)\) by cutting it off at small modulus as in Proposition 305. By reference 27 the exposed boundary of a distinct pair is either one complete smooth wall in strict inclusion, or smooth faces meeting along finitely many transverse smooth circles. In \(G\) all finite boundary of \(W\) is part of this exposed boundary. At the own wall away from those circles either a whole local fluid side belongs to \(W\), or that wall point is absent from its frontier. Indeed in a sufficiently small own-wall chart missing the closure of \(E\) the former holds. A point of the own wall incident to \(E\) but not the other wall has local fluid side in \(E\). Thus the required boundary decomposition has smooth sides and the possible exposed seams. More explicitly, near a transverse exposed point the own exterior is a half-neighborhood and removing the closure of the common exterior wedge leaves the wedge inside the opposite material. Hidden components and any buried interfaces in the open \(W\) have no extra boundary term.

For small \(|c|\) we have \(\rho>1/2\), \(b\cdot d>k/2\) uniformly, and \(\operatorname{div}J=0\) by Helmholtz. Therefore trajectories exit in both time directions in bounded time. Hits on the seams and tangential hits are null for volume swept by the flow, since the flow of a curve has zero three-dimensional volume and the time sweep from the tangency subset of a smooth surface has zero Jacobian. These arguments can be made in local smooth extensions at the own wall. In a transverse flow box preservation of \(\rho^2 dx\) gives volume element \(d\mu\,ds\); the exceptional arrivals also have zero entry flux by sweeping a short time interval at entry. Exhaust the transverse pieces. This proves the formula for integrating over all successive entrance-to-first-exit arcs inside \(W\), with no recurrence term. This differs from the scattered current in native 70-AR1, for which zeros and trapped motions need to be retained.

Along a transit \(\int_0^T |b|^2ds=\phi(y)-\phi(x)=kd\cdot(y-x)\), since the chosen logarithm vanishes at both ends. Expanding the square gives the first equality in (414.1). The integrand cannot vanish identically on a positive-volume subset. Otherwise analyticity implies it vanishes on the whole connected own exterior. In that event \(V=pR\) with real positive \(R\) (the constant relative phase is zero at the wall), and the equation implies \(R_t=0\). On each clear remote axial ray its limiting value is \(1+c\), so \(U=p\) on an open set, impossible. Integration in the flow boxes now gives strictness almost everywhere.

For the total observe that \(\int_W\rho^2|b|^2=k\int_W d\cdot J\) by testing \(\operatorname{div}J=0\) with \(\phi-kt\), of zero trace. Also
\[
          \int_W J=kd\int_W(1+2\Re(c\bar p U)) .
\]
Indeed \(\int_W\Im(\bar U\nabla U)=0\) by testing the Dirichlet equation with each coordinate times \(U\), and the other mixed term is integrated by parts through the zero trace. Thus \(k^{-2}\int_W\rho^2 |b-kd|^2=|c|^2\int_W |U|^2\). The Dirichlet test and integration of the mixed gradient against \(p\) give \(\int_W|\nabla V|^2=k^2\int_W|V|^2\), proving the amplitude assertion as well.

Finally \(\phi=kt\) at every cap endpoint and \(\phi_t>k/2\), giving the inverse coordinate and (414.2) by the identity \(k/\phi_t-1=(\phi_t-k)^2/(k\phi_t)-(\phi_t-k)/k\). If \(\phi_t=k\) throughout a cap interval then the relative phase on the entire analytic strip line is constant, contrary to the oscillatory nonzero first negative-end term in Proposition 413, this time in the imaginary part of the logarithm. Mutual singularity follows there by the same countable-preimage argument.
