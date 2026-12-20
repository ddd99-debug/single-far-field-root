# A helical analytic double-zero germ and the complete paired shape ranks

Native HM author companion to [hm95-focus-N.md](hm95-focus-N.md), abbreviated N. We use (N1), (N6)–(N12), and the real shape arguments there. The fixed radial graph has the exact parabolic collar of N, with the same mixed lower fluid and outgoing even end. Write
$$
     c=\sqrt{2/\alpha},\quad \alpha=3\pi/4,\quad
     \lambda_j=(2j+1)2/3,\quad \phi_j=c\cos(\lambda_j\theta),
     \qquad \ell=\arg(z+iy),\quad \rho=\sqrt{z^2+y^2}.
$$
The azimuthal coefficients now use $e^{in\ell}$ for each signed $n\in\mathbb Z$, with the Fourier projection normalized by $1/(2\pi)$. In (N6)–(N12) use $m=|n|$, since the meridian equation only sees $n^2$.

**Result.** For the one-mode dependence $e^{i\ell}$ the following assertions hold.

1. Two real analytic meridian germs with both local parabolic zero sheets, even in $x$, start respectively at $r^2\phi_1$ and $r^6\phi_4$ after conjugation by $\sqrt\rho$. They can be combined with arbitrary complex constants, so the first two integral free coefficients are independently assignable. We choose $C_1=1,\ C_4=i$ for the meridian factor, with the lower nonintegral coefficients zero. All higher coefficients of the resulting germ are fixed by this choice and the explicit construction, with every nonintegral free coefficient zero.
2. At any fixed $k>0$ every finite list of meridian coefficients can be interpolated by a smooth complex Herglotz density with azimuthal factor $e^{i\ell_\omega}$, even in $\omega_x$, supported on any prescribed open latitude pair away from the poles and the mirror. Thus for any $N>4$ one can take all $j<N$ equal to the analytic germ and take $C_N$ equal to its value there or add $i$ to that value. These are finite-order assignments.
3. At **any** such one-mode mixed total with the specified first five coefficients, the derivative under real compactly supported height variations on any open subinterval of the exact collar has full rank on all prescribed finite initial rows. For $j=0,\ldots,N-1$, real radial velocities give all $N$ complex values in output order $1$. Each nonzero input frequency pair $\pm m$ of real velocities gives all $2N$ complex values independently in the two output orders $1+m,1-m$. Thus the real ranks are $2N$ and $4N$, respectively. It suffices for the short proof to take $k^2\ne3/4$. The last section handles that value as well. In particular the radial $\lambda_4$ row need not be left free.

These claims do not require $y$-reflection invariance. The helical incidence generally lacks that invariance. No realization of an infinite prescribed jet or conclusion about the original single-plane illumination follows solely from this finite interpolation.

## 1. The two analytic germs

In the variables $P,Q$ of (N1), fix a real parameter $\sigma\ne0$ and let $g_s$ for $s=0,\pm\sigma$ solve the local real analytic ordinary differential equation
$$
   g_s''(\xi)+\left(k^2\xi^2-\frac{3}{4\xi^2}+s\right)g_s(\xi)=0,
           \qquad g_s(1)=0,\quad g_s'(1)=1 .
                                                               \tag{H1}
$$
Put
$$
          H_s(P,Q)=\frac{g_s(P)g_{-s}(Q)+g_{-s}(P)g_s(Q)}{2}.
$$
Each product solves the conjugated equation (N6) for order one. Indeed $2(\partial_S^2+\partial_T^2)=\partial_P^2+\partial_Q^2$ and the two independent separation constants cancel. The symmetry makes the physical meridian even in $x$, and the two zero sets contain $P=1$ and $Q=1$. Both are actual analytic sheets near the rim, one being the given graph and the other its mirror. No regularity at $\rho=0$ is needed for these local models.

The leading term of $4c H_0$ is $r^2\phi_1$, since $(P-1)(Q-1)=(S^2-T^2)/4$. For $a=P-1,\ b=Q-1$ the symmetrized difference starts as
$$
 H_\sigma-H_0=\sigma^2 a b\left(\frac{a^4+b^4}{120}
                       -\frac{a^2 b^2}{36}\right)+O(r^7).
                                                               \tag{H2}
$$
In fact the Taylor series of $g_s(1+a)$ starts with $a$ and has no quadratic term. The terms linear in $s$ start with $-s a^3/6$, and the terms quadratic in $s$ start with $s^2a^5/120$, by (H1) and one further use of its recurrence. Each additional power of $s$ costs at least two more powers of $a$. In the symmetrization the odd powers of $s$ cancel. This gives (H2), including the cross term with negative sign.

