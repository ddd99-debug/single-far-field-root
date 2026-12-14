# Growth at the first fractional displacement of a finite axial zero graph

## Statement

Take the sound-soft problem for a bounded nonempty path connected open material in three dimensions with a smooth compact connected complete embedded one-sided boundary and connected own exterior. Allow arbitrary topology. Take any prescribed \(k>0\), \(d=e_3\) after a real rotation, the unit plane \(e^{ikZ_3}\), Sommerfeld radiation and the outgoing term \(e^{ikr}F/(4\pi r)\). Write the total and the reflected conjugate as
\[
       U_\epsilon=e^{a Z_3}-S_\epsilon,\qquad a=\epsilon ik,\quad
       \epsilon\in\{+1,-1\}.
\]
Thus the corrections are continued layers of the form
\[
 S_\epsilon(Z)=\int_{\partial A}
               \frac{e^{a r_y}}{4\pi r_y}q_\epsilon(y)\,dS_y,\qquad
 r_y^2=(Z-y)\cdot(Z-y)
\]
with bilinear squares. Here \(q_+\) is the physical conormal into the fluid and \(q_-=\bar q_+\). This follows by the outgoing representation for the zero extension of the total and conjugation.

Use coordinates
\[
 Z_1-iZ_2=W^2 b,\qquad Z_3=W bY,\qquad Z_1+iZ_2=b(1-Y^2).
\]
Thus \(Z^2=(Wb)^2\). On an open disk of \(b\ne0\) missing the projection \(y_1+i y_2\) of the closed material, choose \(g^2=b\) and a continuous determination over the wall of \(\sqrt{b-y_1-i y_2}\), holomorphic in \(b\). Use \(r_y\) with leading term \(Wg\sqrt{b-y_1-i y_2}\) and the near-one correction, valid locally uniformly for large \(|W|\) and bounded \(Y\). This is the nonzero centered chart \(t=Wg,\ u=gY\) of R2425. We give a direct argument in this chart. Fix **either sign separately**.

Suppose the total on this determination vanishes on a finite graph
\[
          Y=G(W^{-1/h},b),\qquad G(0,b)=1,                         \tag{1}
\]
where \(G\) is holomorphic also through zero in the first argument and \(h\ge1\) is an integer. Use all values on this cover for large \(|W|\), locally over the disk. The same layer determination is used throughout. Let
\[
                    B(W,b,Y)=e^{-aW b} S_\epsilon(Z).
\]
Choose any open angular sector of \(W\) of positive opening less than \(2\pi\) and any smaller open offset disk with closure in the original one. In particular one can put the sector and disk strictly inside \(\Re(a W b)>0\).

1. Suppose the first nonconstant term in (1) has index \(j<h\), meaning
\[
 G(s,b)=1+c(b)s^j+O(s^{j+1}),\qquad c\not\equiv0,\quad j\ge1 .
\]
Set \(\alpha=j/h,\ \beta=1-\alpha\). For **every** positive \(H(T)\to\infty\) with \(H(T)T^{-\alpha}\to0\), one has
\[
 \limsup_{\substack{W\ \mathrm{in\ the\ sector}\\ |W|\to\infty}}
 \ \sup_{\substack{b\ \mathrm{in\ the\ smaller\ disk}\\
           |Y-1|\le H(|W|)|W|^{-\alpha}}}
     \frac{\log^+|B(W,b,Y)|}{|W|^\beta}=+\infty .                    \tag{2}
\]
In particular the leading angular change of the incident exponential, of order \(|W|^\beta\) in the logarithm, cannot bound the normalized correction throughout even such slowly enlarging multiples of the displacement. This conclusion holds for both signs if the graph is common.

2. More generally suppose \(G(s,b)=1+O(s^j)\) for some \(j\ge1\), allowing \(j\ge h\) and the constant graph. Take \(0<\alpha<\min(1,j/h)\), \(\beta=1-\alpha\). If the limsup in (2) is finite for one such \(H\), then on each closed subsector strictly inside the sector, on compact subsets of the smaller disk, and for **every** fixed \(C\),
\[
         \sup_{|Y-1|\le C|W|^{-\alpha}} \log^+|B(W,b,Y)|
                              =o(|W|^\beta).                        \tag{3}
\]
No growth control outside the indicated sector is needed in this implication.

The result concerns scales within the sublinear logarithmic allowance of the earlier two-marking estimate. It neither forces the graph from real walls nor rules out the larger growth in (2). General CB remains open.

## Proof

### A contact calculation for the exact equation

