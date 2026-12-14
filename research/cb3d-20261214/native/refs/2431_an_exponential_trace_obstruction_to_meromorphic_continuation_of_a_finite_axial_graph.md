# An exponential trace obstruction to meromorphic continuation of a finite axial graph

## Statement

Fix \(k>0\), a unit direction \(d=e_3\), and the incident wave \(e^{ik Z_3}\) with coefficient one. Take a nonempty bounded path connected open sound-soft material with a connected complete compact smooth one-sided embedded boundary, connected exterior and arbitrary allowed topology. Use Helmholtz in the exterior, Sommerfeld radiation and the outgoing term \(e^{ikr}F/(4\pi r)\). As in the appended two-marking theorem, use the continuation of the total and of its physical conjugate, with the same determination of the distances. Put
\[
 Z_1-iZ_2=t^2,\qquad Z_3=t u,\qquad Z_1+iZ_2=b-u^2 .
\]
Assume exactly the centered nonzero graph hypothesis there. In detail, on a disk of \(b\ne0\) missing the projection of the closed material under \(y\mapsto y_1+i y_2\), take a continuous leading square root on that material and the corresponding near-one corrections. On this determination both totals vanish on a graph \(u=G(t^{-1/h},b)\) for all large complex \(t\) on a finite cover. Here \(G\) is holomorphic through the zero parameter locally over the disk, \(h\ge1\) is an integer, and \(g(b)=G(0,b)\) satisfies \(g^2=b\).

Introduce
\[
 x=1/b,\qquad w=ikt/g,\qquad Y=u/g,\qquad
 Y_g(w,x)=G((wg/(ik))^{-1/h},b)/g .
\]
Thus \(Y_g=1+O(|w|^{-1/h})\) on the initial disk in the new coordinates. By a continuation at zero parameter we mean continuation in \(x\) by joint holomorphic germs in \(x,s\) near \(s=0\), with \(s=w^{-1/H}\) for any fixed positive multiple \(H\) of \(h\). One may take any initial branch.

**Conclusion.** No such continuation along a fixed path in \(x\ne0\) can arrive at a punctured neighborhood of zero on which \(Y_g\), after \(x=q^\ell\) for any integer \(\ell\ge1\), is a meromorphic germ in the two variables \((s,q)\) at \((0,0)\). More precisely, even agreement after the path on one open subdisk of the meromorphic representative, at a regular patch of \(s=0,\ q\ne0\), is impossible. The representative is taken on a sufficiently small bidisk so that it is regular at \(s=0\) for every \(q\ne0\) there. Poles depending on \(s\) and indeterminacy at \((0,0)\) are allowed.

This is a restriction on the continuation of the graph itself. We make no claim that every pair of equal columns gives such a graph or that continuation to the reciprocal origin is automatic. The general uniqueness problem remains open.

## Proof

### What is needed from the physical fields

