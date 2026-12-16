# NHA39-1. Control of moving anchors by projected occupation, without uniqueness of a high label

This replaces the sheet-counting part of NHA37-displacement §§1–3, both in the macroscopic motion and in NHD38-crossing §2. There is no use here of NPA27-product, N201, a derivative price for both signs, or a bound on the number of labels over a base point. We keep the true radial double cover. The ultimate gain is a one-sign **local** estimate. Pure-wave input remains essential when producing the required anchor gaps.

## 1. Setup and fixed-center estimates

Use N183's single-puncture alternative. Write the joint normalization coordinates as \(b=X,a=Y\), and \(\mathfrak r^2=XY\) for the genuine transported radial mark. Fix a physical sign \(\sigma\), and on the cone of angular period \(4\pi\), \(1/4<|t|<10M\), use on both turns
\[
 G(t,b)=\sqrt{t-b}\,s_\sigma(t,b),\quad H=\partial_tG,\qquad
 \partial_b H=V G,\qquad V=-k^2/4+1/(4(t-b)^2).
\]
A local determination of \(\sqrt b\) identifies the turn by \(\sqrt{tb}=\sqrt t\sqrt b\). Use \(\sqrt{t-b}=\sqrt t\sqrt{1-b/t}\) in this frame. Reversing the frame exchanges turns and leaves their absolute values transported, including for \(H\). Let \(|b|<r_*\ll1/4,\ b\ne0\). Put
\[
 P=\log^+(\sqrt N\|H\|_4)+c_M,\qquad c_M=\log j,\qquad j=\log_2 N .
\]
In the applications \(M=C_0Nj\) or \(C_0N\log j\). For \(q\in[N,2N]\), a gap \(T\in[j^{40},N/16]\) for either \(M\), or \(T\in[j^{3/4},10j^{40}]\) for the second \(M\), consider the open set \(W\) of genuine states where
\[
  |a|<M,\quad q-T/3<P(b)<q+T,\qquad
  \begin{cases}
   |a|>1/2,\quad |G(a,b)|<e^{q-T/2}\quad\text{on the actual turn},\\
   \text{or } |a|<2,\quad \max_{\rm turns}|G(1,b)|<e^{q-T/2}.
  \end{cases}                                                       \tag{1}
\]
There is no additional restriction on a second sign or on competing marks.