Assume the limsup in (2) is finite, using the parameters of either part. Shrink the sector and the offset disk with margins as necessary. Take a positive real scale \(R\to\infty\) and set
\[
 M=R^\beta,\quad \eta=M/R,\quad Z_1-iZ_2=R^2 l,\quad
 Z_3=R z,\quad Z_1+iZ_2=\eta q,\quad L=l/z .
\]
Work on \(L\) in the open sector, \(z/L\) in the offset disk, \(q\in\mathbb C\). In particular \(L,z\ne0\). On compact subsets these coordinates give
\[
 b=z/L+\eta q,\quad W/R=L(1+\eta Lq/z)^{-1/2},\quad
 Y=(1+\eta Lq/z)^{-1/2},\quad
 Wb/R=z+\eta Lq/2+O(\eta^2).
\]
All local inverses use the square root near one. The exact function
\[
        f_R=e^{-a R z}S_\epsilon(Z)
\]
satisfies in \((l,z,q)\)
\[
       (4\partial_l\partial_q+\eta\partial_z^2+
                              2aM\partial_z) f_R=0 .                  \tag{4}
\]
Indeed the layer solves Helmholtz by differentiation on its determination, and the transverse Laplacian is four times the mixed derivative. Each fixed compact set is in the holomorphic domain for all large \(R\).

Let \(J\) be the upper limit of \(M^{-1}\log|f_R|\) as \(R\to\infty\) and the arguments simultaneously tend to the point of evaluation, in these coordinates. It is locally bounded above. In fact the assumed bound yields
\[
                    J\le C_0 |L|^\beta+\Re(a Lq/2),                  \tag{5}
\]
with the same \(C_0\) for all \(q\), since each fixed bounded \(q\) range fits the aperture eventually on compact base sets. The upper limit is upper semicontinuous by its definition. It is subharmonic or identically minus infinity on each complex line locally in \((L,z,q)\). Indeed take recovering sequences at the center, use the circle submean along parallel disks and reverse Fatou using the compact upper bound. We will only use this for the \(q\) lines. Subtracting the real linear term in (5) and using Liouville on each such line gives
\[
                J=I(L,z)+\Re(a Lq/2).                               \tag{6}
\]
Rescaling the full upper limit by replacing \(R\) with \(\tau R\) shows
\[
                 I(\tau L,\tau z)=\tau^\beta I(L,z)
                                \qquad(\tau>0).                     \tag{7}
\]
For example take \(q=0\) in the limit with nearby points also allowed. The rescaling of nearby arguments is \((l,z,q)\mapsto(\tau^2 l,\tau z,\tau^{-\alpha}q)\) for the same physical point at scale \(R\) instead of \(\tau R\).

In the first case the roots in (1) give graphs converging locally to
\[
        q=Q_i(L,z)=-2(z/L)c(z/L)\,\omega_i L^{-\alpha},               \tag{8}
\]
where the \(\omega_i\) are all distinct values of \(\exp(2\pi i j m/h)\) for integers \(m\). Use one branch for the power on the sector. In the second case there is just the limiting graph \(Q=0\). To verify this, divide \(Y-G(W^{-1/h},b)\) by \(\eta\). The limits are \(-Lq/(2z)-c(z/L)\omega_i L^{-\alpha}\) and \(-Lq/(2z)\) respectively. Each gives a simple root in \(q\), so the actual graph pieces exist with holomorphic locally uniform convergence by a small circle count and the implicit function theorem. On each of them \(f_R=1\). Thus
\[
                  J(L,z,Q_i)\ge0                                   \tag{9}
\]
and \(I\) is finite and locally bounded below as well.

We give the contact rule for (4), including the case when the limiting principal matrix is singular. Use the convention \(dT=\Re(p\cdot dX)\) for a smooth real upper test \(T\) of \(J\) in \(X=(l,z,q)\), touching at \(X_0\). Then
\[
                   4p_l p_q+2a p_z=0 .                             \tag{10}
\]
If \(X_0\) is on one of the limiting graphs and \(J(X_0)>0\), then
\[
                         (2p_q,a,2p_l)                              \tag{11}
\]
is tangent there to that graph.

For detail take a small closed ball where the test is above \(J\), increasing it by a positive quadratic centered at \(X_0\) for strict contact. Along a recovering sequence of scales take maximizers \(X_R\) of the actual normalized logarithm minus the test. They tend to \(X_0\) with values of the normalized logarithm tending to \(J(X_0)\), by compactness and the defining upper limit. They are interior for late indices. With \(p_R\) the test differential there, the functions
\[
        g_R(D)=\frac{f_R(X_R+D)}{f_R(X_R)}
                        \exp(-M p_R\cdot D)
\]
have value one and gradient zero at zero and satisfy \(|g_R(D)|\le e^{C M|D|^2}\) on a fixed ball. Write \(A_R\) for the symmetric principal matrix in (4) and \(P_R=4\partial_l\partial_q+\eta\partial_z^2\). Conjugation gives
\[
 (\partial_{v_R}+b_R)g_R=-P_R g_R/(2M),\qquad
 v_R=A_Rp_R+a e_z,\quad b_R=M(p_R^t A_R p_R+2a p_{R,z})/2 .
\]
Cauchy at radius proportional to \(M^{-1/2}\) at zero gives \(b_R=O(1)\), proving (10). The Taylor coefficient of degree \(n\) of \(e^{b_R t}g_R(t v_R)\) is
\[
                (-1)^n (P_R^n g_R)(0)/((2M)^n n!)
\]
by commutation. For \(1\le n\le cM\) this is bounded by \(C_1^n\) by Cauchy at radii proportional to \(\sqrt{n/M}\), since the coefficient sum of \(P_R^n\) costs at most \(C^n\) and \((2n)!/(n! n^n)\le 2^n\). For \(n>cM\) use a fixed small \(t\)-circle to get \(e^{C_2 M} C_3^n\), also bounded by a fixed exponential in \(n\). Hence the series stays within \(1/2\) of one on a fixed small disk. The normalized log of \(f_R(X_R+t v_R)\) there tends uniformly to \(J(X_0)+\Re(t p\cdot v)\), with \(v\) in (11). When \(J(X_0)>0\) it stays positive after shrinking the disk. Transversality to any indicated graph through \(X_0\) would give intersections with the actual graphs on this disk by the simple zero in \(t\), contradicting \(f_R=1\). This proves (11).