On $\theta=0$ we have $a=b=r/2$, so the leading value of (H2) is $-\sigma^2 r^6/5760$. The homogeneous term of degree six is harmonic in $S,T$ because all lower terms vanish and the potential is regular. It is even in $T$, hence it equals $-\sigma^2 r^6\cos(6\theta)/5760$. Define
$$
       L_2=4c H_0,\qquad L_6=-\frac{5760c}{\sigma^2}(H_\sigma-H_0),
       \qquad d_4=C_4(L_2),
$$
where $C_j$ is taken on these already conjugated fields in the convention (N7). Then $d_4$ is real. The required physical germ is
$$
             U_*=\frac{e^{i\ell}}{\sqrt\rho}
                          \left[L_2+(i-d_4)L_6\right].           \tag{H3}
$$
More generally coefficients $C_1=A,C_4=B$ are obtained with $A L_2+(B-A d_4)L_6$ in the brackets. This gives linear dependence of **all** higher prescribed rows on $A,B$ if those are to vary. Every nonintegral free coefficient vanishes by the Taylor comparison in N §3. The real and imaginary parts of the meridian factor in (H3) start in degrees two and six. Its full zero on each analytic sheet follows from (H1), independently of all asymptotic arguments.

## 2. Interpolation in the helical mode

Let $\ell_\omega=\arg(\omega_z+i\omega_y)$ away from the poles. Use
$$
        P_a(X)=\int_{S^2} a(\omega_x)e^{i\ell_\omega}
                                  e^{ik\omega\cdot X}\,d\omega,
                                                               \tag{H4}
$$
where $a$ is even, smooth and compactly supported in $I\cup(-I)$ as in N §1. Rotational covariance and uniqueness imply that the mixed total is $e^{i\ell}U(x,\rho)$, with no restriction on the complex phase of $U$. Use the outgoing singular test $Z_{j,1}(x,\rho)e^{-i\ell}$ with meridian factor from (N11), and denote its FF4 far field by $\mathcal F_j$. It is mirror even and transforms in order $-1$, the opposite mode being required by the bilinear Green identity. Then
$$
     f_j(\omega)=e^{i\ell_\omega}\mathcal F_j(-\omega)
$$
is even in $\omega_x$ and independent of the azimuth away from the poles. Consequently
$$
       \int_{S^2} a(\omega_x) f_j(\omega)\,d\omega
                    =4\pi\sum_{l=0}^j T^{(1)}_{jl}C_l(U).       \tag{H5}
$$
Indeed the inner tube pairing gives the azimuthal factor $\int_0^{2\pi}1\,d\ell=2\pi$ and (N12) for the meridian. At the outer hemisphere mirror evenness halves the whole-sphere integral as in (N13).

The $f_j$ are linearly independent on any open latitude pair. A dependence would give a dependence of the $\mathcal F_j$ on the pair by division by the unit phase, hence on the sphere by real analyticity. As in N §5, the outgoing combination then vanishes throughout the fluid, contradicting its most negative nonzero singular coefficient. Applying the finite weighted Gram inverse of N §5 to these $f_j$ proves the interpolation. The phase factor in (H4) does not affect smoothness since the density is zero near the poles. Only the meridian total has conditions (H3) through the assigned order. It need not equal the germ as an actual solution.

## 3. Shape derivatives for the two signed orders

Fix an incidence (H4) giving the first five meridian coefficients of (H3), and allow arbitrary additional interpolation. Hold that incidence fixed. For $m>0$ take the real height velocity
$$
            h(\rho)e^{im\ell}+\overline{h(\rho)}e^{-im\ell}
$$
with **complex** smooth radial $h$ compactly supported in the given open subinterval. Write $n_\pm=1\pm m$ and $h_+=h,\ h_-=\bar h$. For $m=0$ take just $n=1$ with a real radial velocity $h_0$. The pullback and Eulerian derivative argument of N §6 applies without change to the complex incidence. Multiplication by $e^{i\ell}$ in the graph trace shifts the two input orders to the two output orders $n_\pm$. Each output Fourier coefficient $C_{j,n}$ is defined in the unchanged rim neighborhood by (N10). In output order $n$ test against $Z_{j,|n|} e^{-in\ell}$ and divide by $2\pi$. The analogue of (N14) is
$$
  \sum_{l=0}^j T^{(|n|)}_{jl} D C_{l,n}
      =\int_0^1 \rho J_f^2 h_\circ(\rho)\,
              U_x|_f (Z_{j,|n|})_x|_f\,d\rho ,                  \tag{H6}
$$
with $h_\circ=h_+,h_-,h_0$ respectively. This also covers $n=0$ when $m=1$. All fields on the right are meridian factors. The matrix on the left is real and triangular with nonzero diagonal for each order.