Write \(u(t)=|t|e^{i\arg(t)/2}\) for the flattened \(4\pi\) cone. Intrinsic distance on the **full** metric cone (including its vertex) is bounded below by the distance of the \(u\)'s and above by twice that distance. Indeed flattening changes the angular line element by \(1/2\) and preserves radial length. A center \(c\) in the \(u\)-plane is assigned the corresponding lifted point; use \(D(c,t)\) for this cone distance. This unsmoothed choice will only be differentiated in the base at **fixed** center. Define
\[
 F_c(b)=\log\big(\sqrt N\|H e^{-\eta D(c,t)}\|_4\big)+c_M ,
 \qquad
 \eta=\begin{cases}T/(Nj^6),&T\ge j^{40}\text{ in the large-gap argument},\\
       T/(N(\log T)^6),&\text{in the smaller-gap argument}.
       \end{cases}
\]
The estimates below need only \(\eta M\gg1,\ \eta M=o(T),\ \eta\le1\), and \(\log(1+\eta N)+c_M=o(T)\). For \(|c|,|c'|\le2M\) and on the indicated price layer,
\[
 |F_c-P|\le C\eta M,\qquad |F_c-F_{c'}|\le2\eta |c-c'|.
\]
When \(|c-u(a)|\le C_*/\eta\) in the actual local frame, with \(C_*\) fixed, one has
\[
                  |\nabla_b F_c|\le C/\eta,\qquad
                  |\nabla_b P|\le C M .                             \tag{2}
\]
For the second anchor of (1), the same estimate applies since \(|a|\le2\) and the anchor at 1 is within this tolerance after increasing \(C_*\).

Here is the analytic estimate in (2). For either anchor \(a_0\) of (1), \(1/2\le |a_0|\le M\), the primitive estimate N135 (3), with inner radius \(1/4\), gives
\[
 \|(G-G(a_0,b))e^{-\eta D(c,t)}\|_4
                  \le C\eta^{-1}\|H e^{-\eta D(c,t)}\|_4,
 \qquad \|e^{-\eta D(c,t)}\|_4\le C\eta^{-1/2}.
\]
Indeed the distance from \(a_0\) instead of \(c\) differs by \(O(1/\eta)\); the intrinsic distance on the punctured finite cone differs from the full-cone distance by at most an absolute constant, by replacing the passage near 0 by radial pieces and an arc of radius \(1/2\), as in N135. The path estimates there work from every radius \(\ge1/2\) and \(\le M\): in the fixed inner collar use radial integrals of \((r-1/4)^{-1/2}\), and when the chord stays outside radius \(1/2\) the inner-disk line estimate integrates \(C r^{-1/2}\) out to \(3/\eta\). The outer-collar estimate uses the margin to \(10M\), and needs no lower bound on \(|a_0|/M\). Equivalently one can use the full-cone chord when it misses the collar and gives the correct turn, and the two radial pieces otherwise. On the region away from both collars, area mean in radius \(1/\eta\) changes the weight by a bounded factor. Its output kernel is bounded by \(C\eta e^{-\eta D(x,t)}\) as in N135. Its two integrals are \(O(1/\eta)\) by the area growth of cone balls. This proves the indicated norm estimates. The same argument with \(\eta=1/M\) gives the unweighted primitive bound by comparability of weights (or integrate on the bounded rescaled cone, keeping both collar integral bounds). Since \(V\) is bounded, differentiating the log norm costs at most
\[
      C\eta^{-1}\big(1+\sqrt{\eta N}
                   \exp(q-T/2+c_M-F_c)\big)\le C'\eta^{-1}.
\]
The same argument at \(1/M\) gives the second estimate of (2). This is the only use of the mixed equation in the local comparison. In particular the derivative in (2) never differentiates an implicitly selected label.

## 2. Occupation with smooth partitions of the companion position

Start at an actual state in \(W\) with projection \(b_0\). Kill the true motion at the first departure from \(W\) or on moving a prescribed distance \(s\) in \(X\). Normalize the projected occupation by
\[
         \int g\phi\,dA=\pi\,{\bf E}\int^{\tau}\phi(X)\,d[X]
\]
where brackets are real-coordinate time. As in NHA37-displacement (4), with the interior death law \(\gamma\), this gives
\[
  0\le g\le\log(s/|b-b_0|),\qquad
  g=\log(s/|b-b_0|)-\int G_{B(b_0,s)}(b,v)\,d\gamma(v).
\]
The nonconstant projections are Brownian in their own clocks, and
\({\bf E}[Y]_\tau\le C M^2\). These facts follow by stopping first on compact exhaustions, using the bounded coordinates, then passing to the limit. Critical points have zero bracket measure. No graph enumeration is used.

Work on a base disk in the annulus \(0.08s<|b-b_0|<0.9s\), at distance at least \(c s\) from 0, with radius comparable with \(s\), allowing a fixed enlargement in that annulus away from 0. Choose a local square root of \(b\). Put
\[
       u=|Y|e^{i\arg(Y)/2}/M
       = |\mathfrak r/\sqrt b|\ (\mathfrak r/\sqrt b)/M .
\]
This is smooth on each lifted portion with \(Y\ne0\), is bounded by one and, as a function of the lifted \(Y\), has differential of norm \(\le C/M\) and second differential of norm \(\le C/(M |Y|)\). The latter can be singular at \(Y=0\), so we will use a partition **constant near the vertex**.

For \(l\ge0\), form smooth nonnegative partitions \(\chi_{li}(u)\) of the unit disk with at most \(C4^l\) entries, centers \(u_{li}\) of norm at most 2, and support in \(|u-u_{li}|\le C2^{-l}\). Require equivariance under \(u\mapsto-u\), bounded overlap, first and second derivative bounds \(C2^l,C4^l\), and \(\sum |\nabla\chi_{li}|^2/\chi_{li}\le C4^l\), interpreting zero terms as zero. Take \(\chi_{00}=1\). For \(l\ge1\) take a central smooth bump supported in radius \(3\cdot2^{-l}\), identically one up to radius \(2\cdot2^{-l}\), and translates of lattice bumps of radius \(2\cdot2^{-l}\), cutting the latter off smoothly for \(|u|\le 2^{-l}\) and using the full translates for \(|u|\ge 2\cdot2^{-l}\). Take squares divided by their sum, bounded below by a fixed positive constant. This gives the required properties, including constancy on \(|u|\le 2^{-l}\). The same bounds hold for the product family \(\chi_{li}\chi_{l-1,k}\) as a single partition, omitting the zero products, since each fine entry meets only a bounded number of coarse entries. In particular for either partition, writing its members as \(\psi_i\), the actual derivatives in the lifted \(Y\) obey
\[
 \sum_i\frac{|\nabla_Y\psi_i|^2}{\psi_i}+
                 \sum_i|\Delta_Y\psi_i|\le C4^l/M^2 .                \tag{3}
\]
The term \(C2^l/(M |Y|)\) from the Hessian of the flattened coordinate occurs only at \(|Y|\ge M 2^{-l}\).

Define \(g_i\) by the above occupation formula with weight \(\psi_i\), so \(g_i\ge0,\ \sum_i g_i=g\). The densities are on the chosen local base disk. In distributions there
\[
         \Delta g_i=2\operatorname{div}J_i-Q_i+2\pi\gamma_i .         \tag{4}
\]
Here \(J_i\) is the occupation with weight the actual local \(X\)-gradient of \(\psi_i\), \(Q_i\) the corresponding Laplacian, and \(\gamma_i\) the exit distribution tested by \(\psi_i\). Formula (4) is Itô's formula on the normalization for \(\phi(X)\psi_i\) with \(\phi\) compactly supported in the base disk. There is no starting mass on this disk. Away from critical points, the gradient norm is \(|dY/dX|\) times the lifted \(Y\)-gradient norm, and the Laplacian is \(|dY/dX|^2\Delta_Y\psi_i\); the same integrals in brackets follow by localization on the surface itself, without dividing at a critical point. The identity \(\mathfrak r/\sqrt b=\sqrt Y\) on the frame makes this a local function of the lifted \(Y\), though its value can differ on distinct sheets at the same projected point. Conditional Cauchy–Schwarz for occupation and (3) give
\[
     \sum_i\int |J_i|^2/g_i+\sum_i\|Q_i\|_1\le C4^l,
                 \qquad \sum_i\|\gamma_i\|\le1 .                    \tag{5}
\]

On a smaller base disk we claim
\[
            \left\|\sum_i|\nabla g_i|\right\|_2
                           \le C\,2^l\sqrt{1+l}.                      \tag{6}
\]
To prove this convolve (4) on interior disks by a nonnegative approximate identity. Inequalities (5) persist for the smooth versions by Cauchy–Schwarz and positivity. Use a cutoff \(\xi\) supported inside this disk, equal to one on the desired part and with gradient \(O(1/s)\). Write \(a_i=g_i+4^{-l}\) for the mollified values with the indicated shift. Then \(\sum_i a_i\le C\) and \(|\log a_i|\le C(1+l)\). Test each equation by \(\xi^2\log a_i\). With \(D^2=\sum_i\int\xi^2|\nabla g_i|^2/a_i\), the derivative on \(J_i\) costs \(C2^l D\), the terms differentiating \(\xi\) cost at most \(C(1+l)(D+2^l)\) using (5) and \(\int|\nabla\xi|^2\le C\), and the remaining terms cost \(C(1+l)4^l\). Thus \(D^2\le C(1+l)4^l\). Cauchy–Schwarz with \(\sum_i a_i\le C\), then weak lower semicontinuity, proves (6). The same computation for the trivial partition gives the bound on \(\nabla g\). The estimate has no dependence on the number of genuine projected labels.

## 3. Averaged price and its variation

Take \(L=\lceil\log_2(\eta M)\rceil\) for late blocks, \(c_{li}=M u_{li}\). On \(g\ge g_*>0\) set
\[
            F=\sum_i (g_{Li}/g)\,F_{c_{Li}} .
\]
Use the single-level partition for \(g_{Li}\) here. This definition is invariant under changing the local frame by equivariance. The function and its weak derivatives can be defined locally using denominator \(\max(g,g_*/2)\) and clipping the prices from below at \(q-T/3-C'\eta M-1\). On the occupied portion all these operations agree with the desired definitions for \(g\ge g_*\). They yield genuine local Sobolev functions. For each fixed \(N\) the ambient clipped coefficients are locally Lipschitz away from the base puncture. A cutoff in \(b\) outside \(|b|<2r_*\) can be used when a larger disk is considered.

The derivative of \(F\) in which only \(F_{c_{Li}}\) is differentiated is \(O(1/\eta)\) there. In fact \(g_{Li}>0\) requires occupied states with the companion in this partition cell, so the center is within \(C/\eta\) of the actual companion and (2) applies. These assertions are a.e. by disintegration of the positive occupation measure. To bound the remaining derivative, sum the telescoping identities between successive scales. With \(g_{l,i;k}\) the density for the product partition this gives, a.e. on this region,
\[
 \sum_i F_{c_{Li}}\nabla(g_{Li}/g)
   =\sum_{l=1}^L\sum_{i,k}
               (F_{c_{li}}-F_{c_{l-1,k}})\nabla(g_{l,i;k}/g).
\]
The support intersections force center distances \(\le CM2^{-l}\), and the derivative of the level-zero normalized weight is zero. Apply (6) including the derivative of the denominator. We obtain
\[
        \|\mathbf1_{\{g\ge g_*\}}\nabla F\|_{L^2}
            \le C\left(s/\eta+\eta M(1+L)^{3/2}\right),
 \qquad |F-P|\le C\eta M,\quad |\nabla P|\le C M                    \tag{7}
\]
on these localized disks, the last two bounds on \(g\ge g_*\). The first bound is obtained by summing \(C\eta M\sqrt{1+l}\). A region of the annulus separated from 0 by a fixed small multiple of \(s\) is covered by a fixed number of such disks. The bound on \(F-P\) also glues a.e. since the weighted norm uses both cone turns.

Suppose now that the probability of surviving in \(W\) to projected distance \(r\) is at least \(1-p_0\) for a sufficiently small absolute \(p_0\). For every \(s\le r\) the death mass in the radius-\(s\) problem is then \(\le p_0\). Use the centered circles of radius in \([.42s,.44s]\) and the offset circles centered at \(b_0+.48s\) with radius in \([.19s,.21s]\), as in NHA37-displacement §3. In each family discard radii giving a circle within \(c s\) of 0, with \(c>0\) a sufficiently small fixed constant. This costs at most \(2cs\) in the radius variable. On a positive fraction of the remaining circles one has \(g\ge g_*>0\) a.e. Indeed the average in the radius \(v\) of the supremum over the circle of a killed disk kernel with pole \(w\) is bounded by an absolute constant using \(\log(2s/|v-|w-\text{center}||)\); integrate in the death law and use the lower free disk potential. The circles are in the stated annulus. Selecting Sobolev traces by polar integration in (7) and using \(|F-P|\le C\eta M\), we obtain oscillation of the continuous \(P\) bounded on a selected circle by
\[
               C\min\big(Ms,\ s/\eta+\eta M(1+L)^{3/2}\big).         \tag{8}
\]
For the first bound use the direct gradient estimate in (7). The a.e. oscillation control extends everywhere by continuity on each selected circle. There is no need to compare the averaged functions for different killing radii.

The initial centered circle at \(s=r\) intersects the first offset circle, and the offset circles at consecutive dyadic scales intersect, since the offset centers are at distances \(0.24s\) and the radii add to more than \(0.28s\) and differ by less than \(0.12s\). Thus summing (8) along the chain to the starting point, with the unweighted bound at \(s<s_*\), gives an eligible centered circle on which
\[
        |P-P(b_0)|
          \le C\big(r/\eta+\eta M(1+L)^{3/2}(1+\log^+(r/s_*))
                         + M s_*\big).                              \tag{9}
\]
For \(r\le s_*\) use just \(C M r\). The proof used actual occupation and the true companion clock in (3)–(5), not a choice of a larger or smaller root or a reconstruction from the base. It applies without excluding any paths on which another label has large modulus.

## 4. Consequences at both required scales

Retain the projected grid argument of NHA37-displacement §4. The killed region is now (1), and the first and second count properties there used only the Markov law, not the number of sheets. They bound steps of dyadic radius \(r\) in the circle decomposition by \(C(j+|\log r|)\) outside probability \(O(N^{-K})\) for arbitrary fixed \(K\) by increasing constants. There are \(O(j^2)\) steps for \(r\ge s_*=N^{-10}\). In (9), \(L=O(j)\), \(\eta M\le CT/j^5\), so the total additive error other than \(r/\eta\) is bounded by \(C T j^{-1/2}+o(1)=o(T)\). Below \(s_*\) the error is \(O(Ms_* j)\). Consequently a rise of a fixed positive fraction of \(T\) in (1) implies
\[
                      \operatorname{diam} X\ge c T^2/(N j^8)
\]
on that stretch, with the same polynomially small exceptions. This is stronger than the large-gap displacement required in NHD38-escape. In particular there is no longer a need to cap \(T\) at \(\sqrt N\) in choosing \(\eta\).

For the later stage of NHD38-crossing §2 use \(s_*=1/(N T^{10})\) and the compressed grid. With \(T\) as the smaller gap there, \(L=O(\log T)\), \(\eta M\le C T/(\log T)^5\). The retained scales for the compressed path lie between \(s_*\) and \(T^{C_K}/N\), with \(O_K((\log T)^2)\) steps and \(\log^+(r/s_*)=O_K(\log T)\). Thus the extra term totals \(O_K(T/\sqrt{\log T})=o(T)\), the lower scales cost \(O_K(Ms_*\log T)\), and a rise of a positive fraction of \(T\) forces a displacement \(\ge c_K T^2/(N(\log T)^8)\). This is exactly what the area argument there needs. The compressed-clock scan and the proof of the associated probability bounds are treated further in NHA39-2.

These local estimates do not settle the full problem. Their significance is that (1), the genuine anchored field equation and the two conformal coordinate clocks suffice for the crossing part of the high-defect proof. The short anchor, the radial \(1/(4(t-b)^2)\) term, and the actual determination at the other coordinate were retained.