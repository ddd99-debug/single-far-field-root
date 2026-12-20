# The full three-dimensional kernel and the missing plane

HM author proof. Take guide-pole.md with $D$ the unit disk. Permit **any** fixed real $h\in C_c^\infty(D)$ with $h_{12}=\int h\phi_1\phi_2\ne0$ for the two radial eigenfunctions. A $J$-even nonradial choice is allowed. Then its proposition holds in the **full space**. Moreover, for the tuned real poles with $H\to\infty$, let $\mathcal P$ denote the plane primitive trace space of all these homogeneous kernel elements at the given member. For each one the target is the specified $p=e^{ikd'\cdot u}$, $d'\in S^1$. We have
$$
 \sup_{d'\in S^1}\left|
 \frac{\operatorname{dist}_{L^2(D)}(p,\mathcal P)}{\sqrt{\pi}}-
              \sqrt{1-J_1(\rho_2)^2}\right|\longrightarrow0 .       \tag{L10}
$$
This is a single-column planar trace test in the whole two-dimensional disk. The nonzero limiting gap persists on smooth finite bodies by the transfer in rooms-oblique-step.md. The construction supplies genuine nontrivial real poles of a nonselfadjoint graph problem at which a proposed pure incident plane fails. The assertion includes no second zero face.

## 1. Other angular orders

Work with the full real orthonormal disk basis of Dirichlet eigenfunctions and its complexification, writing the two radial labels as 1, 2 regardless of the order of the full list. Only one cutoff occurs at $\rho_2$. Indeed for angular order $n$ use the regular Bessel function $J_n$, from separation in polar coordinates. Differentiating the $J_0$ power series gives $J_0'=-J_1$, nonzero at a positive zero of $J_0$ by the ODE. The recurrence at such a zero gives $J_2=2J_1/x$, and $J_3=(8/x^2-1)J_1$, so these are nonzero at $\rho_2>5$. For $n\ge4$ the first squared eigenvalue is at least that for $n=4$ by the angular energy term. To check strict separation it suffices to use the recurrence through order five and the same energy inequality for $n\ge6$. At a zero of $J_0$,
$$
 J_4/J_1=48/x^3-8/x,\qquad J_5/J_1=384/x^4-72/x^2+1.
$$
Neither vanishes for $5<x<6$. For $n\ge6$ the angular term alone gives a squared value at least 36. The radial zero isolation is included in the aperture calculation. These recurrences follow immediately by comparing the power series. Thus we have a finite set $O$ of propagating modes below the threshold and a gap to the remaining closed modes. It is not necessary to enumerate $O$.

Use the full version of $X$ and the same $M,B$. The proof of invertibility of $M+B$ is unchanged, adding a real finite-rank correction for the open and threshold modes. With $w$ supported in $O$, write $a=R(0)w$ and $g=a+w$. Taking imaginary parts as in (L4),
$$
           \sum_{i\in O}\beta_i |a_i|^2
              <\sum_{i\in O}\beta_i |w_i|^2
                     \quad(w\ne0),
 \qquad \beta_i=\sqrt{\rho_2^2-\rho_i^2} .
$$
Here $\rho_i$ stands for the transverse frequency of the corresponding mode. In particular the compression to $O$ is strictly contractive in a fixed weighted norm, uniformly by finite dimensionality. The aperture operator itself is rotation invariant. Its threshold row and column have zero entries against all nonradial open modes, including through small changes in $\gamma$ in the actual analytic family. Its radial entries are exactly those used in guide-pole.md.

All cap estimates of §§3–4 there use cylinder sections with the complete basis and smooth multiplication by $h$, and therefore apply verbatim. First eliminate all the closed modes above threshold, with exponentially small error in the remaining rows. On the scaling of (L9), $e^{-2b_i L}$ on $O$ has modulus $1+o(1)$ uniformly on bounded complex parameter sets, since the imaginary part of the open axial momentum is $O(\epsilon^3)$ there. Thus the block of $1_{\rm op}-R E_H P E_H$ on $O$ is uniformly invertible, also up to $O(\epsilon)$ errors. The threshold column into $O$ is $O(\epsilon)$, by (L4)–(L6). The row from nonradial open indices into the threshold is also $O(\epsilon)$ by the unperturbed rotation symmetry of the aperture and the diagonal unperturbed cap. The open block inverse has off-diagonal radial to nonradial parts $O(\epsilon)$ by the same estimates. Consequently nonradial open modes alter (L8) only by $O(\epsilon^2)$. This proves the full scalar limit and transversality of (L9). Only the threshold amplitude is free. When that amplitude is 1 the open amplitudes are $O(\epsilon)$.

## 2. The primitive on the whole disk

Use an exact real root, with the upward outgoing vector $a$ normalized by $a_2=1$. Denote the returning vector at the aperture by $w=E_HP E_H a$. The closed outgoing amplitudes satisfy $a_{\rm closed}=O(\epsilon)$ in $X$. In fact they are bounded by the high-block elimination, and at real frequency the only returning component of order one is the threshold component, whose column to those rows of $R$ is $O(\gamma)$ by (L4). Therefore
$$
   w_2=-1+O(\epsilon),\qquad
   w_{i\in O}=O(\epsilon),\qquad
   \|w_{\rm closed}\|_X=O(e^{-cH}),\qquad
   \|a+w\|_X=O(\epsilon).
$$
No angular sector of the cap trace is discarded.

Let $W$ be the outgoing primitive of $V$ on the negative end, continued vertically into the chamber, as in oblique.md §3. It is even at the free end. In the negative half-space its normal derivative data are exactly $g={\rm Ext}_0(a+w)$, so
$$
 W(0,u)=\int_D\frac{e^{ik|u-v|}}{2\pi |u-v|}\,(a+w)(v)\,dv
                                                     \quad(u\in D).
$$
Indeed the even reflected primitive has jump $-2g$ in the $x$ derivative, hence this single layer by entire outgoing uniqueness. In particular the norm of this trace in $L^2(D)$ is $O(\epsilon)$ by the Schur estimate. We have not inverted the **compressed** $M$ to compute that primitive.

The other primitive $U$ in the chamber is defined by integrating from the zero top with $U_x=V$ as in (L5). On $x=0$ in the sleeve it has trace $B^{-1}(w-a)$ by the separated equation. Since $U-W$ is constant on each vertical fiber, the required primitive trace $-W|_f$ on the disk is exactly
$$
                  G=B^{-1}(w-a)-W(0,\cdot).
$$
This is the quantity in (O4). Its $L^2(D)$ estimate is
$$
                   \gamma\,G=-2i\phi_2+O(\epsilon).
$$
In particular the full complex image is one-dimensional and its line converges to the radial line of the second Dirichlet mode. For $\rho_2$ the orthogonal projection of each plane to the radial functions on the disk is $J_0(\rho_2 r)$, which spans that line. Its squared norm is $\pi J_1(\rho_2)^2$ by differentiating $r^2(J_0^2+J_1^2)/2$ at the scaled argument and integrating. It is strictly smaller than $\pi$ since the plane is nonradial on an open set. The convergence of the directions of the lines, and of the plane family uniformly in $d'$, proves (L10).