For $m>0$, conjugate every output in order $n_-$ and leave the order $n_+$ outputs unchanged. This is a real linear isomorphism of the target. After this change the map from $h$ is **complex linear**. Failure of full real rank would therefore give a nonzero complex annihilator. By (H6) this means
$$
      U_x|_f (Z_+)_x|_f+
                    \overline{U_x|_f}\ \overline{(Z_-)_x|_f}=0,
      \qquad
      Z_\pm=\sum_{j<N}\gamma_{j,\pm} Z_{j,|1\pm m|}
                                                               \tag{H7}
$$
with some $\gamma_{j,\pm}\ne0$. This follows using arbitrary complex $h$ and absorbing the conjugations in the coefficients of $Z_-$. By real analyticity along the connected open collar, proved in R §6 of [hm95-radial.md](hm95-radial.md), the identity continues from the given support interval toward the vertex. The radial and geometric prefactors in (H7) are identical for the two orders, and real. We use flat derivatives of conjugated fields as in (N16).

Each nontrivial complex test combination has a leading power $q=-\lambda_j$ for the largest active index, and a derivative expansion as in (N16), now with complex $A\ne0,D,L$. This follows directly from (N11) and the energy corrections there. The field $U$ starts at degree two, and through relative degree two both $U$ and $\bar U$ have the same real normalized quadratic correction $a_1(2)$. Neither test in (H7) can be zero, by the leading terms of the nonzero one and $U$. Their first exponents must also be identical, say $q$, or the two leading orders cannot cancel. Their nonzero leading product coefficients are then opposite. Comparing relative orders $4/3$ and two successively as in (N17) gives
$$
       a_1(2)+a_{|1+m|}(q)=a_1(2)+a_{|1-m|}(q).
$$
This is impossible since by (N9)
$$
       a_{|1+m|}(q)-a_{|1-m|}(q)=\frac{m}{q+1}\ne0 .
                                                               \tag{H8}
$$
In particular the two output orders are controlled by the **same** real velocity pair. Treating their inputs as independent before this argument would give no such conclusion.

## 4. The radial velocity, including the degree-six row

For $m=0$ a real annihilator gives, as in (N15),
$$
            \Im(U_x|_f Z_x|_f)=0,\qquad
                 Z=\sum_{j<N}\gamma_j Z_{j,1}\ne0.              \tag{H9}
$$
Use the meridian factors only. The imaginary part of the meridian $Z$ cannot vanish identically near the rim. Otherwise interior continuation first gives realness of the meridian throughout the connected meridian domain. Multiplying by $\cos\ell$ gives a real outgoing solution, since the cosine test is the sum of the two opposite order tests divided by two. Rellich uniqueness implies this solution vanishes and contradicts the leading negative power. This use of a real harmonic matters because the original test carries a complex phase.

The meridian $\Re U$ starts at $2$ and $\Im U$ at $6$, by (H3), (N10), and the assigned first five coefficients. The leading coefficient of $Z$ must be real by (H9). The imaginary part must then start at $q+4$ for $q=-\lambda_j$ the leading real exponent. Otherwise the two product orders could not agree. Each component has (N16) by its proof for a fixed order, including the nonflatness of any homogeneous energy part. Comparing the product at relative order two gives
$$
      a_1(6)-a_1(2)=a_1(q+4)-a_1(q).
                                                               \tag{H10}
$$
For $v_1=k^2-3/4\ne0$ this says
$$
                   (q+1)(q+5)=3\cdot7=21 ,
$$
with roots $2,-8$. Neither is a negative signed exponent of the actual angular spectrum. In particular $q=-6$ gives $5$, not $21$. This rules out a radial annihilator even when the entire degree-six row must be prescribed.

## 5. The exceptional quadratic potential and the cubic comparison

This section is unnecessary if the dimensionless radius may be chosen to avoid $k^2=3/4$. For use also at that frequency we derive the relative cubic derivative coefficient, including the signed exponent $-2$.

For azimuthal order $n$ the potential in (N6) satisfies
$$
 V_n=v_n+w_n r\cos\theta+O(r^2),\qquad w_n=k^2-1/4+n^2,
$$
by expansion of $P^2+Q^2$ and $P^{-2}+Q^{-2}$. For a signed principal exponent $s$ put $\phi=c\cos(s\theta)$. The degree-three correction $D_s$ in (N7) satisfies
$$
      D_s''+(s+3)^2 D_s=-w_n\cos\theta\,\phi,\qquad
                         D_s'(0)=0,\quad D_s(\alpha)=0 .