### Using the different displacements on one and the same layer

Take now any smooth upper test for \(I\) in \((L,z)\) with differential \(\Re(P\,dL+D\,dz)\). Adding \(\Re(aLq/2)\) gives a test for \(J\) at every \(q\) over these coordinates. In (10)
\[
    p_l=(P+a q/2)/z,\quad p_q=aL/2,\quad p_z=D-Lp_l .
\]
Thus \(D=0\). Consequently \(I\) is independent of \(z\) at fixed \(L\). Here is an elementary justification of the test argument. On a compact box with margins take the supremum of
\(I(X')-N|X-X'|^2\) over the larger box, with \(X=(L,z)\) in the smaller one. Attainment follows by upper semicontinuity. For large \(N\) every maximizer is interior by the local bounds in both directions. The quadratic gives an upper test at that maximizer, so its \(z\) coordinate equals that of \(X\). Comparing the suprema for two \(z\) values in the smaller box now costs at most \(N|\Delta z|^2\) in either direction. Subdividing line segments gives constancy. As \(N\) increases these suprema decrease to \(I\), by local boundedness and upper semicontinuity. Use connectivity of the \(z\) disk over each \(L\). The same argument gives local constancy when all test derivatives vanish, and the maximizers give upper test points tending to any chosen point with function values tending to its value.

Write \(I=I(L)\). It is positively homogeneous of degree \(\beta\) by (7). At any upper test with differential \(P\) we have
\[
                        \Re(LP)=\beta I(L)                           \tag{12}
\]
by testing on the real radial line. In \((L,z,q)\) the tangent vector (11) has components \(0,a,2p_l\). Accordingly whenever (9) is strict at a graph,
\[
                      2P=a(z\,\partial_z Q_i-Q_i).                  \tag{13}
\]
For a fixed test in \(L\) this holds at every \(z\) with strict inequality, since the same test may be used at each such point.

In part 2 we have \(I\ge0\). A positive value gives a positive upper test point nearby by the preceding quadratic construction. At that test (13) forces \(P=0\), contradicting (12). Thus \(I=0\). For bounded scaled \(q\), the real linear term in (6) is canceled in the logarithm of \(B\). If (3) failed we could take \(R=|W|\) along a violating sequence and pass to compact limits of \(L=W/(R Y)\), \(z=WbY/R\) and \(q=b(1-Y^2)/\eta\) in the chart. This would contradict the defining upper bound of \(J\), proving part 2.

In part 1 shrink the disk so that \(c\ne0\). There are \(N=h/\gcd(j,h)\ge2\) distinct displacements whose sum is zero. Thus \(I\ge0\) by (9), and \(I>0\) somewhere since the projections of the nonzero root configuration on the real direction cannot all vanish throughout an open \(L\) sector. For example keep \(b_0=z/L\) fixed and vary the argument of \(L^\beta\) in (8). At a positive upper test point, for any fixed \(z\) there cannot be two strict inequalities (9). Indeed the right sides of (13) for different graphs differ by the corresponding root of unity factors, forcing \(P=0\), contrary to (12).

The dependence in (8) on \(z\) at fixed \(L\) is through \(b_0 c(b_0)\). If this latter function is nonconstant, the harmonic minimum principle makes **all** inequalities strict at that upper test point for every \(z\), a contradiction. Thus \(Q_i=C_i L^{-\alpha}\) with distinct nonzero constants \(C_i\). When \(N\ge3\), choose an open angular interval with all the real projections \(\Re(a C_i L^\beta)\) distinct. Then \(I>0\) there and at least two inequalities are strict at any upper test point. Such a point exists, again a contradiction.

It remains that \(Q_2=-Q_1\). Put \(D_0=\Re(a LQ_1/2)\) and work on a subinterval of angles where \(D_0\ne0\). At a test point an inequality is strict and the other must be equality. Thus \(I=|D_0|\), and for the strict graph \(i\) we have \(\Re(a LQ_i/2)=I\). But now (13) gives \(\Re(LP)=-I\), contrary to (12). This finishes the proof.