Choose any point \(x_0\) on the initial disk, put \(w=\omega R\) with \(\omega=x_0/|x_0|\), and let \(R\) tend to positive infinity. For any fixed sufficiently large disk \(|x|<K\) containing the continuation path with margins there are holomorphic functions \(B_R(x,Y)\) on this disk times the whole \(Y\)-plane such that
\[
 \begin{split}
 &B_R(0,Y)=0,\qquad
 \sup_{x\in K',\ |Y|\le R^{1/2}}\log^+|B_R(x,Y)|=o(R),\\
 &B_R(x,Y_g)=\exp\{w(Y_g-1)/x\}+O(e^{-cR})
                     \quad\text{near }x_0 .                          \tag{1}
 \end{split}
\]
Here \(K'\) is any compact subdisk, the last estimate is on a fixed open neighborhood, and \(c>0\) may depend on the disk and history. Appendix A proves (1) using the transform estimates of Appendix B. No agreement of physical determinations at newly occupied offsets is used.

We first prove an elementary obstruction to an exponentially accurate monic equation, then use it with a finite product over all inverse images of a rescaled height. This avoids following any moving pole of the graph.

### A monic equation on a shrinking circle

Suppose \(N\ge1,\ 0<b_0<b_1,\ d_0>0\) are fixed. On a neighborhood of the annulus \(R^{-b_1}\le|v|\le R^{d_0}\) let \(a_{j,R}\), \(0\le j<N\), be holomorphic with \(\log^+|a_{j,R}|\le o(R)\) uniformly there. Then for \(|\omega|=1\)
\[
 P_R(v)=e^{N\omega R v}+\sum_{j=0}^{N-1}a_{j,R}(v)e^{j\omega Rv}
\]
cannot satisfy
\[
               \sup_{|v|=R^{-b_0}} |P_R(v)|\le e^{-cR}              \tag{2}
\]
on an unbounded sequence for a fixed \(c>0\). All arguments below may be restricted to such a sequence.

Choose a small fixed \(\gamma>0\) with \(\gamma<b_0/2\). On \(|v|=R^{-\gamma/2}\) the upper logarithm is \(o(R)\). By the maximum principle on the annulus, interpolating in log radius with (2), on \(R^{-\gamma}/2\le|v|\le 2R^{-\gamma}\) one has for all large \(R\)
\[
                  \log |P_R|\le -c_1\gamma R ,
\]
where \(c_1>0\) is independent of sufficiently small fixed \(\gamma\). This follows since the weight of the small circle is at least \(\gamma/(3b_0)\). Truncate the Laurent series of all coefficients to powers from \(-m\) to \(m\), with
\[
             m=\left\lceil C_1\gamma R/\log R\right\rceil .
\]
Choose \(C_1\) large depending only on \(b_1,d_0,c_1\). Cauchy at the two original coefficient radii bounds the discarded tails on this middle annulus by
\(\exp(o(R)-m\min(b_1,d_0)\log R/3)\). Thus the truncated expression is bounded by \(\exp(-c_1\gamma R/2)\), absorbing the \(o(R)\) cost of the exponentials there. These constants can be fixed before taking \(\gamma\) smaller.

Change variables to \(z=\omega Rv,\ L=R^{1-\gamma}\), and multiply the truncated expression by \((z/L)^m\). The result \(P\) is
\[
              (z/L)^m e^{Nz}+\sum_{j<N}p_j(z)e^{jz},
                 \qquad\deg p_j\le 2m.
\]
On the disk \(|z-L|\le L/4\) its upper logarithm is \(\le -c_1\gamma R/3\), since \(m=o(R)\). Apply
\[
              \mathcal D=\prod_{j=0}^{N-1}(\partial_z-j)^{2m+1}.
\]
Only the first term survives. At \(z=L\) the value is at least \(e^{NL}\), by expanding the shifted factors \((\partial_z+N-j)^{2m+1}\) on the monomial, all contributions being nonnegative. On the other hand with \(n=N(2m+1)\), Cauchy and the absolute coefficient sum give
\[
 |\mathcal D P(L)|\le
 e^{-c_1\gamma R/3}(1+N)^n\max(1,4n/L)^n .
\]
Here \(n\le 3NC_1\gamma R/\log R\) eventually and \(\log^+(4n/L)\le2\gamma\log R\). For sufficiently small fixed \(\gamma\) this tends to zero. This contradiction proves the obstruction.

### The reciprocal origin

Suppose the forbidden continuation exists. In the final chart write
\[
             f(s,q)=\frac{Y_g(s,q^\ell)-1}{q^\ell} .
\]
This is a meromorphic germ at \((0,0)\), \(f(0,q)=0\) for \(q\ne0\). In (1) take \(s=(\omega R)^{-1/H}\) with the fixed choice of branch. For any fixed sufficiently small \(r_0>0\), on \(|q|=r_0\) we have
\[
 \big| B_R(q^\ell,1+q^\ell f(s,q))-e^{w f(s,q)}\big|
                  \le e^{-c_2 R},                                  \tag{3}
\]
with a possibly smaller \(c_2>0\). Indeed on all fixed compact continuation charts away from the reciprocal origin the graph remains \(1+O(|s|)\) by the identity theorem at \(s=0\). Both terms are bounded by \(e^{o(R)}\). A small disk of exponential accuracy propagates to any fixed finite chain of overlapping disks by the three circles inequality, using a larger disk of this subexponential bound at each step. This applies in the \(x\)-coordinate along the path and then the \(q\)-coordinate on any fixed closed subannulus of the final regular patch. Use finitely many disks for the circle. The parametrization \(q\mapsto q^\ell\) need only be locally invertible there.

If \(f\) is holomorphic at \((0,0)\), both functions in (3) are holomorphic inside the circle and \(f(0,0)=0\). At \(q=0\) the first term vanishes while the second has modulus at least \(e^{-o(R)}\). This is impossible by the maximum principle.

Otherwise write \(f=A/D\) with holomorphic germs and \(D(0,q)\) not identically zero, cancelling any common powers of \(s\). Such cancellation suffices by regularity at generic \(q\ne0,\ s=0\). In the expansion
\[
                       f(s,q)=\sum_{j\ge1} f_j(q)s^j
\]
at fixed \(q\ne0\), the coefficients are meromorphic at zero by division of series. At least one has a pole. Indeed, if all were holomorphic at zero, Cauchy bounds on a fixed small \(q\)-circle and the maximum principle would give normal convergence on a bidisk about \((0,0)\) with that same \(q\)-radius. The resulting equality after multiplication by \(D\) would make \(f\) holomorphic as a germ.

Take the first pole index \(j\), and put
\[
 f_0(s,q)=\sum_{1\le i<j} f_i(q)s^i,\qquad
 f(s,q)=f_0(s,q)+s^j\,N_0(s,q)/D(s,q).
\]
The numerator \(N_0\) is holomorphic by the vanishing of the first \(j\) coefficients of \(A-D f_0\) for \(q\ne0\), hence also at zero. Let \(d=\operatorname{ord}_{q=0}D(0,q)\). Then \(d\ge1\), and
\[
        N_0(0,q)/D(0,q)=C q^{-m}(1+O(q)),\qquad C\ne0,\quad
                       1\le m\le d .
\]
Shrink \(r_0\) so \(D(0,q)/q^d\) is nonvanishing on the closed disk and all the available holomorphic germs are defined with margins.

Fix \(0<\alpha'<1/(H(d+1))\) small. Throughout
\(R^{-\alpha'}\le|q|\le r_0\) the denominator stays bounded below by \(c_3|q|^d\), since its change is \(O(R^{-1/H})\). Hence \(f=o(1)\) there. By (1), the difference in (3) on the smaller circle has upper log \(o(R)\). For a fixed \(0<\alpha<\alpha'\), interpolation in log radius with (3) gives the same exponential accuracy, with smaller constant, throughout
\[
             c_4 R^{-\alpha}\le|q|\le C_4 R^{-\alpha}              \tag{4}
\]
for every fixed \(0<c_4<C_4\). On this ring, \(N_0(s,q)/D(s,q)=C q^{-m}(1+o(1))\) uniformly, using the orders \(d-m,d\) and the same perturbation estimate.

Define
\[
     b_0=j/H-\alpha m>0,\qquad b_0<b_1<j/H,\qquad d_0=1/4 .
\]
For \(R^{-b_1}\le |v|\le R^{d_0}\) the holomorphic equation in \(q\)
\[
                   vD(s,q)-s^j N_0(s,q)=0                         \tag{5}
\]
has exactly \(d\) roots inside \(|q|<r_0\) counting multiplicities and none on its boundary. Indeed after division by \(v\) it is a uniform perturbation of \(D(0,q)\) on the circle. For \(|v|=R^{-b_0}\) at least one root lies in (4), with \(D\ne0\) there. To see this, on scaling \(q=R^{-\alpha}Q\), the ratio \(s^j N_0/(vD)\) is a nonzero coefficient of modulus \(|C|\) times \(Q^{-m}(1+o(1))\). Choose the two fixed radii so that the leading modulus is greater than two on the inner circle and less than one half on the outer. The change of winding of the ratio minus one gives \(m\) roots in the ring.

Use all \(d\) roots of (5), including any coincidences, in
\[
  P_R(v)=\prod_{q_i}
  \left[e^{wv}-
       e^{-w f_0(s,q_i)}
       B_R\big(q_i^\ell,\,1+q_i^\ell(f_0(s,q_i)+v)\big)\right].       \tag{6}
\]
Each expression following the minus sign has modulus \(\le e^{o(R)}\) on the entire specified annulus since \(f_0=O(|s|)\) and the height argument lies within \(R^{1/2}\). Thus (6) is a monic polynomial in \(e^{wv}\) of degree \(d\) with all other coefficients holomorphic in \(v\) and bounded by \(e^{o(R)}\). For holomorphy, each power sum of the second expressions is the integral of its corresponding holomorphic power times the logarithmic \(q\)-derivative of the left side of (5), on the fixed \(q\)-circle divided by \(2\pi i\). Apply Newton's identities. This argument requires no choice of labels or generic splitting.

On \(|v|=R^{-b_0}\) the root in (4) has \(f=f_0+v\), so (3) propagated to (4) makes its factor in (6) exponentially small. Every other factor has upper logarithm \(o(R)\) there. This contradicts the monic obstruction with \(N=d\), completing the proof subject to (1). In particular the loss from angular truncation in the monic argument is handled even when there is no power saving in the subexponential bound of (1).

### Appendix A. The sectorial amplitude in (1)

We give the needed version of the endpoint calculation of the native author records 75-EG1 to 75-EG3. Only the outgoing sign and one fixed ray \(w=\omega R\) are needed. In this appendix \(F(\lambda,b,u)\) denotes the coefficient transform of the correction, distinguished by its arguments from the far pattern. All references to the two-marking theorem below refer to the full text in Appendix B (R2425), including its internal appendices. In this notation \(T=ikt,\ W=T/g=w,\ x=1/b,\ Y=u/g,\ U=Tg=W/x\).

#### Order of the continued transform

Endpoint Borel growth. Assume exactly R2425, nonzero graph centered to P=0, with the root g=√b selected by the graph and the common physical marking. In the fixed-u Borel transform
 F(λ,b,u)=Σ_{n≥0} n![T^n] S_ε(T,b,u) λ^{−n−1},   T=εikt,
the continuations of R2425 Appendix I have order ≤1 in u in the following sense (take ε=+1 below). On every compact continuation chain from large λ avoiding 0,±g and b near a fixed initial b0, for any η>0
              |F|≤ C_η exp(C_η |u|^{1+η}).                         (1)
We include the details, since exponential type at all continuations is not given in that proof.

For the cosine part C/t, use R2425 (C), (A) also for K_j, and Appendix I (12). For j≥0, let n=2m−1−j≥0; only that parity contributes to ∂_u^j F at u=0. The n-th transformed coefficient, suppressing the common εik, is
   Σ_{l≥0} (2m−1−j)! ∂_ζ^{j+2l} J_{m+2l}(b,0) /
                    [ 4^{m+2l} l! (m+2l)! (m+l)! ].
Here J_n is the coefficient of (b−p)^{−n−1} in K. Write m=m0+a, m0=ceil((j+1)/2), d=2m0−1−j∈{0,1}. The coefficient of index a≥0 is formed from the tail starting at m0+2l of K_{j+2l}, in z=λ^{-2}=(b−p)^{-1}. On any compact path this divided tail Σ_{a≥0} J_{m0+2l+a}^{(j+2l)} z^a continued from small z has bound
         C^{j+l+1} ((j+2l)!)^{1+β}
for every β>0. Indeed subtract the finite initial terms and divide by z^{m0+2l+1} away from zero using (A), and use Cauchy for the tail in the initial disk.

The remaining multiplier on z^a, apart from 4^{−m0−2l}/l! and a global λ^{−d−1}, is
   (2a+d)!/[4^a (a+m0+2l)! (a+m0+l)!]
 = (2a+1)^d Γ(a+1/2)Γ(a+1)/
           [√π Γ(a+m0+2l+1) Γ(a+m0+l+1)].
The two gamma ratios are beta integrals just as in R2425 Appendix I (14). More explicitly a multiplier Γ(a+c)/Γ(a+c+s) for c=1/2 or 1, s>0, acts by integration on [0,z] of H(w)(w/z)^{c−1}(1−w/z)^{s−1} dw/(zΓ(s)). Use respectively s=m0+2l+1/2 and m0+l, applying the two operators successively. The arcs transported with the endpoint as in that appendix have uniform lengths, uniform upper and lower Lipschitz constants and compact charts. Endpoint factors have at worst inverse square root singularities, giving bounds C^{s+1}/Γ(s) on such chains. For successive operators use the same construction on the compact family of subpaths, fixing the initial germs at zero. The factor (2a+1)^d costs one derivative on slightly larger chains. Thus the l term is bounded by
     C^{j+l+1} ((j+2l)!)^{1+β}/[l! (m0+2l−1)! (m0+l−1)!].
Use (j+2l)!≤C^{j+l} j!(l!)², ((m0−1)!)²≥j!/C^{j+1} and (2l)!≥(l!)². The result is summable in l for 0<β<1, with bound C^{j+1}(j!)^β on ∂_u^j F at zero. In a sufficiently small initial z disk the absolute series estimates also justify the coefficient calculation. Entire dependence in u and the asserted order bound follow by Taylor expansion with arbitrarily small β.

For the sine part use the plane integral at the end of the main proof in R2425. Here are details of the finite harmonic formula. Up to a fixed scalar the degree \(n\) radial multiplier is obtained by applying \(H_n(\partial_Z)/(ik)^n\) to \((e^{ikr}-e^{-ikr})/r\), where \(H_n\) is a normalized degree \(n\) harmonic and \(r^2=Z\cdot Z\) (use the chosen root \(r=t\sqrt b\)). This follows by differentiation of the integral of the constant angular density. Trace freeness gives \(H_n(Z)(r^{-1}\partial_r)^n\) for the action of the differential polynomial on radial functions. On writing the result as \(H_n(Z/r)\) times a sum of the two exponentials divided by \(r\), the multiplier on the positive exponential is
\[
            \sum_{p=0}^n \left(\frac{i}{2kr}\right)^p
                      \frac{(n+p)!}{p!(n-p)!}.
\]
This follows by starting at \(1\) and taking the recursion \(B_{n+1}=B_n+(B_n'-(n+1)B_n/r)/(ik)\). The other exponential has the same coefficient bounds by changing the sign of \(k\) and taking the parity factor. Thus the coefficient for power \(p\) costs at most \(C^{n+1}n!/(n-p)!\) by \(\binom{n+p}p\le 4^n\).

In variables r=t√b, Y=u/√b, W₁=t/√b and V=(1−Y²)/W₁, each angular harmonic of degree n and signed weight m, −n≤m≤n, is T^m times a polynomial of Y of degree ≤n−m and coefficients bounded by C^{n+1}. This follows by pairing W₁,V in its homogeneous polynomial, also when m<0. Its coefficient g_{nm} in the regular density satisfies
     |g_{nm}|≤C^{n+1}/n!,         |g_{nm}|≤C_γ γ^n n!/(n+|m|)!
for every γ>0 by R2425 (H) and the physical compact support. A radial term of order p, 0≤p≤n, multiplies this by a constant at most C^{n+1} n!/(n−p)! and by T^{-p−1} exp(±gT), by the explicit radial polynomial. On compact continuation chains, the transform of T^l exp(±gT) has bound C^{|l|+1} l! if l≥0 and C^{|l|+1}/(−l)! otherwise. The latter follows by successive integration from a large λ, retaining the λ^{-1} coefficient terms as in R2425 Appendix I, final appendix (6). With l=m−p−1 the net factor apart from the angular polynomial and coefficient is therefore at most
                    C^{n+1} n!/(n−m)! .
For l≥0 use (n−p)!≥(n−m)! (m−p)!, and for l<0 use the binomial bound on (n−m)! in terms of (n−p)! (p−m)!. Both are valid for all indicated weights. The physical estimate after multiplication gives C^{n+1}/(n−m)!, and the second gives C_γ(Cγ)^n for m≥0 by factorial log convexity. For m<0 the first bound already gives arbitrary geometric decay. Interpolate with a fraction β of the geometric bound chosen sufficiently small in base. This sums over n,m,p with growth bounded by C exp(C|Y|^{1/(1−β)}). The initial equality follows on a large T circle where the regular spherical series converges normally (its two separate signed sums need not converge). Indeed for the sum this follows from the plane integral and real-sphere normal convergence of the density expansion, and each separate finite term has the stated transform. At large λ the geometric bounds justify passage in all nonnegative Laurent coefficients and in the transformed germ. This proves (1) without claiming finite type.

#### Continued singular germ through zero reciprocal offset

Regular endpoint evolution all the way to x=0, a statement about singular germs. Use the preceding order estimate. For each incident sign separately use g=√b selected by the graph, W=T/g, x=1/b, Y=u/g, U=W/x=Tg, and at the endpoint λ=g use coordinates
           s=g(λ−g),       p=b−λ²=−2s−xs²,      r=u/λ=Y/(1+xs).
Take the germ on the continuation from λ/g large positive down toward 1, retaining all subsequent turns about that endpoint. Put H=λ F. For any fixed x disk |x|<K containing a point x0 in the initial patch, there exist a>0 and H^0(p,x,r) holomorphic on the log cover of 0<|p|<a times the x disk times the full r plane, of order ≤1 in r in the sense of (1) in the order calculation of this appendix, with the following properties:
* On an initial neighborhood of x0, H−H^0 is ordinary holomorphic through p=0. This means the difference extends single valued from the specified history, including every turn.
* H^0 solves exactly the homogeneous equation
       4(1−px) H^0_{px}+x(2+4E)H^0_x−[∂_r²−(E+1)(E+2)]H^0/(1−px)=0,
       E=r∂_r .                                                       (2)
The H^0 for different choices of K,a and the auxiliary base point in p agree modulo ordinary holomorphic germs at p=0 on common x disks after shrinking p, with the histories aligned.

In fact the equation for H follows from R2425 Appendix I final appendix (5), dividing by −x and changing b=1/x. Its forcing is holomorphic through p=0 for x near x0. The terms there arising from the negative Laurent coefficients c_{−1},c_{−2} are entire of order at most one in u: take |T|=C(1+|u|) with C sufficiently large and use the actual source bound on the initial tilt disk. The λ powers there are regular at λ=g≠0.

Take a so small that |px|<1/2 on the product, shrinking further to work with margins. Prescribe H^0=H on x=x0 and constant in x with that same initial value along p=p_i≠0 on one chosen nearby lift. Solve the characteristic initial problem for (2) by integration in p from p_i on the indicated paths and in x along line segments from x0. For detail divide by 4(1−px), integrate the H_x term by parts in x, and iterate. The unknown terms are single p integrations with polynomial operator of order ≤1 in E, or double integrations in p,x of angular order ≤2. On polynomials in r of degree n with coefficient sum norm at radius R≥1 these operators cost C(n+1) or C(n+1)^2 with constants independent of R. For j single and l double integrations the ordered simplices cost L^{j+l} K_1^l/((j+l)! l!) with L,K_1 fixed by compact path and disk lengths. The sum including all orders of the factors is at most exp(C'(n+1)) by bounding the two factorial sums separately, writing (n+1)^{j+2l}=(n+1)^{j+l}(n+1)^l. Thus polynomial initial terms of degree n cost at most C_1^{n+1} in this norm. The initial coefficient bounds C_β^{n+1}/(n!)^{1−β} for every small β>0 from the preceding order estimate therefore give normal convergence and the asserted order, by summing the monomials. Local holomorphy, the equation and overlap follow by integration and uniqueness of the mixed Taylor series with the two traces, so continuation on the log cover is legitimate. A forcing of the above order is handled by including its double integral as another initial term.

For the difference near x0 the traces are zero at x=x0 and ordinary holomorphic in x along p=p_i. The forcing is regular in p on the disk. Solve the same initial problem for this difference throughout the ordinary p disk using the regular right side; mixed Taylor uniqueness on the lift near p_i identifies it with H−H^0. This proves the first assertion. For two H^0 the difference is regular near x0 and solves (2). Take any common p_i on the aligned histories, use its difference trace and the zero difference on x=x0, and solve on the whole common ordinary disk in p by precisely the same argument. This establishes compatibility, including x=0. This is regularity of the singular class. It is not continuation of the whole scattered field to a new physical sheet.

#### The endpoint integral

Use a fixed slit for \(s'=g(\lambda-g)\) at the endpoint (this \(s'\) differs from the small graph parameter \(s\)). We have \(p=-2s'-x(s')^2\) and \(r=Y/(1+xs')\) in the preceding calculation. Near \(x_0\) start with \(\lambda/g>1\) and continue from the large-\(\lambda\) germ. Choose the corresponding determination of \(H^0\) in (2) of this appendix, initially with the contour entering from one side of the slit, and keep that lift in the following integral. Take a small finite Hankel contour \(\Gamma\) about zero in \(s'\), running in from a fixed small point in the direction of \(-1/x_0\), around zero once counterclockwise, and back to that same point on the next determination. Its radii are so small that \(p\) is on the indicated punctured disk and \(|xs'|<1/2\) throughout the whole \(x\)-disk. The lift of \(p\) along the contour extends holomorphically in \(x\) by the nonvanishing of \(1+xs'/2\). Define
\[
 B_R(x,Y)=\frac{x}{2\pi i}
       \int_\Gamma e^{w s'} H^0(-2s'-x(s')^2,x,Y/(1+xs'))
                      \frac{ds'}{1+xs'} .
\]
This is holomorphic in \(x,Y\) and vanishes at \(x=0\). The contour's inner radius can be reduced to any smaller fixed positive number \(\rho\), keeping the two radial segments on their specified lifts. The upper logarithm is at most \(\rho R+o(R)\) on the stated height range, since the order bound of this appendix with e.g. exponent \(3/2\) costs \(O(1+R^{3/4})\) on every such fixed compact contour family. The segments are in a decaying direction. Letting \(\rho\) decrease proves the bound in (1).

On the initial chart, near \(x_0\) and at bounded \(Y\), the nonnegative Laurent part of the correction \(S_+\) is
\[
                  (2\pi i)^{-1}\oint e^{T\lambda}F(\lambda,b,u)\,d\lambda
\]
on a large positive circle by its definition. The negative Laurent part is \(O(1/R)\) there locally uniformly. Deform the large circle in \(\lambda/g\) around \([-1,1]\), outside which the continuation from infinity is single valued since one large circle generates the fundamental group and fixes the germ. Continuation off \(0,\pm1\) is supplied by Appendix B. Isolate a small loop around \(1\) based at a point just below \(1\) on the real axis, entering from the two banks of the slit in succession. More precisely take the remaining path along the two sides of the segment with detours around \(0,-1\), with the ends tending to that base point on the two continuations. Both determinations are regular at the base point. This deformation is obtained by first keeping the bank endpoints separate and then taking their limit. On the remaining compact paths \(\Re(\lambda/g)\le 1-c_0\) for some \(c_0>0\), with bounded imaginary part. Since \(Tg=w/x\) is positive real for \(x=x_0\), the remainder after division by \(\exp(Tg)\) is \(O(e^{-cR})\), also in a smaller neighborhood of \(x_0\) and including the negative Laurent part.

In the loop integral use \(F\,d\lambda=x H\,ds'/(1+xs')\) and \(T\lambda=Tg+w s'\). Replacing \(H\) by \(H^0\) integrates a holomorphic germ around a closed small loop and makes no change. At \(x_0\) the loop is exactly of the form chosen for \(\Gamma\). For nearby \(x\) the base point in \(s'\) stays in the decaying half-plane at uniform distance from its edge. Joining it to the fixed one on the two determinations costs \(O(e^{-cR})\) after the same normalization. Hence on that neighborhood
\[
                    e^{-Tg}S_+ = B_R(x,Y)+O(e^{-cR}).
\]
On the exact graph \(S_+=e^{Tu}=e^{TgY_g}\). This proves (1). No estimate on a whole fixed-tilt continuation through the material has been invoked.

### Appendix B. Sharp estimates for both markings through occupied offsets at every power-small tilt

#### Statement

Use a bounded nonempty path connected open solid with connected complete compact smooth one-sided embedded boundary and connected own exterior, of arbitrary topology, at a prescribed real wave number \(k>0\), unit incident direction \(d\) taken as third axis, incident wave \(e^{ik Z_3}\) of coefficient one and outgoing normalization \(e^{ik r}F/(4\pi r)\). Use both physical corrections \(S_\epsilon\), so the total and its conjugate are \(e^{\epsilon ikZ_3}-S_\epsilon\), \(\epsilon=\pm1\). Green's representation after extension by zero gives
\[
 S_\epsilon=\int \frac{e^{\epsilon ik r_y}}{r_y}\,d\mu_\epsilon(y)
\]
with the physical conormal into the fluid times area divided by \(4\pi\) for the plus measure and the conjugate measure for the minus. We use complex bilinear squares. With \(q=y_1+i y_2\) set
\[
 Z_1-iZ_2=t^2,\quad Z_3=tu,\quad Z_1+iZ_2=b-u^2,\qquad
 T=\epsilon ikt,\quad X=T^2,\quad \zeta=u/T,\quad
 r_y=t\sqrt{b-q-2u y_3/t+(|y|^2-(b-u^2)\bar q)/t^2}.
\]
On an open disk of \(b\ne0\) missing the projection of the closed solid, use a continuous leading square root over the solid, with the consequent near-one correction. Suppose both totals vanish on
\[
 u=G(t^{-1/h},b),\qquad G(0,b)^2=b ,
\]
where \(h\) is a positive integer and \(G\) is holomorphic through parameter zero locally over the disk. Use the same root determination for the signs, all large \(t\) on the cover. This is the nonzero-slope hypothesis after centering. The theorem concerns that hypothesis only.

Write \(\mathcal L\) for the real-line integral
\[
 \mathcal L(b,\zeta)=\int \frac{\cosh\sqrt{-B_y G_y}}{\sqrt{G_y}}\,d\mu_\epsilon(y),
\quad G_y=b-q-2\epsilon ik y_3\zeta-k^2\bar q\zeta^2,\quad B_y=-k^2\bar q .
\]
On the universal cover of \(b\ne0\), every continued coefficient \(L_j=\partial_\zeta^j\mathcal L(b,0)\) satisfies on compact sets
\[
                 |L_j|\le C_\eta^{j+1}(j!)^{1+\eta}
                  \qquad\text{for every }\eta>0.                    \tag{A}
\]
The same estimate holds for the continued integral transform \(K_j\) specified below, on every compact path with its history avoiding \(p=0,b\), and also on the large-\(p\) initial branch. Here \(p\) is an auxiliary offset.

Fix any \(0<\delta<1\) and \(D>1\). For each large real \(R\) there are holomorphic functions \(\widetilde S_{\epsilon,R}\) on the log cover of \(b\ne0\), \(T\ne0\), \(\zeta\in\mathbb C\) (single valued in \(T\)), with the following properties on arbitrary fixed compact subsets in the lifted offset and for
\[
            R/2\le |T|\le 2R,\qquad |\zeta|\le R^{-\delta}.
\]
All estimates permit fixed enlargements in the displayed ranges.

* On compact parts of the initial disk, on its initial lift, the error from the actual \(S_\epsilon\) is at most \(\exp(-c R^D\log R)\) with \(c>0\). This holds for both markings, interchanged by \(T\mapsto-T\) at fixed \(b,\zeta\).
* Throughout the continued range the residual \((\Delta_Z+k^2)\widetilde S_{\epsilon,R}\) has that same bound, with possibly smaller \(c>0\). The sum for opposite markings is exactly the entire physical sine term. One may also differentiate the error and the residual any fixed number of times in spatial coordinates.
* Uniformly throughout that range,
\[
          \log|\widetilde S_{\epsilon,R}|
                    \le |\Re(T\sqrt b)|+o(R).                        \tag{B}
\]
Thus the same estimate holds for the actual marked corrections on the original disk, even on all \(|u|\le C R^{1-\delta}\). The roots of \(b\) in the bound are interchangeable.

This gives control to arbitrary exponential accuracy even on offset paths crossing the projection of the material. We do not assert convergence on any fixed tilt neighborhood after such a crossing. An identity on the graph in the starting disk is not asserted to continue as an exact graph through a singularity. The original uniqueness problem is open.

#### Proof

##### The two continuation inputs

Appendix I below contains the integral identities, continuation arguments and estimates being used. Its \(P\) is now zero. Its equation numbers are local. For each sign, in its notation, write \(C=t\int\cos(k r_y)/r_y\,d\mu_\epsilon\), and let \(B(X,b,\zeta)\) be its entire auxiliary function (4), with coefficients \(B_n\) and \(J_n=4^n(n!)^2B_n\). The pertinent identities, initially on the physical chart, are
\[
 C=\sum_{l\ge0}\frac{1}{l! X^l}\partial_\zeta^{2l}\partial_X^l B,
\qquad K(b,p,\zeta)=\sum_{n\ge0}\frac{J_n(b,\zeta)}{(b-p)^{n+1}},
\qquad \partial_b K=\frac{\partial_b\mathcal L}{b-p}.               \tag{C}
\]
The first is the binomial expansion of (6) in Appendix I. It is normally convergent at large \(|X|\) with a fixed small tilt margin. Write \(K_j=\partial_\zeta^j K(b,p,0)\).

For clarity the inputs from the appendix are these. Each \(L_j\) continues along every offset path missing zero. With \(b\) initially fixed, \(K_j\) continues from infinity along every finite path in \(p\) missing \(0,b\). On such compact chains its derivatives in tilt as indexed by \(j\) have bound \(C_\alpha\alpha^j(j!)^2\) for any fixed \(\alpha>0\), by (17). Around \(p=b\) on a suitable approach the change is \(2\pi i L'_j(p)\), by (16). These inputs do not require exponential type in the transverse argument after continuation.

##### Subharmonic estimates and monodromy

First, on the log cover of \(b\ne0\) each \(L_j\) has compactwise bounds \(C^{j+1}(j!)^2\). This follows from (17) for the two germs in the jump, continued along the path with the initially chosen anchor off the path as in Appendix I, then integration for the derivative. Arbitrary compact sets use finitely many such paths with endpoint neighborhoods. At the initial disk the bound improves to \(C^{j+1}j!\) by the initial tilt margin. In the log coordinate this improvement to every exponent \(1+\eta\) on all compact sets follows even by the three-circles theorem. Take a small closed disk at an initial point, any fixed larger disk with that center, and then an arbitrarily large fixed outer disk. The interpolation weight on the outer exponent 2 tends to zero. This proves (A) and also (A) for \(L'_j\) by Cauchy's estimate.

Fix \(b=b_0\) in the initial disk. On path charts of \(p\ne0,b_0\) consider the decreasing limit of upper regularized tail suprema
\[
       h_*=\lim_{N\to\infty}
                 \left(\sup_{j\ge N}\max\{1,\log|K_j(b_0,p)|/\log(j!)\}\right)^* ,
       \qquad N\ge2 .
\] In detail, the tail suprema are locally uniformly bounded above by (17); their upper regularizations are subharmonic by taking a sequence approaching a supremum and applying the disk submean inequality with the common upper bound. The limit is subharmonic and between 1 and 2. A uniform upper bound on smaller compact sets with any arbitrarily small fixed slack over its supremum then holds for all late terms, by compactness and upper semicontinuity of the decreasing tail envelopes.

This envelope is single valued. Choose a based positive turn about \(b_0\) approached as in (16), using an access path from large \(p\) around the short segment there, and a large circle enclosing both punctures. They can be chosen as generators: use a simple access arc from the large circle to the small one disjoint from the auxiliary short segment except for going around its endpoint, cutting the twice-punctured disk between these two circles. The large circle fixes the initial branch. The other generator changes it by a branch of \(2\pi i L'_j(p)\), of exponent at most \(1+\eta\) for every \(\eta>0\) on every further path. The reverse change is the negative of a continued increment. Consequently each finite word changes the original branch by a finite sum of terms with this same bound. It follows by the triangle inequality in both directions that the envelopes agree on all sheets. The bounded descended function extends subharmonically through the two punctures and is constant by Liouville. It equals 1 near infinity by the initial tilt margin. We have proved the bound (A) for \(K_j\) on its fixed-offset continuation paths.

For moving \(b,p\) we start with \(p\) large and an anchor \(b_0\) in the original disk off the projected \(p\)-path, which is possible for piecewise smooth paths. Transport an arc \(\gamma\) from \(b_0\) to \(b\) with the moving endpoint and puncture, avoiding \(0,p\). Start with a short arc on the initial disk. Then
\[
         K_j(b,p)=K_j(b_0,p)+\int_\gamma \frac{L_j'(v)}{v-p}\,dv       \tag{D}
\]
continues the initial germ by (C). To arrange the arcs one can also take \(b_0\) off the \(b\)-path, then transport by smooth isotopies fixing \(0,b_0\), using disjoint small disks about \(p,b\) with vector fields equal to their velocities near their centers. There is a positive separation on the compact paths. Lengths and log lifts of the arcs stay bounded and they stay uniformly off the punctures. Small local changes use short terminal connectors and leave the remainder off the pole. Cauchy's theorem on the lifted arcs gives compatible holomorphic germs, including joint neighborhoods. This proves (A) for the indicated \(K_j\) with the parameters moving. All continuation statements here use finite, piecewise smooth paths, which also suffice for the monodromy theorem on the open parameter domains.

##### Contours and the range of the estimates

For \(B^{[j]}=\partial_\zeta^j B(X,b,0)\), initially
\[
 B^{[j]}=-\frac1{2\pi i}\oint K_j(b,p)\,I_0(\sqrt{(b-p)X})\,dp,\qquad
 I_0(\sqrt v)=\sum_{n=0}^\infty\frac{v^n}{4^n(n!)^2}.                 \tag{E}
\]
Use a large positive circle. The sign follows since the residue of \(1/(b-p)\) is \(-1\). For any continued offset, the same formula on a sufficiently large contour follows by (D), keeping the entire offset path in the interior. These entire functions of \(X\) on the log cover are well defined by analytic continuation. In fact the contour can be taken arbitrarily close to the segment \([0,b]\), winding once about it. To see this, at the endpoint use the germ of \(K_j\) from large \(p\). This germ continues along all paths in the complement of that segment by (D), and is single valued there since an exterior circle generates the fundamental group and fixes the germ. Homotopic transport over the large outer circle returns the same germ there since the series at infinity is an ordinary power series, also after the offset continuation by (D). This proves the contour deformation. One may use \(p=b v\) with \(v\) on a fixed thin contour about \([0,1]\); compact uniformity follows by taking finitely many offset neighborhoods and compact contour arcs with their continued germs. The path arguments apply for any finite number of turns in the offset.

For any \(\tau>0\) we can take this contour so close to the segment that
\[
         |\Re(T\sqrt{b-p})|\le |\Re(T\sqrt b)|+\tau R
\]
throughout the parameter range in the statement. This follows by uniform continuity up to sign, including at \(p=b\). Differentiating the kernel \(l\) times in \(X\) costs at most
\[
                \frac{(|b-p|/4)^l}{l!}\,e^{|\Re(T\sqrt{b-p})|}.
\]
Indeed after removing the prefactor with its complex power, the series is the average of \(e^{T\sqrt{b-p}\,x}\) with probability density proportional to \((1-x^2)^{l-1/2}\) on \((-1,1)\), by integration of the even powers. Hence, on each such compact family,
\[
 |\partial_X^l B^{[j]}|
     \le C^{j+l+1}(j!)^{1+\eta}(l!)^{-1}
                    \exp\{|\Re(T\sqrt b)|+\tau R\} .                 \tag{F}
\]

Take \(N=\lceil R^D\rceil\) and define
\[
      \widetilde C=\sum_{j,l=0}^N
            \frac{\zeta^j}{j!\,l!\, X^l}\,\partial_X^l B^{[j+2l]} .
\]
With \(0<\eta<\delta/(4(D+1))\), (F) bounds the terms by the displayed exponential in (F) times
\[
   C^{1+j+l} (j!)^\eta(l!)^{2\eta} R^{-\delta j-2l}
       \le C^{1+j+l}R^{-\delta j/2-l} .                              \tag{G}
\]
This uses \((j+2l)!\le C^{j+l}j!(l!)^2\). It also holds for \(j,l\le N+3\) and on fixed enlargements with adjusted constants. Summing and taking \(\tau\) arbitrarily small gives (B) for \(\widetilde C\). On the original chart we have the full convergent expansion by (C), with the stronger initial tilt bounds from the original large contour and \(\eta=0\) in (F), allowing \(e^{C R}\) in place of its exponential. Thus either tail beyond the cut costs at most \(\exp(-c R^D\log R)\), since \(D>1\).

In the entire continued region \(4\partial_X\partial_b B^{[j]}=B^{[j]}\), by the series and \(\partial_b J_n=nJ_{n-1}\). Apply \(4X\partial_X\partial_b-X+X^{-1}\partial_\zeta^2\) to \(\widetilde C\). The differentiated \(B\) part cancels the \(-X\) term. Differentiating \(X^{-l}\) for \(l\ge1\) gives
\[
             -\frac{\zeta^j X^{-l}}{j!(l-1)!}
                            \partial_X^{l-1}B^{[j+2l]} ,
\]
canceled by the term coming from \(j+2,l-1\) in the last derivative. The only errors involve indices \(j\ge N-1\) or \(l\ge N\), counting one possible neighboring index outside the rectangle. By (G) they have the same claimed smallness. The equation here is (11) in Appendix I. More explicitly, for \(\widetilde C/t\) the physical Helmholtz residual equals \(1/(t^3)\) times this transformed residual: \(t^2(\Delta_Z+k^2)\) on a general field gives the operator \(2(T\partial_T+1+u\partial_u)\partial_b+\partial_u^2-T^2\) at fixed \(b,u\), and substituting \(\widetilde C/t\) yields the stated formula. Cauchy on slightly enlarged charts gives the differentiated versions as well. Indeed \(b,\zeta\) are rational in the spatial coordinates with denominator a power of \(Z_1-iZ_2=t^2\), and the square root variable \(t\) has an ordinary local determination. All chain rule losses and reciprocal margins are at most polynomial in \(R\).

##### Restoring the entire part with the sharp bound

Set
\[
  \widetilde S_{\epsilon,R}=\widetilde C/t+
                    \epsilon i\int \frac{\sin(k r_y)}{r_y}\,d\mu_\epsilon(y).
\]
The second term is entire in the spatial coordinates, solves Helmholtz and is unchanged by reversal of \(T\) at fixed \(b,\zeta\); the first term changes sign. This proves the claims about the markings and the errors.

It remains to check (B) for the entire term when \(u\) is large. With \(f_+=F,\ f_-=\bar F\) on the real sphere, it is a constant multiple of
\[
                   \int f_\epsilon(\theta)e^{\epsilon ik Z\cdot\theta}\,d\sigma(\theta).
\]
Indeed \(F(\theta)=-4\pi\int e^{-ik\theta\cdot y}\,d\mu_+(y)\) and the average of a plane over the sphere gives the sine kernel. The two-sign consequence proved in Appendix II is the following estimate on orthonormal harmonic coefficients, degree \(n\), rotation weight \(m\) about the third axis:
\[
               |f_{\epsilon,nm}|\le C_\gamma \gamma^n
                                n!/(n+|m|)!\quad(\gamma>0).           \tag{H}
\]
We also have \(|f_{\epsilon,nm}|\le C^{n+1}/n!\) by Taylor expansion against the compact source and orthogonality to all lower degrees.

Use \(r=t\sqrt b,\ \omega=Z/r,\ \omega^2=1,\ W=\omega_1-i\omega_2=t/\sqrt b\) and \(s=\omega_3=u/\sqrt b\). Thus \(|W|\asymp R,\ |s|\le C R^{1-\delta}\), and \(\omega_1+i\omega_2=(1-s^2)/W\). For any normalized harmonic of weight \(m\) its homogeneous extension at this argument obeys
\[
           |Y_{nm}(\omega)|\le C^{n+1} R^{|m|+(1-\delta)(n-|m|)} .
\]
Its coefficients in the three variables \(\omega_1\pm i\omega_2,\omega_3\) are at most exponential in \(n\) by the real sphere sup bound from the addition formula, polarization of the real homogeneous polynomial and the multinomial formula. In each monomial pair off opposite transverse factors to give \(1-s^2\). The \(|m|\) remaining transverse factors each cost \(O(R)\). This proves the bound also for negative weights.

The sphere integral on a degree \(n\) harmonic equals that same harmonic at \(\omega\) times a scalar. For real \(\omega\), rotational averaging about it gives the zonal harmonic of value \(Y_{nm}(\omega)\) there, so the scalar is the integral of \(e^{\epsilon ikr x}P_n(x)\) against \(2\pi\,dx\) on \([-1,1]\) for the Legendre polynomial \(P_n\) normalized at 1. The formula extends to the complex sphere by analyticity (or by the sphere moment formula on each exponential Taylor coefficient). Its modulus is at most \(4\pi e^{|\Re(T\sqrt b)|}\) since \(|P_n|\le1\) by the addition formula. For \(n>\beta R\) we also have the bound \(4\pi e^{C R}(C R)^n/n!\) by subtracting lower Taylor powers. The expansions converge absolutely at every fixed point by the physical coefficient bound and the harmonic estimate.

For \(n\le\alpha R\), use the physical coefficient bound and the first scalar bound. Apart from the desired exponential the sum costs at most \(\exp(C\alpha\log(C/\alpha)R+o(R))\) for small fixed \(\alpha\). For \(n>\beta R\) use both factorials, giving a tail bounded by a sum of \(e^{CR}(C'R/n)^{2n}\) including polynomial multiplicities by enlarging constants. It is exponentially small for sufficiently large fixed \(\beta\). On \(\alpha R\le n\le \beta R\), use the better of the physical bound and (H). Indeed (H) by itself need not absorb \(R^{(1-\delta)(n-|m|)}\). Use the physical bound if \((n-|m|)\log R\ge A n\), where \(A\) is fixed sufficiently large depending on \(\alpha,\delta\) and the compact set. Otherwise the remaining longitudinal factor is at most \(e^{A n}\) and \(n!R^{|m|}/(n+|m|)!\le\max(1,\alpha^{-1})^n\). Now choose \(\gamma\) sufficiently small in (H). This proves the middle bound with exponential room. Finally let \(\alpha\downarrow0\). We have (B) for the entire part, hence all stated estimates.

The proof uses no additional experimental illumination. The derivative growth bound (A) permits divergent series in tilt after continuation. Limited to a fixed nonshrinking tilt neighborhood, the estimates proved here do not yield a physical field across an occupied offset.

##### Appendix I. Line integral and continuation from one zero graph

The following proof is included in full. Labels here are local to this appendix, including its internal appendix. In the application above \(P=0\), and the graph is already given jointly. The statements allowing weaker pointwise hypotheses will not be needed.

##### A real line integral for the full radial continuation and its axial obstructions

###### Statement

Fix \(k>0\) and a prescribed real unit direction \(d\), and use orthonormal axes with third axis \(d\). The physical experiment on a nonempty bounded connected open sound-soft material with compact connected smooth embedded one-sided complete boundary and connected own exterior has total \(e^{ikd\cdot Z}+s\) with zero trace, satisfying Helmholtz in the entire own exterior. The outgoing field has convention \(s(r\omega)=e^{ikr}F(\omega)/(4\pi r)+O(r^{-2})\). No genus or joint-exterior restriction is made.

Fix either sign \(\epsilon=\pm1\). On the real exterior and then on specified complex determinations, write the total or its physical conjugate as
\[
     e^{\epsilon ik Z_3}-S,\qquad
     S=\int \frac{e^{\epsilon ik r_y}}{r_y}\,d\mu(y),
          \qquad r_y^2=(Z-y)^2 .
\]
Squares in complex space are bilinear. For the plus sign one may use the actual exterior normal derivative on the wall times area divided by \(4\pi\), normal from material into fluid, and for the minus sign its conjugate. This is Green's formula for the zero extension. One can equally use a compact smooth volume representation in the closed material by extending the correction smoothly inside, applying \(-\Delta-k^2\), and using radiation uniqueness. All the local integral arguments work for finite complex measures of compact support.

Use
\[
 a=Z_1-iZ_2=t^2,\quad Z_3=tu,\quad c=Z_1+iZ_2=b-u^2,\quad
 T=\epsilon ikt,\quad \zeta=u/T,\quad X=T^2,\qquad q=y_1+i y_2 .
\]
Set
\[
 G_y=b-q-2\epsilon ik y_3\zeta-k^2\bar q\zeta^2,\quad
 B_y=-k^2\bar q,\quad H_y=-k^2(|y|^2-b\bar q).
\]
Work initially near a pair \((b_*,\zeta_*)\) where \(G_y\) misses zero on the compact source and has a continuous choice of square root over that source. These are real line parameters in the sense that \(G_y=0\) in real \(y\) specifies a line. Indeed its linear part is a nonzero complex null covector, so its real and imaginary parts have equal nonzero lengths and are orthogonal. Use the determination \(r_y=t\sqrt{G_y+H_y/X}\) from that choice at large \(|t|\), including both \(t\) and \(-t\) at fixed \(\zeta,b\). Write
\[
 \mathcal L(b,\zeta)=
   \int\frac{\cosh\sqrt{-B_yG_y}}{\sqrt{G_y}}\,d\mu(y).                \tag{1}
\]
The numerator uses the entire series in \(-B_yG_y\). In a frame centered on a clear axial line the value at \(b=\zeta=0\) uses precisely the real cylindrical wave
\(\cos(k|q|)/\sqrt{-q}\) on the chosen determination. This is a pairing with the actual source in real space.

**Exact continuation.** Along any finite piecewise smooth path in \(b\) at fixed \(\zeta_*\), (1) continues as a holomorphic germ in both variables if and only if the full marked radial correction continues over that path. Radial continuation means compatible holomorphic determinations for all sufficiently large \(|T|\) in successive base neighborhoods, single valued in \(T\) on each exterior annulus, with compactwise bounds \(C e^{M |T|}\). It is enough for a continued correction to be holomorphic there, with the two markings related by \(T\mapsto-T\) as at the start. The growth bound then also holds. Constants and the lower cutoff may depend on the compact path. We give direct inverse formulas. The continued scalar keeps the part changing sign under reversal of the distance roots, which the entire sine wave alone does not retain.

**Restriction from a zero sheet.** Now use \(\zeta_*=0\), \(b\) in a disk missing the projection by \(q\) of the closed material, and the above physical setup. Suppose, on the chosen determination, for this one sign, a zero graph on a finite cover is given for all large complex \(t\) by
\[
          u=\gamma(t^{-1/h},b),\qquad h\in\mathbb N,\qquad
          g(b)=\gamma(0,b)\ne0,\qquad g(b)^2=b-P,                    \tag{2}
\]
with \(P\) constant. We need only a graph holomorphic through zero in the first variable for each fixed \(b\), allowing the germ and its radius to depend on \(b\). Then **every**
\[
                    \partial_\zeta^j\mathcal L(b,0),\qquad j\ge0,     \tag{3}
\]
continues along every finite piecewise smooth path from the disk in \(\mathbb C\setminus\{P\}\). The same conclusion holds for every fixed Laurent coefficient of the part \(t\int\cos(k r_y)/r_y\,d\mu(y)\) at infinity and each fixed tilt derivative of that coefficient. These are statements on paths, allowing monodromy. Thus a second singular offset even in one such germ prevents the indicated graph. This includes paths out of a bounded complementary component of the projection. The assertion concerns continuation of the initial germs, without identifying them with separately chosen roots at the other end.

There is a further alternative for the whole family. Write
\[
 S(T,b,u)=\sum_{m\in\mathbb Z} c_m(b,u) T^m,\qquad
 \mathcal F(\lambda,b,u)=\sum_{m\ge0}m!\,c_m(b,u)\lambda^{-m-1}.
\]
The first expansion here is at **fixed \(u\)**. For each initial \(b\), the latter transform continues with entire \(u\) along all \(\lambda\)-paths from large modulus avoiding \(0,\pm g(b)\), with local holomorphic parameter margins. If along all those paths the continued transform has locally uniform finite exponential type in \(u\), then the full marked radial correction continues at zero tilt with joint neighborhoods along every offset path avoiding \(P\). Thus any failure of such continuation requires loss of the finite exponential type somewhere, even though all the individual tests (3) continue. Finite type means a bound \(C e^{M|u|}\) locally on the continued charts, with no universal \(C,M\) required.

The last conclusion is conditional on the type bound. Neither convergence of the tilted Taylor series after arbitrary continuation nor the existence of (2) for a competing wall is assumed as a fact about the general problem. This does not resolve the original uniqueness question.

###### Proof

####### The change of radial variable

Write \(D=\partial_\zeta^2\), and in formulas using both \(T\) and \(\zeta\) remember \(u=T\zeta\). Introduce the even function of \(T\)
\[
 C(X,b,\zeta)=t\int\frac{\cos(k r_y)}{r_y}\,d\mu(y)
   =\frac{T}{2\epsilon ik}\big(S(T,b,T\zeta)-S(-T,b,-T\zeta)\big).
\]
The sum instead of the difference gives \(2i\epsilon\int\sin(k r_y)/r_y\,d\mu(y)\) before multiplying by the prefactor. This sum is entire in the physical coordinates and has bounds \(C_K e^{M_K|T|}\) on compact base sets at large \(|T|\), since \(r_y^2=t^2(G_y+H_y/X)\). Thus \(C\) suffices to restore the marked field.

For a complex variable \(Y\), form the entire function
\[
 f(Y,G)=\frac{\cosh\sqrt{YG}}{\sqrt G},\qquad
 B(Y,b,\zeta)=\int f(Y-B_y,G_y)\,d\mu(y)
             =\sum_{n\ge0} B_n(b,\zeta)Y^n .                         \tag{4}
\]
Here entire refers to \(Y\). In the initial charts \(B\) has compactwise bounds \(C_1 e^{C_2\sqrt{|Y|}}\). Directly from the series, \(4 f_{YG}=f\) and \(Y f_Y=G f_G+f/2\). In particular
\[
         B_0=\mathcal L,\quad
         J_n=4^n(n!)^2 B_n,\quad \partial_b J_n=nJ_{n-1}\quad(n\ge1).
                                                                        \tag{5}
\]
On compact base neighborhoods \(|J_n|\le C A^n\), by Cauchy with radius of order \(n^2\).

The following identity is an ordinary convergent expansion in differential operators on the tilt only:
\[
 C(X,b,\zeta)=\sum_{n\ge0}(X+D/X)^n B_n(b,\zeta).                       \tag{6}
\]
To prove it, work with one \(y\) and write \(G=G_y,\ \beta=B_y,\ H=H_y\). We have \(G_{\zeta\zeta}=2\beta\) and \(G_\zeta^2=4(\beta G+H)\). With an independent small parameter \(v\), set
\[
 M(X,v)=f\left(\frac{X-\beta}{1-\beta v},\,G+vH\right).
\]
Then \(M_v=D M_X\). Indeed with arguments \(Y,G'\) on the right, the latter expression is
\((\beta f/2+(\beta G+H)f_{G'})/(1-\beta v)\), which also follows on differentiating in \(v\) by the homogeneity of \(f\). The \(v\)-series at zero is therefore
\(\sum_{l\ge0} v^l D^l\partial_X^l f(X-\beta,G)/l!\).
At \(v=1/X\) this gives \(f(X,G+H/X)\), the integrand of \(C\) with the selected root. Expanding the initial value in \(X\) gives (6). The Taylor radius in \(v\) is bounded below uniformly for each compact base set with a root margin, independently of \(X\).

For clarity on absolute convergence, on a smaller tilt disk with fixed margin \(r\) the term with \(n=m+l\) and \(l\) occurrences of \(D/X\) is bounded by
\[
 C A_1^{m+l}\frac{|X|^{m-l}(2l)!r^{-2l}}{(m+l)!\,m!\,l!}
 \ \le\ C\frac{(A_1|X|)^m}{(m!)^2}
             \left(\frac{4A_1}{r^2|X|}\right)^l .
\]
This gives normal convergence, permits the integrations and rearrangements for large \(|X|\), and yields a bound \(C'e^{C''\sqrt{|X|}}\). It applies unchanged whenever the compactwise geometric bounds on \(J_n\) hold.

Write \(C_m=[X^m]C\), where the Laurent expansion is at fixed tilt. For \(m\ge0\) formula (6) gives
\[
 C_m=\sum_{l\ge0}\binom{m+2l}{l} D^l B_{m+2l},\qquad
 C_{-m}=D^m C_m\quad(m>0).                                           \tag{7}
\]
Its inverse is
\[
 B_n=\sum_{l\ge0}(-1)^l d_{nl} D^l C_{n+2l},\qquad
 d_{00}=1,\qquad d_{nl}=\frac{n+2l}{n+l}\binom{n+l}{l}\quad(n+l>0). \tag{8}
\]
For finite polynomials this follows by writing \(X^m+(D/X)^m\), \(m\ge1\), as a polynomial in \(Y=X+D/X\). Starting with \(2,Y\), the recurrence is \(P_{m+1}=Y P_m-D P_{m-1}\), giving coefficient \((-1)^l d_{m-2l,l}D^l\) of \(Y^{m-2l}\). The constant Laurent term is used just once. For the infinite sums substitute (7) in (8). At total derivative \(D^s\) only \(B_{n+2s}\) enters, with the sum of absolute combinatorial weights at most \(C^{n+s+1}\). Its contribution is bounded by a constant times \(C_3^{n+s+1}(2s)!/((n+2s)!)^2\) after a fixed tilt shrink. This justifies the same algebra. In particular
\[
                  \mathcal L=C_0+2\sum_{l\ge1}(-1)^lD^l C_{2l}.          \tag{9}
\]

####### Exact domains in the offset variable

If \(\mathcal L\) continues on a path with joint neighborhoods, the initial \(J_n\) continue by (5) and ordinary integration along the path. A common smaller tilt disk exists by compactness. More explicitly the generating function \(K\) near large \(|p|\) obeys
\[
 K(b,p,\zeta)=\sum_{n\ge0}\frac{J_n(b,\zeta)}{(b-p)^{n+1}},
       \qquad \partial_b K=\frac{\partial_b\mathcal L(b,\zeta)}{b-p}.   \tag{10}
\]
Differentiation here fixes \(p\). The integral of the right side continues \(K\) uniformly near infinity along any compact path where \(\mathcal L\) continues. The series at infinity in \((b-p)^{-1}\) still starts with order one. Its first coefficient is \(\mathcal L\), by (10) and the initial value. The other coefficients satisfy (5) and have compactwise geometric bounds by Cauchy, also on slightly extended path charts. This gives the assertions about \(J_n\), then (6) restores the required high radial branch.

Conversely with the radial growth bound the \(C_m\) for \(m\ge0\) are bounded by \(C A^m/(m!)^2\) on every compact base set by the large-circle Cauchy estimate. Equation (9) converges normally there after taking a tilt margin, so it continues \(\mathcal L\).

Here is also the growth justification if the marked radial branch initially continues only holomorphically. In the coordinates in the statement the Helmholtz equation for \(C\) reads
\[
              4X C_{Xb}=(X-X^{-1}D)C .                               \tag{11}
\]
For example \(S\) at fixed \(T,b,u\) satisfies
\(2(T\partial_T+1+u\partial_u)\partial_b S+S_{uu}-T^2 S=0\)
by the coordinate change from \(4\partial_a\partial_c+\partial_{Z_3}^2+k^2\). Use \(u=T\zeta\) and multiply by \(T\), then take the even part. For a compact continued path there is a common tilt disk and a common high radial threshold by a finite chain of overlap charts. Take \(X_0\) sufficiently large positive above that threshold. Integrate (11) in \(X\) from \(X_0\) and in \(b\) from the starting point, using the two known traces. Use paths winding a bounded amount on the circle of radius \(X_0\), then moving out radially. With \(L\) their length and \(I=\int |dX|/|X|^2\), we have \(L\le C|X|\) and \(I\le C/X_0\). Use a fixed upper length \(D_0\) for the offset paths including small endpoint extensions. The sum of the two initial traces minus the corner has sup norm along these paths bounded by \(A e^{M\sqrt{|X|}}\) on a slightly smaller tilt disk, by the original radial estimate at the initial offset and compactness at \(X_0\).

The resulting iterated integral series has, relative to this bound, the following majorant for the terms with \(j\) ordinary and \(l\) differentiated integrations:
\[
   \frac{(D_0/4)^{j+l}}{(j+l)!}\frac{L^j I^l}{j!l!}
                           \frac{(2l)!}{r^{2l}},
\]
where \(r\) is a remaining tilt margin. This follows from the ordered integration simplices, summed over all orders of the two types, and Cauchy's estimate on the initial traces. The bound sums to \(O(e^{C\sqrt{|X|}})\) for \(X_0\) sufficiently large, since \((j+l)!\ge j!l!\). The remainders on each finite radial path tend to zero by the very same bounds applied to the continued unknown, which has finite sup on that compact set with the tilt margin. This proves the asserted estimate. It concerns \(C\), and the other part of the correction was already entire with the required bounds. The proof of the exact continuation assertion is complete.

####### Selecting a joint graph

Only the pointwise version of (2) is needed. We allow a different choice of germ at each \(b\), with the fixed positive integer \(h\) and the fixed \(P\) in (2). We do not differentiate pointwise choices. First we prove that **every** relatively compact open subdisk contains a smaller open disk carrying some jointly holomorphic graph with the same square condition. Later we transfer continuation to the entire starting disk.

Put \(w=t^{-1/h}\) and denote the signed total by \(Q(w,b,u)\). On the closure of a still smaller disk of offsets and every fixed bounded \(u\)-disk this is holomorphic with a margin for \(0<|w|<\rho\), by the leading-root formula. Fix a bound \(M\) larger than all \(|b-P|^{1/2}+1\) there and take this domain with \(|u|\le M+1\). If \(Q\) is identically zero there we can simply choose a local square root of \(b-P\) as joint graph. Otherwise it stays nonidentically zero on open subdomains by the identity theorem.

Cover the closed offset disk by the countably many sets of \(b\) admitting a holomorphic graph on \(|w|<s\), bounded by \(M\), satisfying the zero equation off zero and the prescribed square at zero, for \(s\) decreasing to zero below \(\rho\). These sets are closed by Montel's theorem and passage to the limit. Baire's theorem gives an interior offset disk \(B_0\) for a common \(s\). At some \(0<|w_0|<s/6\) and \(b_0\in B_0\) the function \(Q(w_0,b_0,\cdot)\) is not identically zero. Choose a circle in \(u\) of radius between \(M\) and \(M+1\) missing its zeros. The enclosed roots, with multiplicities, form the roots of a monic polynomial holomorphic in \((w,b)\) locally, by contour integration of the power sums using \(Q_u/Q\) and Newton's identities. Perturb \((w_0,b_0)\) within this neighborhood to a point of maximal number of distinct enclosed roots, still obeying the strict inequalities. On shrinking to a product disk, these distinct roots are finitely many holomorphic functions. Indeed each separate small root circle keeps its multiplicity and cannot split by maximality, so its enclosed root is the power sum of degree one divided by the multiplicity. Use \(w_0,b_0\) henceforth for the perturbed point.

Each admissible graph near \(w_0\) is one of these functions. On a closed smaller \(b\)-disk the set admitting a graph coinciding with a particular function there as a \(w\)-germ is closed, again by normal families and the identity theorem on the common small \(w\)-disk. Some one function works throughout a nonempty open disk of \(b\)'s. Its Taylor coefficients in \(w-w_0\) are holomorphic in \(b\), and bounded by \(M(2/s)^j\) at degree \(j\), by the individual bounded extensions on \(|w|<s\). Their normally convergent series on \(|w-w_0|<s/2\) gives the required joint extension through zero. It has the required square at zero since each individual extension is unique for that germ.

On each selected joint graph the appendix proves the stated continuation of \(\mathcal F\). To see why this suffices at an arbitrary starting offset \(b_*\), take its prescribed path at \(p=b_*-\lambda^2\), starting sufficiently far out, avoiding \(P,b_*\). Choose a small disk about \(b_*\) with closure in the starting region and disjoint from the compact \(p\)-path. The initial transform is available over the whole disk at the initial \(p\) with the chosen square root. Choose a joint-graph subdisk inside it by the preceding argument. At one offset there, the same \(p\)-path lifts via \(\lambda=\sqrt{b-p}\) to a path avoiding zero and both roots of \(b-P\). Thus the transform continues there with entire transverse dependence. The second continuation fact for (5) of the appendix transfers that continuation back to \(b_*\) with a margin, since the equation and its initial data do not involve the chosen graph. This proves the required assertion for all initial offsets. In particular none of the derivatives of the graph used in the appendix are applied to arbitrary pointwise selections.

####### The transform information supplied by a graph

Assume (2). For each initial \(b\), the germ \(\mathcal F\) at large \(\lambda\) continues with entire \(u\) along every finite piecewise smooth path avoiding \(0,\pm g(b)\), including an open margin in \(b\) and near the path. The proof of this input is included in the appendix. It is the part of the earlier axial graph argument that uses one actual sign and does not pass to the entire sine wave.

We will recover the individual tilt derivatives in (10) directly from that transform. This step keeps the selected determination even on a trapped chart. Write \(z=(b-p)^{-1}=\lambda^{-2}\) and
\[
 A_j(z,u)=\sum_{m\ge1}(2m-1)!\,c_{2m-1-j}(b,u) z^m .
\]
For fixed \(j\), this germ continues from small \(z\) along paths avoiding \(0,1/(b-P)\), with entire \(u\). Indeed use the even part in \(\lambda\) of \((-\partial_\lambda)^j\mathcal F\) and add the missing finite polynomial from \(2m-1-j<0\). The coefficients of negative index are entire in \(u\) by the original large-circle formula. The starting \(z\)-disk can be chosen independent of every fixed bound on \(u\), by the exponential estimate at fixed \(u\) in the appendix. Both lifts in \(\lambda\) continue on the indicated paths.

At \(\zeta=0\), by coefficient extraction on a sufficiently large common circle,
\[
        \partial_\zeta^j C_m(b,0)=(\epsilon ik)^{-1}
                              \partial_u^j c_{2m-1-j}(b,0).         \tag{12}
\]
Denote by \(A_{jl}\) the function obtained by removing the terms of degrees at most \(l\) of \(A_j\) and dividing by \(z^l\). On positive degree series introduce the multiplier
\[
      M_l z^n =\frac{n!}{\Gamma(n+l+1/2)}z^n .
\]
In particular \(M_0=(z\partial_z+1/2)M_1\). The inverse (8) and (12) give the following identity of germs:
\[
\begin{split}
 \partial_\zeta^j K(b,p,0)
   ={}& z\,\partial_\zeta^j\mathcal L(b,0)\\
      &+\frac{2\sqrt{\pi}\,z}{\epsilon ik}
        \sum_{l\ge0}\frac{(-1)^l}{4^l l!}(z\partial_z+2l)
                 M_l\!\left[\partial_u^{2l+j} A_{jl}(z,0)\right].   \tag{13}
\end{split}
\]
Indeed for \(n\ge1\) the coefficient multiplying \(\partial_u^{2l+j}c_{2n+2l-1-j}\) apart from the common sign and scale uses
\[
 \frac{4^n(n!)^2 d_{nl}}{(2n+2l-1)!}
          =\frac{2\sqrt\pi(n+2l)n!}{4^l l!\,\Gamma(n+l+1/2)} .
\]
Here and below an evaluation at zero after a derivative in an argument means to take that derivative first.

For \(l\ge1\) the beta integral gives
\[
 M_l H(z)=\frac{1}{\Gamma(l-1/2)}
      \int_0^z (1-w/z)^{l-3/2} H(w)\,\frac{dw}{z}.                   \tag{14}
\]
On compact continuation paths starting at a nonzero small \(z\) and avoiding the two points indicated above, this integral continues by moving the integration arc along with its endpoint. We give details to account for paths with self-intersections. Start with a short straight segment from zero. Transport its terminal point along the path by a smooth spatial vector field equal to the path velocity in a small disk about that point and zero away from a slightly larger disk disjoint from the forbidden points. Integrate piece by piece in path time. The finite length and positive minimum distances give bounded spatial derivatives integrated in time. The resulting maps and their inverses are uniformly Lipschitz, and their images of the segment are simple arcs fixing the start. Local variations of the endpoint use a fixed initial subarc with a terminal straight connector inside a small disk free of earlier pieces. Branches of the power and determinations of the germs are transported from the starting segment. These formulas are holomorphic locally by the integral on the fixed part and a linear parameter on the terminal segment, and agree on overlaps by deformation, since the endpoint exponent is greater than \(-1\). They implement continuation also for repeated traversals. The arcs have bounded lengths, and distance to the terminal point controls the singular integrable factor of order at worst \(-1/2\) by the inverse Lipschitz bound. The compact families involved lie in finitely many local continuation charts of the input germs. To see this for the variable arcs, lift the paths from the initial point along each arc, subdividing any single arc into finitely many overlapping disks of its continuation. The same disks work on nearby arcs by continuity, giving the finite covering in the path parameter. The initial segment near zero stays fixed.

For every fixed \(R>0\) on this family, with small endpoint margins,
\[
           \sup_{|u|\le R}|A_{jl}(w,u)|\le C_{j,R} A^{l+1},          \tag{15}
\]
where \(A\) is independent of \(R\) and \(l\). Use Cauchy's estimate in a fixed small starting disk for the divided Taylor tail near zero. Elsewhere divide the continued function minus its initial polynomial by \(w^l\), using a uniform lower bound for \(|w|\) there. The radius used for the initial Taylor coefficients is independent of \(R\). Equation (14) costs at most \(C^{l+1}/\Gamma(l-1/2)\) times the bound on the arcs, and the extra \(z\)-derivatives are harmless by Cauchy on slightly larger terminal charts. The \(l=0\) case follows from \(M_1\). Thus for \(l\ge1\) the absolute bounds in (13), up to a constant depending on \(j,R\), are
\[
          \frac{C^{l+1}(1+l)(2l+j)!}{4^l l!\,\Gamma(l-1/2)\,R^{2l+j}}.
\]
For each fixed \(j\) they sum on taking \(R\) large, by the factorial ratio or the ratio test. This proves normal convergence, both initially and along every such continued path. In particular the left side of (13) continues in \(p\) away from \(b,P\), with entire path histories allowed. We used \(\mathcal L\) here only at the initial \(b\).

####### Extracting the actual offset obstruction

Choose two distinct nearby points \(b_0,b_1\) in the original disk. Put \(L_j(b)=\partial_\zeta^j\mathcal L(b,0)\) initially there. By (10), for large \(p\)
\[
 \partial_\zeta^j K(b_1,p,0)-\partial_\zeta^j K(b_0,p,0)
                =\int_{b_0}^{b_1}\frac{L_j'(v)}{v-p}\,dv .             \tag{16}
\]
Take a path from infinity to a small punctured neighborhood of \(b_0\) avoiding \(P\) and the straight segment of integration. On winding once positively about \(b_0\) in this neighborhood the first term on the left has no change by (13) since \(b_0\ne b_1,P\). On the right the change is \(-2\pi i L_j'(p)\), as follows by subtracting \(L_j'(p)\) in the numerator and integrating the constant part. Therefore the change of the **second** \(K\) germ without its preceding minus sign is \(2\pi i L_j'(p)\). Both the before and after germs of this term continue along every path avoiding \(b_0,P\). No assumption of a finite singular part or a single-valued continuation at \(P\) is needed.

For a given piecewise smooth offset path avoiding \(P\), choose \(b_0\) in the original disk off that path, possible by its zero area. Start the jump identity near \(b_0\), then join to the start of the path inside the original disk avoiding \(b_0\). The difference therefore continues \(L_j'\) along the whole path in question. Integrating with its original constant gives (3). Formula (10) or (5) with each fixed tilt derivative now continues all the \(J_n\) with bounds \(C_j A^n\), with \(A\) independent of \(j\) on each compact path by using one fixed large \(p\)-circle in (10).

####### Uniform bounds for summing the Laurent coefficients

We give the dependence on \(j\) explicitly, because unsummed derivative continuation need not mean joint holomorphy. On every compact chart chain used in (13), for any \(\eta>0\) there are constants such that
\[
    |\partial_\zeta^j K(b,p,0)|\le C_\eta\,\eta^j(j!)^2.                \tag{17}
\]
If the entire dependence of the continued \(\mathcal F\) has locally uniform finite exponential type, the right side can be replaced by \(C^{j+1}j!\).

To see this split \(A_j\) into the part from differentiation of \(\mathcal F\) and the finite polynomial from negative \(c\) indices. For the first part the constant \(C_{j,R}\) in (15) can be taken to be \(C_R C^{j+1}j!\) by Cauchy in \(\lambda\) on the compact continuation charts, including a fixed initial circle. Indeed all radii in \(\lambda\) are independent of \(R\) because of joint entire dependence on \(u\) there. Derivation in \(u\) costs at most \((2l+j)! R^{-2l-j}\). Use \((2l+j)!\le 2^{2l+j}(2l)!\,j!\) and take \(R\) arbitrarily large in the summation following (15). This gives (17). In the finite-type case we can instead take \(C_R=C e^{CR}\), and the \(u\)-derivative cost including this factor is at most \(C_1^{2l+j+1}\) by taking radius \(1+2l+j\). This gives the stronger estimate.

For the polynomial, only \(l<m\) and \(2m\le j\) occur. For these terms the initial integral and Cauchy on \(|T|=K_0 j,\ |u|\le j\), where \(K_0\) is a sufficiently large fixed constant, give
\[
 (2m-1)!\,|\partial_u^{2l+j} c_{2m-1-j}(b,0)|
 \le C^{j+1} (2m-1)!(2l+j)!\,j^{1-2m-2l}
 \le C_1^{j+1} j! .
\]
Indeed \(u/T\) stays in the initial small tilt disk, and the field bound there is \(e^{O(j)}\). For the last inequality bound \((2m-1)!\le j^{2m-1}\) and \((2l+j)!/j!\le(2j)^{2l}\). The finitely many powers and multiplicities on any compact \(z\)-set cost at most a further exponential in \(j\). The same estimates for (14) and (13) now give the stronger bound for this part even without the type assumption. The initial \(z L_j(b)\) already obeys the stronger bound.

Taking the jump and integrating in (16) retains these estimates for \(L_j\) along the offset path. In making these estimates all the paths, lifts and small chart margins can be chosen independently of \(j\). This follows directly from (13) on the fixed paths of the two germs, using arbitrarily large \(R\) on those same charts. The same bounds then hold for the continuing \(\partial_\zeta^j J_n(b,0)\) with an additional factor \(C_2^{n+1}\), by (10) and the initial Cauchy bounds for \(K\) near infinity. Thus for each fixed \(j,m\), \(m\ge0\), (7) continues \(\partial_\zeta^j C_m(b,0)\) by a normally convergent series: the \(l\)-th bound uses \(\eta^{2l+j}((2l+j)!)^2/((m+2l)!)^2\) times at most a geometric factor in \(l\) independent of \(\eta\), and \(\eta\) can be sufficiently small. Negative indices follow from the second identity in (7).

Finally the stronger bound \(C^{j+1}j!\), when available, gives joint holomorphic continuation of (1) on a tilt disk by its Taylor series along the offset path. The exact continuation result above applies. This proves the claims subject only to the following included transform argument.

###### Appendix. Continuation of the fixed-height transform from a graph

This part reproduces the needed local argument from the earlier work on one measured axis (R2324), with the projected center left at \(P\). Numbering and symbols in the appendix are local. Its \(F\) is \(\mathcal F\) above, not the measured pattern. Its \(p=b-\lambda^2\) is an offset, and the incident function on the graph is exactly \(\exp(T\gamma)\) in its rescaled variable. The determination used in this appendix has \(r_y^2/t^2=b-q-2u y_3/t+(|y|^2-(b-u^2)\bar q)/t^2\), in agreement with the main proof. The formula for \(G\) in the graph notation of the earlier proof means the original graph function in (2), unrelated to \(G_y\). The appendix is entirely about one sign.

Throughout this appendix work on one selected graph holomorphic jointly in the cover parameter and offset on a product neighborhood through zero, as proved in the main text. We denote this choice by \(G\) before rescaling.

####### Transformation of the equation

For either sign \(\epsilon\), put \(T=\epsilon ikt\), write \(\gamma(T^{-1/h},b)=G(t^{-1/h},b)\) by this constant rescaling, and let \(S(T,b,u)\) be the negative of its potential term. For every relatively compact smaller parameter disk and each bounded \(u\)-disk it is holomorphic for all sufficiently large \(|T|\). Formula (2) gives
\[
                     |S|\le C_R e^{M|T|}\quad (|u|\le R)
\]
there with the **same** \(M\) for all finite \(R\) since the leading root does not depend on \(u\). All expansions below are at complex infinity in a full annulus. Write
\[
 S=\sum_{n\in\mathbb Z} c_n(b,u)T^n,\qquad
 F(\lambda,b,u)=\sum_{n\ge0} n!\,c_n(b,u)\lambda^{-n-1}.
\]
The coefficients are entire in \(u\) by the contour formula using successively larger circles, and \(F\) is holomorphic for \(|\lambda|>M+1\), entire in \(u\) there. Indeed choose radii \(n/M\) at large \(n\) with \(M>0\), and use Stirling's bound. Negative coefficients satisfy \(|c_{-n}|\le C_R A_R^n\) on compact sets by one fixed circle.

The equation \(4\partial_a\partial_c+\partial_{Z_3}^2+k^2=0\), applied to the potential, gives
\[
             2(T\partial_T+1+u\partial_u)\partial_b S
                    +\partial_u^2 S-T^2 S=0 .
\]
For example \(2t^2\partial_a=t\partial_t-u\partial_u-2u^2\partial_b\) at fixed \(c,Z_3\) and \(t\partial_{Z_3}=\partial_u+2u\partial_b\) at fixed \(a,c\). On transforming this equation the operator on \(F\) is
\[
           -2\lambda\partial_\lambda\partial_b
            +2u\partial_u\partial_b+\partial_u^2-\partial_\lambda^2 .
\]
Its right side is \(c_{-1}/\lambda^2+c_{-2}/\lambda\), since these two terms also enter the nonnegative powers of \(T^2 S\). Set
\[
       p=b-\lambda^2,\qquad r=u/\lambda,\qquad
       H(p,b,r)=\lambda F(\lambda,b,u),\quad E=r\partial_r .
\]
All continuations use the continuously chosen \(\lambda\ne0\). Direct differentiation gives
\[
 4(b-p)H_{pb}+(2+4E)H_b+
        \frac{\partial_r^2-(E+1)(E+2)}{b-p}H=J,                        \tag{5}
\]
with \(J=\lambda(c_{-1}/\lambda^2+c_{-2}/\lambda)\) evaluated at \(u=\lambda r\). For example before multiplication by \(\lambda\), in \((\lambda,p,r)\) coordinates the operator is \((2\lambda\partial_\lambda+2)\partial_p-(\partial_\lambda-r\partial_r/\lambda)^2+\lambda^{-2}\partial_r^2\). In particular (5) has only the mixed second derivative in the two variables \(p,b\), and has polynomial coefficients of degree at most the order of differentiation in \(r\).


####### A calculus on finite covers

For any Laurent germ \(L\) with the same type of bounds as \(S\) write \(L_m^*=\mathcal B[T^{-m}L]\), \(m\ge0\), where \(\mathcal B\) is the nonnegative coefficient transform above. With \(\ell_n=[T^n]L\), we have
\[
    \partial_\lambda L_m^*=-L_{m-1}^*+\ell_{m-1}/\lambda\quad (m\ge1).
\]
The last term accounts for the deleted constant coefficient. From a sufficiently large starting value of \(\lambda\), all \(L_m^*\) continue along every finite piecewise smooth continuation path for \(L_0^*\) off zero. On compact charts along the path with the corresponding parameter neighborhoods they satisfy
\[
                            |L_m^*|\le C A^m/m!.
\]
Indeed at the start use \(|\ell_j|\le C D^j/j!\) for \(j\ge0\), \(|\lambda|>D\), and \(n!/(n+m)!\le1/m!\) in the series. On the path, integrate the recurrence and sum using the binomial theorem, since \(j\) ordered integrations cost at most length to the power \(j\) divided by \(j!\). This also applies to the residues since \(|\ell_{l-1}|\le C D^{l-1}/(l-1)!\) and their contributions use \(m-l+1\) integrations for \(1\le l\le m\). In particular, restarting at \(\lambda_0\) anywhere on the path, the only part depending on the new values of \(L_0^*\) for \(m\ge1\) is
\[
       \frac{(-1)^m}{(m-1)!}\int_{\lambda_0}^\lambda
                          (\lambda-\mu)^{m-1} L_0^*(\mu)\,d\mu.       \tag{6}
\]
Here \(b,u\) are fixed and the starting point can depend holomorphically on \(b\). The known terms use only residues and earlier initial values multiplied by the corresponding divided powers. These estimates are locally uniform, also for any fixed finite number of derivatives on smaller charts.

Split any germ on the \(h\)-fold cover into
\[
                       \sum_{j=0}^{h-1} T^{-j/h} L_j(T)
\]
with integer Laurent germs \(L_j\), using the finite root-of-unity projection. For \(S\) only component zero is needed. Set
\[
 \eta(T,b)=\gamma(T^{-1/h},b)-g(b),\quad
 W(T,b,u)=S(T,b,u+\eta(T,b)).
\]
Both \(W\) and its components have the required bounds on every fixed \(u\)-disk, with a possible fixed increase of \(M\). Write \(F^j=\mathcal B[W_j]\). A continuation of \(F\) gives one of all \(F^j\), and conversely a continuation of the full vector gives one of \(F\), locally along paths off \(\lambda=0\) on common parameter neighborhoods. Indeed expand the shift in divided \(u\)-derivatives. In a given component each term uses
\[
                \frac{a(b)}{l!}\partial_u^l L_m^* ,
    \qquad l\le hm+h-1,\qquad |a|\le C^{m+1},
\]
because \(\eta\) starts at degree one in \(T^{-1/h}\), its powers have geometric coefficient bounds, and the input index lies in \(0,\ldots,h-1\). The transformation can be done termwise first at large \(\lambda\) by expanding at large \(T\) on circles and using the factorial estimates just proved for the resulting series. On continuation use the same factorial estimates, with Cauchy's bound for the divided derivatives on a **fixed** smaller \(u\)-disk. The inverse is given by replacing \(\eta\) with \(-\eta\) and retaining component zero. These assertions use ordinary analytic identity along the paths. They do not estimate a variable number of derivatives as a bounded operator on a disk without shrinking it. When a path and its small base neighborhoods have all \(u\)-values available, the statements hold on every compact \(u\)-set. For local continuation the inverse construction is needed only with the paths at fixed \(b,u\) for (6), including a small open margin around them.

####### Singularity of the known trace

The value of \(W\) at \(u=g(b)\) is exactly
\[
                   e^{Tg(b)}\,e^{T\eta(T,b)}.                                      \tag{7}
\]
The components of the second factor have subexponential growth, since \(T\eta=O(|T|^{1-1/h})\) (bounded when \(h=1\)). Write one component as \(L^++L^-\) in nonnegative and negative powers of \(T\). The nonnegative part is entire of exponential type zero by Laurent splitting at a large circle. Thus
\[
          \mathcal B[e^{Tg}L^+](\lambda)
                   =(\mathcal B L^+)(\lambda-g).
\]
This follows directly from the binomial series at infinity. The right side is holomorphic off \(g\) and cannot be holomorphic through \(g\) unless \(L^+\) is identically zero. The transform of \(e^{Tg} L^-\) is a sum with geometrically bounded coefficients of the primitives (6) and known terms for \(L=e^{Tg}\), \(m\ge1\), \(L_0^*=1/(\lambda-g)\). It continues along every path off \(0,g\). When \(g\ne0\) it grows at most logarithmically on a full slit neighborhood of \(g\) on any such branch. In fact use paths ending by one radial approach and a bounded angular turn there. The integral of \(1/|\mu-g|\) along these paths is \(O(1+|\log|\lambda-g||)\); bounded lengths give summability by the factorial kernels, and the initial and residue terms are regular there. These assertions hold with locally holomorphic dependence on \(b\) along paths avoiding the two exceptional values.

####### Continuing all transverse values

We give two continuation facts for (5) to make the size of the domains in the proof precise.

First, whenever we have continued \(H\) locally along a path with a connected open set of \(r\)-values in successive overlapping charts, we still have an entire function of \(r\) on each resulting base neighborhood, shrinking it if needed. Here we start with an entire function of \(r\) on a nonempty open base. To see this on a new polydisk take the Taylor coefficients in \(r\) at a fixed point of the \(r\)-disk. On compact base subsets their moduli are bounded by \(C^{n+1}\), and on an initial smaller base ball the \(n\)-th roots tend uniformly to zero by Cauchy on arbitrarily large circles. This property propagates through overlapping base balls by the three-circles inequality on complex rays from a center, then taking the supremum. The series thus gives a joint entire extension in the \(r\)-variable. Identity on overlaps and (5) persist. This argument is for continuations in charts, with possible monodromy along paths retained.

Second, suppose \(p\) moves along a finite piecewise smooth path disjoint from the closure of a small disk \(B\) in the \(b\)-plane, the initial datum along \(p=p_i\) is known throughout this disk, and continuation has taken place along a prefix of the path at one \(b=b_0\in B\) with entire dependence in \(r\). Then it is available on that prefix throughout \(B\), with the same dependence. To prove this it suffices to work over compact subpaths with analytic neighborhoods and smaller concentric disks containing \(b_0\). Solve (5) by integrating in \(p\) from \(p_i\) and in \(b\) from \(b_0\), prescribing the two known traces, which agree at their intersection. Use a thin chain of parameter neighborhoods with the chosen path history if the path self-intersects. After division by \(4(b-p)\), the term involving \(H_b\) is integrated by parts in \(b\), leaving a single integral in \(p\) with an operator of degree at most one in \(E\) evaluated at the current \(b\), known terms from \(b_0\), and double integrals having \(r\)-order at most two. There is no unknown \(b\)- or \(p\)-derivative left.

Here are convergence details. Use coefficient norm \(\sum |a_j|R^j\) in \(r\) at any fixed \(R\ge1\). Each integral operator preserves the space of polynomials of degree at most \(n\). On these polynomials the respective norm bounds on the integrands are \(C(n+1)\) and \(C(n+1)^2\). For \(l\) single and \(m\) double integrations, the nested simplices contribute at most
\[
                 \frac{L^{l+m} D_B^m}{(l+m)!\,m!},
\]
where \(L\) bounds lengths along the path including small neighborhoods and \(D_B\) bounds the straight segments from \(b_0\). There are at most \(2^{l+m}\) orders. The sum of these estimates with the operator bounds is at most \(C'\exp(C'(n+1))\), using \((l+m)!\ge l!\,m!\). Expand the known data including integrated \(J\) and traces by monomials. Their coefficient norms decrease faster than each geometric rate on compact base sets. Thus the iterations converge normally with all finite \(R\), giving the asserted solution by holomorphic integration. This solution agrees with the old germs by uniqueness near the initial corner: the equation and the two traces prescribe the Taylor coefficients recursively in total \(p,b\) order, as functions of \(r\). Equality continues along the prefix. In particular the radius in \(b\) does not have to shrink when the available prefix increases toward a possible obstruction.

####### Continuing in the \(p\)-direction from the trace

Fix any \(b_0\) in the offset disk and write \(g_0=g(b_0)\). Take any finite piecewise smooth path of \(\lambda\) from a sufficiently large point, with
\[
                          \lambda\notin\{0,g_0,-g_0\}.               \tag{8}
\]
In particular \(2\lambda^2g'(b_0)-g_0=(\lambda^2-b_0+P)/g_0\ne0\) on the whole path. Use the induced path \(p=b_0-\lambda^2\) and a small \(B\) about \(b_0\) as in the preceding paragraph, with \(\lambda=\sqrt{b-p}\) chosen throughout along the path. Take its initial modulus large enough for the initial data. The transformed trace surface is
\[
             r=\frac{g(b)}{\sqrt{b-p}},\qquad b=B_*(p,r)
\]
locally near the path over \(b_0\). The inverse exists by the nonvanishing just imposed.

We show that \(H\) continues along the whole path, including its endpoint. Suppose the first obstruction is at such a point, where the vector of transformed traces continues locally at \(b_0\) by the path. On every compact prefix up to there, that vector is holomorphic for \(b\) in a fixed small neighborhood of \(b_0\), after shrinking for that compact portion including the alleged obstruction. By the two continuation facts we can restart (5) at \(p=p_0\) on the path arbitrarily close before the obstruction, with the full \(b\)-disk and entire \(r\). The shift calculus then also supplies all \(F^j\) with their primitives up to this restart point, locally uniformly on every compact \(u\)-set. The domains of all these known data can be kept fixed even if their norms grow.

####### Local crossing with the shifted equation

Write \(D_T=T\partial_T\). Instead of applying a possibly high order trace operator to the unknown in a shrinking neighborhood, use the shifted equation itself. It reads
\[
 2(D_T+1+u\partial_u+B_1\partial_u)
                      (\partial_b-\eta_b\partial_u)W
        +\partial_u^2W-T^2W=0,\qquad B_1=\eta-D_T\eta .                \tag{9}
\]
Relative to the original operator, the new terms are
\[
 2 B_1 W_{ub}-2\eta_b D_T W_u
      -2(D_T\eta_b+\eta_b)W_u-2\eta_b(u+B_1)W_{uu}.
\]
Their coefficients start in strictly positive degree in \(T^{-1/h}\) and are holomorphic there with geometric bounds. In the component equations for \(W_j\) the original operator contributes also \(-2(j/h)\partial_b W_j\) from \(D_T\). This is only first order.

Use the transforms \(F^j\) and \(H^j=\lambda F^j\), with \(p,b,r\) as before. In a new term of positive degree \(l\), input component \(i\) gives output \(j\) with \(i+l=hm+j\). Use the \(m\)-th primitive of \(F^i\) including residues, as in (6). The transformations of the derivatives \(\partial_b,\partial_u\) at fixed \(\lambda\) are by differentiation, and that of \(T^{-m}D_T W_i\) is \((-\lambda\partial_\lambda-1+m)(W_i)_m^*\). A factor \(T^{-i/h}\) differentiated in \(D_T W_u\) gives an additional scalar \(-i/h\) in this formula, with \(i\) here the integer index. Consequently:

* For \(m=0\) all additional second derivatives outside the original operator involve **strictly lower** input index \(i<j\). They use at most one \(p\)-derivative since the pairs are \(\partial_u\partial_b,\partial_u\partial_\lambda,\partial_u^2\).
* For \(m\ge1\) the corresponding terms are operators of order at most two on (6) plus known terms. In coordinates \(p,b,r\) they involve at most one \(p\)-derivative. All coefficients on fixed local charts are bounded by \(C^{m+1}\), absorbing the factor \(m\), and there are boundedly many terms per \(m\) for fixed \(h\).

The original principal part is (5) componentwise, including known Laurent residues computed from each \(W_j\). All the transformation identities hold at large \(\lambda\) and then on the available prefix by the factorial bound and analytic identity.

To cross the putative obstruction, use
\[
 x=p-p_0,\quad z=b-B_*(p,r),\quad y=r-r_0,\qquad
 r_0=g_0/\sqrt{b_0-p_0}.
\]
Write \(h_j(x,z,y)=H^j(p,b,r)\), reserving \(h\) without an index for the ramification degree. We have \(\partial_b=\partial_z\) at fixed \(p,r\), \(\partial_p=\partial_x-(\partial_pB_*)\partial_z\) at fixed \(b,r\), and the old \(\partial_r\) uses only \(\partial_z,\partial_y\). After division by \(4(b-p)\), the left side to solve for is \(\partial_x\partial_z h_j\). Its right side has the following terms:

1. known functions, and order at most two operators in \(z,y\) on \(h_j\), together with possible first derivatives in \(x\) from the component shift \(-2(j/h)\partial_b\) in the old \(\lambda,b,u\) variables;
2. order at most two operators with at most one \(x\)-derivative on lower indices;
3. the preceding \(m\ge1\) terms with (6), again with at most one \(x\)-derivative.

The data on \(x=0\) are known by the restart, and those on \(z=0\) are exactly \(\lambda\) times the transformed traces of the exponential, since \(u=g(b)\) there. They agree at the corner. Integrate this equation on straight segments in \(x,z\) from zero, adding the two data and subtracting their corner.

For details of convergence, use
\[
        \delta=\rho-N|x|-|z|-|y|,\qquad
        \|f\|=\sup_{\delta>0}\delta|f(x,z,y)|
\]
on the holomorphic functions of finite norm, a Banach space. Take small fixed \(\rho\le1\) with a margin in all known charts, then large \(N\). Cauchy's estimates give \(C\|f\|\delta^{-3}\) for up to two \(z,y\) derivatives, \(CN\|f\|\delta^{-2}\) for one \(x\)-derivative alone and \(CN\|f\|\delta^{-3}\) for one \(x\)-derivative with one \(z,y\) derivative. Double integration of a bound \(\delta^{-3}\) costs at most \(1/(2N\delta)\), since the margin at earlier points increases by \(N\) times the remaining \(x\)-length plus the remaining \(z\)-length. Since \(\delta^{-2}\le\rho\delta^{-3}\), the terms of type 1 on the unknown have norm at most \(C/N+C\rho\), and type 2 has norm bounded independently of \(N\). The constants do not increase on shrinking \(\rho\) in a fixed larger coefficient chart.

For type 3 consider the unknown primitive (6) itself as a function on the diamond. At fixed \(b,u\) integrate over \(p'=p_0+\theta x\), \(0\le\theta\le1\), using \(\mu=\sqrt{b-p'}\). Then \(r'=u/\mu,\ z'=b-B_*(p',r')\) satisfy
\[
       |z'-z|+|r'-r|\le C l,\qquad
       |\lambda-\mu|\le C l,\quad |d\mu|\le C |x|\,d\theta,\qquad
       l=(1-\theta)|x| .
\]
Thus the earlier margin is at least \(\delta+(N-C)l\). The primitive, including the factor \(1/\mu\) for \(F^i\), has norm at most
\[
                  C^{m+1}(\rho/N)^m\|h_i\|/m!.
\]
It is holomorphic there by path integration. Cauchy's bounds applied **to this primitive** and the same double integration therefore make the sum of all type 3 operator norms \(O(\rho/N)\). The known parts and their derivatives converge normally on the chart with margin by the estimates for the history in (6).

Use the vector norm \(\max_j \sigma^j\|h_j\|\), with fixed \(0<\sigma<1\) small so that all type 2 terms together have norm below \(1/4\) by strict triangularity. Then shrink \(\rho\) and increase \(N\) so types 1 and 3 together have norm below \(1/2\), allowing the fixed factor \(\sigma^{1-h}\) for the latter. The integral equation is a contraction with known part of finite norm. The solution agrees with the old germs on a smaller diamond by the same uniqueness there. All chosen domain sizes depend on coefficient bounds and available domains, independently of the sizes of the known data.

On a smaller diamond the inverse shift now continues \(F\): for nearby endpoints keep \(b,u\) fixed along the last portion of (6), with the preceding margin estimate and then a fixed small \(u\)-disk for Cauchy bounds on compact subdiamonds. Earlier paths have entire \(u\) available. Thus the factorial estimates in the shift calculus apply. The equation for \(H\) in (5) is preserved by identity. Its continuation has all \(r\)-values by the first continuation fact, and the full disk \(B\) by the second. Taking \(p_0\) close enough before the putative obstruction crosses it, since \(r=g_0/\sqrt{b_0-p}\) varies continuously and the sizes of the diamonds are uniform. This contradiction proves continuation along the entire path.

##### Appendix II. Angular coefficients for the entire term

Here \(P=0,\ g^2=b\), and \(f=F\) denotes the far pattern; the transform of any field is its nonnegative factorial transform as in Appendix I. The equation (5) and its second continuation fact cited below are those in the internal appendix to Appendix I. The path condition (8) there excludes \(0,\pm g\) in the \(\lambda\) variable. Coordinates (1) here mean \(Z_1-iZ_2=t^2,\ Z_1+iZ_2=b-u^2,\ Z_3=tu\) and (2) is the distance formula of the main statement. The estimate (M) proved at the end is (H) above for the plus sign; conjugation exchanges the weights and gives the minus sign. The conormal formula uses the same outgoing normalization as in the main statement.

###### Passing through the projection with the entire part

The argument so far was local in the offset plane. The same exterior datum supplies an entire term, and for this term we can transfer the continuation to the center of the projection test regardless of its position in the solid.

For each sign let
\[
       \mathcal E_\epsilon(Z)=
             \int_{S^2} f_\epsilon(\omega)e^{\epsilon ik Z\cdot\omega}
                         \,d\omega,\quad f_+=f,\quad f_-=\bar f .
\]
The two values of \(S\) at \((T,b,u)\) and \((-T,b,-u)\) sum to a nonzero constant times \(\mathcal E_\epsilon\) in the coordinates (1). Indeed these arguments give the identical target with opposite root by (2); the summed kernels are a constant times \(\sin(kr_q)/r_q\). Use
\(\int_{S^2}e^{\epsilon ik(Z-q)\cdot\omega}\,d\omega=4\pi\sin(kr_q)/(kr_q)\), valid also at zero by the entire series, and the far-field representation of the fixed source. For the negative sign this gives precisely the conjugate pattern with the negative phase. Thus the transform \(F_{\mathcal E}\) of the entire term has the same path continuation just proved: the second summand uses \(-F(-\lambda,b,-u)\), and (8) is invariant under reversal. In particular its \(H_{\mathcal E}=\lambda F_{\mathcal E}\) continues with entire \(r\) at every step.

There is a separate initial chart at large \(\lambda\) for \(\mathcal E_\epsilon\), over **any** given bounded disk of offsets, with all finite \(u\). Indeed the source kernel \(\sin(kr_q)/r_q\) is entire with modulus at most \(C e^{k|r_q|}\); on this disk \(|r_q|\le C_0 |t|+C_R\) when \(|u|\le R\), by the squared formula (2) without any choice of root. Thus \(C_0\) can be independent of \(R\). Its Laurent series has no negative powers of \(T\) since the target (1) is polynomial in \(t\) at fixed \(b,u\). Therefore (5) holds with \(J=0\) over this whole initial chart.

We claim that at \(b=0\) the initial germ \(F_{\mathcal E}(\lambda,0,u)\) extends as a single-valued function to every \(\lambda\ne0\), with entire \(u\). To see this, take any radial segment down to a nonzero radius in the \(\lambda\)-plane at \(b=0\), starting sufficiently far out. Its induced \(p=-\lambda^2\) path is a radial segment missing zero. Choose \(b_0\) in a fixed smaller offset disk of the graph off the ray of this segment. Join \(b_0\) to zero by a path missing the segment, for example the straight segment. The initial \(p_i\) can be taken so large that \(H_{\mathcal E}\) is available over a disk containing this joining path with margin, using the square root \(\sqrt{b-p_i}\) fixed by the original starting value. At \(b=b_0\) lift the \(p\)-path by \(\lambda=\sqrt{b_0-p}\). The lift satisfies (8), since \(p\) is neither zero nor \(b_0\). Thus we have continuation at \(b_0\) along the whole \(p\)-path. Cover the joining path by finitely many successive overlapping offset disks missing the compact \(p\)-path, with their initial data at \(p_i\) in the initial chart just described. Apply the second continuation fact for (5) successively, starting each time at an available point of overlap. The roots used along this transfer agree on the path rectangle by continuous choice from its initial edge. This proves continuation at zero offset along the desired radial segment. One may use a fixed sufficiently large outer radius for all directions by using the same bounded initial offset disk.

These radial continuations glue. For any closed annulus inside the punctured plane up to that outer circle, each radial continuation works on an open angular interval around its ray by compactness of the segment and analytic neighborhoods. Shrink these intervals to obtain sectors over the whole radial range. On each component of any overlap the determinations agree by identity from the outer collar. This proves the claim, locally uniformly in \(u\), and no assumption about the monodromy of \(F\) for the original source is used.

Since the coefficient transform of the entire term is holomorphic off zero, Cauchy integration on any circle \(|\lambda|=\delta'>0\) gives \(|[T^j]\mathcal E_\epsilon|\le C_{R,\delta'}(\delta')^j/j!\) at \(b=0,\ |u|\le R\). Consequently for **both** signs
\[
     |\mathcal E_\epsilon(Z(t,u))|\le C_{R,\eta}e^{\eta |t|},
     \qquad Z(t,u)=\tfrac12(t^2-u^2,i(t^2+u^2),2tu),
     \quad |u|\le R,\quad \eta>0 .                                    \tag{10}
\]

###### The measured coefficients and uniqueness of the axis

Let \(P_{nj}(\omega)\) be the coefficient of \(t^j u^{2n-j}\) in \((Z(t,u)\cdot\omega)^n\), for \(0\le j\le 2n\). Each is a homogeneous harmonic polynomial of degree \(n\) in the angular argument, since \(Z^2=0\). Its azimuthal weight is \(j-n\), directly from
\[
 Z(t,u)\cdot\omega=\tfrac12(t^2(\omega_1+i\omega_2)
                      -u^2(\omega_1-i\omega_2)+2tu\omega_3).
\]
Their squared sphere norms are
\[
    \|P_{nj}\|_2^2=\frac{4\pi n!}{2^n(2n+1)!!}\binom{2n}{j}.
\]
Indeed different weights are orthogonal, and integrating \(|Z\cdot\omega|^{2n}\) pairs only \(Z\) with \(\bar Z\) because \(Z^2=0\). The sphere moment of \(2n\) linear factors is \(4\pi/(2n+1)!!\) times the sum over pairings, by polarizing the elementary integral of a single linear form to power \(2n\). Use \(Z\cdot\bar Z=(|t|^2+|u|^2)^2/2\) and compare coefficients. Thus these give the normalized spherical harmonics up to scalar and phase, with reciprocal norms at most \(C^{n+1}\).

In the Taylor series of the field in (10) the coefficient at this bidegree is \((\epsilon ik)^n\int f_\epsilon P_{nj}/n!\). Take \(j=n+|m|\). The two signs give both required absolute harmonic coefficients after division by the norm, since the integrals test opposite weights upon conjugating \(f\). For \(n\ge1\), apply (10) with \(R=1\) on radii \(|t|=j/\eta,\ |u|=1\). This gives
\[
             |f_{nm}|\le C_\eta C^{n+1} n! (e\eta/j)^j
\]
with \(k\) absorbed into \(C\). Using \(n\le j\le 2n\) and choosing \(\eta\) sufficiently small proves (M) for every \(\delta\), absorbing \(n=0\) into the constant.