$$
Here $s+3$ is never an angular root, since signed differences are multiples of $4/3$. For $s\ne-2$ its solution is
$$
   D_s=c w_n\left(
       -\frac{\cos((s+1)\theta)}{8(s+2)}
       -\frac{\cos((s-1)\theta)}{16(s+1)}
       +\frac{s\cos((s+3)\theta)}{16(s+1)(s+2)}
                         \right).
$$
For $s=-2$ use instead
$$
     D_{-2}=c w_n\left(-\frac{\theta\sin\theta}{4}
       +\frac{\cos3\theta}{16}
       +\left(\frac{1}{16}-\frac{\alpha}{4}\right)\cos\theta\right).
$$
The cosine product formula verifies both equations. The term $\theta\sin\theta$ solves the resonant cosine forcing for the second formula, without any resonance in the endpoint problem. Substitution of $\cos(s\alpha)=0$ and $\sin\alpha=\sin(3\alpha)=-\cos\alpha=\cos(3\alpha)=1/\sqrt2$ verifies the endpoints and gives
$$
       b_n(s)=\frac{D_s'(\alpha)}{\phi'(\alpha)}
          =\frac{w_n}{4\sqrt2}
          \begin{cases}
                   1/(s+1),&s\ne-2,\\
                   \alpha-1,&s=-2.
          \end{cases}                                         \tag{H11}
$$

More precisely the bracket in (N16), with $0<\beta<1/6$ sufficiently small, takes the form
$$
    1+D r^{4/3}+a_n(s)r^2+D' r^{8/3}+b_n(s)r^3+
                                              r^{3+\beta}L(t).
                                                               \tag{H12}
$$
For positive exponents take (N10) through order $s+3+\beta$. The first possible correction to a higher free term is beyond this order, since $4/3+2=10/3$. For negative exponents extend each cutoff profile (N11) to at least degree three. The added terms have strictly positive absolute exponents wherever this extends the previous cutoff. Thus they can simply be subtracted from its energy correction, whose new local strip source is given by the extended residual. At $s=-\lambda_j$ with $j\ge2$, the $E_0$ correction already suffices. At $s=-2$ the residual starts at order two and a shift to $3/2$ extracts the $2/3$ energy term, of relative order $8/3$. At $s=-2/3$ the residual starts at order $10/3$. First shift to $3/2$ and extract $2/3$. The potential applied to that term starts at $8/3$, so a second shift to $5/2$ extracts the power two. These shifts remain valid with additional homogeneous energy solutions. The trace bound of N §6 yields (H12) in every case.

In the two products of (H9), relative power $8/3$ now includes the product of two $4/3$ terms, but no two lower positive powers sum to three. Thus at $k^2=3/4$ the comparison at relative order three requires
$$
                   b_1(6)-b_1(2)=b_1(q+4)-b_1(q).
$$
Here $w_1>0$. If neither $q$ nor $q+4$ equals $-2$, (H11) gives the same impossible quadratic in §4. If $q=-6$, after removal of the common factor the required equality is $1/7-1/3=\alpha-1+1/5$, impossible by sign. If $q=-2$, it would read $1/7-1/3=1/3-(\alpha-1)$, requiring $\alpha=1+11/21<2$, whereas $\alpha=3\pi/4>2$. This treats all frequencies.

## 6. Finite support and scope

For a fixed finite collection of rows and azimuths choose bases of test velocities supported on the specified interval. At $m=0$ the real value vectors from (H6) span by §4–5, so one may choose $2N$ point masses with independent real columns and approximate them by real bumps. At $m>0$ the conjugated output vectors from §3 span over $\mathbb C$ by (H8), so $2N$ points likewise give independent complex columns. Approximate the point masses by the same type of real radial bumps, taking each with scalar amplitude $1$ and $i$ separately in $h$, to obtain $4N$ independent real columns. Continuity of the determinants preserves all the finite ranks. The sets of output azimuths for distinct nonnegative $m$ are disjoint. Thus all the choices coexist in one finite real family. The derivative of the true fixed-illumination mixed problem is used throughout.

If a design leaves $C_4$ free and changes the higher targets using (H3), it also has the required reduced rank. Indeed keep $C_4$ among the output coordinates initially, subtract its constant multiples from the later rows, and then omit that coordinate. The first change is invertible and the second is onto the reduced space. No such loss is necessary for the preceding statement.

These results give no uniform inverse estimates over unbounded azimuthal frequency or unbounded order of prescribed coefficients. They apply to local analytic two-sheet models and the indicated finite rows of the true auxiliary mixed total. They neither impose an entire infinite list of coefficients on the mixed total nor assert an exact plane-wave realization by other scatterers.
