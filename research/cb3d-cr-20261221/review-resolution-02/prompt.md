Run_id: 20261221T133252Z_cf8525f83268. Statement: Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Write $\gamma$ for trace on $\Sigma$. For real bounded symmetric $R,H$ on $L^2(\Sigma;\mathbb R)$ acting by complex linearity, $C=R+iH$, $H\ge c\,\mathrm{Id}$ with $c>0$, define
$$
 (\Delta+1)v_j=0\text{ in }Q,\quad v_j|_I=0,\quad
 (\partial_\nu+C\gamma)v_j=g_j\text{ on }\Sigma,\qquad
 V_{ij}=\int_\Sigma g_i\gamma v_j,\quad \Phi=-\Im\mathrm{tr}\,V .
$$
Use well-posedness, independence of the two real inputs, $V^t=V$, $-\Im V\ge0$ and $\Phi=0$ exactly for equality of the two complete complex far fields, without restrictions on multiplicity. 
In the work below prove the well-posedness, positivity, equivalence and rescaling as inputs, then HR1–HR7, including the comparison and accumulation assertions. The HR comparison uses the actual physical loss. The hypotheses of the conditional theorem are not claimed to be realized. No general uniqueness claim. The attached physical preliminaries stop before any shape differentiation.
# Resolving a descending sequence of buried walls from the actual Robin losses

## HR1. A sufficient high-frequency budget and its converse obstruction

This result concerns a single fixed envelope $O$ throughout. It uses the real three-dimensional equations and the true Robin losses at the endpoints. No seam equations, spectral restrictions on the room, slope condition or path between endpoints are assumed. The result pays the higher-order costs of a sequence **if** one obtains small physical losses within the indicated frequency budget. It does not produce that sequence.

Use physical units $k=1$, $p=e^{iz}$ and the one-room mirror setting of the question. Fix a legal smooth starting geometry $A_0,MA_0$. Write the full smooth wall $S_0=\partial A_0$ as the buried face $I_0$, exposed face $M\Sigma$ and common seam $\Gamma$. Use scalar graphs
$$
                P\longmapsto P+h(P)n_0(P),\qquad P\in S_0
$$
in a fixed smooth tube, with $n_0$ pointing into the fluid and $h=0$ on $M\Sigma$. Use only smooth real $h$. Take a sufficiently small fixed closed $C^1$ graph ball inside a larger safe tube of legal graphs with the same envelope, and assume
$$
                            \|h\|_{C^2}\le K.                     \tag{HR.1}
$$
The ball can be chosen before the higher norms. Indeed on a collar of the seam the amplitude is at most the $C^1$ size times distance on the wall to the seam. Transversality bounds from below the distances of the original buried points to the test face and to the reflection plane by positive multiples of that distance. Off the collar the corresponding margins are positive by compactness. Small graphs therefore stay buried on the same side and keep the complete wall embedded. The graph motion extends by a cutoff to a diffeomorphism on the original material and its exterior. It can also be extended bi-Lipschitzly in the room, fixing $\Sigma$. In normal coordinates $(P,t)$ near the rim cut the added displacement off at $|t|$ a small multiple of distance from $P$ to the seam on the buried side, leaving it zero on the other side. Its Lipschitz norm is small by the amplitude bound. The construction extends over the rest of the compact face by a fixed cutoff. Thus the partition and connectedness persist, with a common ball of positive volume in the room. The same geometric statements hold in the $C^1$ closure with the corresponding boundary regularity.

Use impedances as in (1) of the question, bounded in operator norm with a common positive lower bound on the dissipative part. They may be the same at every step. Write $\Phi(h)$ for the actual loss, with the full exterior pressure $g$ for $O$ fixed. In this file $\log$ is natural.

**Summable motion from resolution.** Suppose a sequence in this graph ball satisfies (HR.1) and
$$
            \Phi(h_j)\le C e^{-c j},\qquad c>0,                    \tag{HR.2}
$$
including the case of repeated halving. For each integer $l\ge3$ define
$$
             p_l=\limsup_{j\to\infty}
                       \frac{\log(2+\|h_j\|_{C^l})}{\log(2+j)} .
$$
If
$$
                         \liminf_{l\to\infty} p_l/l<1,             \tag{HR.3}
$$
then for all fixed nonnegative integers $r,N$ one has
$$
             \|h_{j+1}-h_j\|_{C^r}\le C_{r,N}(1+j)^{-N}.           \tag{HR.4}
$$
In particular $\sum_j\|h_{j+1}-h_j\|_{C^r}<\infty$ at each fixed $r\ge0$ by taking $N>1$ in (HR.4). The smooth limit gives a genuine physical mirror match with positive symmetric difference. Starting on a sufficiently late tail makes the total payment in each fixed prescribed finite list of norms arbitrarily small. No finite $C^\infty$ radius is being charged simultaneously.

One instance of (HR.3) is a spatial resolution parameter $\Lambda_j\lesssim (1+j)^\kappa$, $\kappa<1$, with bounds $C_l\Lambda_j^{l-1}$ through each fixed derivative order. Frequencies here are described by derivative bounds, without imposing finite Fourier support. Conversely on a graph ball **without** any genuine smooth completion, an actual sequence satisfying (HR.1) and (HR.2) must have
$$
                         \liminf_{l\to\infty}p_l/l\ \ge\ 1 .       \tag{HR.5}
$$
This necessity concerns the same sequence, including all its higher derivatives. The result does not require $C^\infty$ compactness of the sequence as an input.

Even with only (HR.1), any sequence with $\Phi\to0$ converges in $C^1$ to a single $C^{1,1}$ physical completion in the closure. This completion need not a priori be smooth and cannot on that information alone be claimed as an original counterexample. There is at most one such completion in the closure. In particular if every $C^{1,1}$ completion is excluded, all the losses in this ball have a common positive lower bound.

. Proof:
# theorem thm:paid_resolution_full

## statement
Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Write $\gamma$ for trace on $\Sigma$. For real bounded symmetric $R,H$ on $L^2(\Sigma;\mathbb R)$ acting by complex linearity, $C=R+iH$, $H\ge c\,\mathrm{Id}$ with $c>0$, define
$$
 (\Delta+1)v_j=0\text{ in }Q,\quad v_j|_I=0,\quad
 (\partial_\nu+C\gamma)v_j=g_j\text{ on }\Sigma,\qquad
 V_{ij}=\int_\Sigma g_i\gamma v_j,\quad \Phi=-\Im\mathrm{tr}\,V .
$$
Use well-posedness, independence of the two real inputs, $V^t=V$, $-\Im V\ge0$ and $\Phi=0$ exactly for equality of the two complete complex far fields, without restrictions on multiplicity. 
In the work below prove the well-posedness, positivity, equivalence and rescaling as inputs, then HR1–HR7, including the comparison and accumulation assertions. The HR comparison uses the actual physical loss. The hypotheses of the conditional theorem are not claimed to be realized. No general uniqueness claim. The attached physical preliminaries stop before any shape differentiation.
# Resolving a descending sequence of buried walls from the actual Robin losses

## HR1. A sufficient high-frequency budget and its converse obstruction

This result concerns a single fixed envelope $O$ throughout. It uses the real three-dimensional equations and the true Robin losses at the endpoints. No seam equations, spectral restrictions on the room, slope condition or path between endpoints are assumed. The result pays the higher-order costs of a sequence **if** one obtains small physical losses within the indicated frequency budget. It does not produce that sequence.

Use physical units $k=1$, $p=e^{iz}$ and the one-room mirror setting of the question. Fix a legal smooth starting geometry $A_0,MA_0$. Write the full smooth wall $S_0=\partial A_0$ as the buried face $I_0$, exposed face $M\Sigma$ and common seam $\Gamma$. Use scalar graphs
$$
                P\longmapsto P+h(P)n_0(P),\qquad P\in S_0
$$
in a fixed smooth tube, with $n_0$ pointing into the fluid and $h=0$ on $M\Sigma$. Use only smooth real $h$. Take a sufficiently small fixed closed $C^1$ graph ball inside a larger safe tube of legal graphs with the same envelope, and assume
$$
                            \|h\|_{C^2}\le K.                     \tag{HR.1}
$$
The ball can be chosen before the higher norms. Indeed on a collar of the seam the amplitude is at most the $C^1$ size times distance on the wall to the seam. Transversality bounds from below the distances of the original buried points to the test face and to the reflection plane by positive multiples of that distance. Off the collar the corresponding margins are positive by compactness. Small graphs therefore stay buried on the same side and keep the complete wall embedded. The graph motion extends by a cutoff to a diffeomorphism on the original material and its exterior. It can also be extended bi-Lipschitzly in the room, fixing $\Sigma$. In normal coordinates $(P,t)$ near the rim cut the added displacement off at $|t|$ a small multiple of distance from $P$ to the seam on the buried side, leaving it zero on the other side. Its Lipschitz norm is small by the amplitude bound. The construction extends over the rest of the compact face by a fixed cutoff. Thus the partition and connectedness persist, with a common ball of positive volume in the room. The same geometric statements hold in the $C^1$ closure with the corresponding boundary regularity.

Use impedances as in (1) of the question, bounded in operator norm with a common positive lower bound on the dissipative part. They may be the same at every step. Write $\Phi(h)$ for the actual loss, with the full exterior pressure $g$ for $O$ fixed. In this file $\log$ is natural.

**Summable motion from resolution.** Suppose a sequence in this graph ball satisfies (HR.1) and
$$
            \Phi(h_j)\le C e^{-c j},\qquad c>0,                    \tag{HR.2}
$$
including the case of repeated halving. For each integer $l\ge3$ define
$$
             p_l=\limsup_{j\to\infty}
                       \frac{\log(2+\|h_j\|_{C^l})}{\log(2+j)} .
$$
If
$$
                         \liminf_{l\to\infty} p_l/l<1,             \tag{HR.3}
$$
then for all fixed nonnegative integers $r,N$ one has
$$
             \|h_{j+1}-h_j\|_{C^r}\le C_{r,N}(1+j)^{-N}.           \tag{HR.4}
$$
In particular $\sum_j\|h_{j+1}-h_j\|_{C^r}<\infty$ at each fixed $r\ge0$ by taking $N>1$ in (HR.4). The smooth limit gives a genuine physical mirror match with positive symmetric difference. Starting on a sufficiently late tail makes the total payment in each fixed prescribed finite list of norms arbitrarily small. No finite $C^\infty$ radius is being charged simultaneously.

One instance of (HR.3) is a spatial resolution parameter $\Lambda_j\lesssim (1+j)^\kappa$, $\kappa<1$, with bounds $C_l\Lambda_j^{l-1}$ through each fixed derivative order. Frequencies here are described by derivative bounds, without imposing finite Fourier support. Conversely on a graph ball **without** any genuine smooth completion, an actual sequence satisfying (HR.1) and (HR.2) must have
$$
                         \liminf_{l\to\infty}p_l/l\ \ge\ 1 .       \tag{HR.5}
$$
This necessity concerns the same sequence, including all its higher derivatives. The result does not require $C^\infty$ compactness of the sequence as an input.

Even with only (HR.1), any sequence with $\Phi\to0$ converges in $C^1$ to a single $C^{1,1}$ physical completion in the closure. This completion need not a priori be smooth and cannot on that information alone be claimed as an original counterexample. There is at most one such completion in the closure. In particular if every $C^{1,1}$ completion is excluded, all the losses in this ball have a common positive lower bound.

## proof
### Three domains and the two quadratic forms

We use the standard elementary background of Helmholtz theory. On a bounded obstacle with Lipschitz boundary and connected exterior the zero Dirichlet scattering problem for an entire plane wave has a unique locally finite $H^1$ total (including up to the wall) with outgoing scattered part. Two outgoing solutions of the Helmholtz equation beyond a ball with the same full far field agree there by Rellich's lemma. One can obtain these facts by expansion in spherical harmonics outside a larger sphere. The outgoing components are multiples of $h_\ell^{(1)}(r)$ with nonzero leading coefficients. For the variational construction on the truncated exterior the exact outer Dirichlet-to-Neumann map at radius $L$ has multipliers $(h_\ell^{(1)})'(L)/h_\ell^{(1)}(L)$ with strictly positive imaginary part by the Wronskian and leading real part $-(\ell+1)/L+O(1)$ by the fixed-argument large-order Bessel formula. Thus its negative contributes a positive principal form on $H^{1/2}$ up to compact terms. The truncated form is Fredholm by adding a mass and using the compact embeddings, and the imaginary part and continuation give uniqueness. One imposes the inhomogeneous outer condition by applying $\partial_r-\mathrm{DtN}$ to the plane. The limiting amplitude convention follows from the same expansion or Green's formula. Throughout we use the usual Sobolev trace, compactness, local smooth-boundary elliptic estimates and interior analyticity for Helmholtz. The edge estimates needed in addition are proved below.

The two transverse one-sided walls give the exposed and buried faces in the statement, including
$$G_A=E\ \dot\cup\ \Sigma\ \dot\cup\ Q.$$
The second exterior is its mirror. In particular the chamber and the mirror chamber supply positive symmetric difference. The envelope is Lipschitz, $Z=Z\circ M$ by uniqueness, and off the seam it is smooth up to the faces. Here is the regularity of the actual pressure needed in this argument. Near the seam use the two smooth signed distances and nearest seam arclength, at a right angle. The symmetric positive weak gradient matrix is identity along the seam. Near each coordinate plane $x_i=0$, $i=1,2$, with $j=3-i$, add to the other coordinates $x_k$ the correction
$$
       -x_i\zeta(x_i/x_j)
             A_{ik}(x|_{x_i=0})/A_{ii}(x|_{x_i=0}),
$$
where $A$ denotes that matrix, and the smooth cutoff is one about zero, supported in $(-1/3,1/3)$. The quotient is $O(x_j)$ with bounded derivatives. Thus the corrections have disjoint collars and extend by zero at the edge as $C^{1,1}$ with vanishing first derivatives there: differentiating twice on the support only gives bounded terms. They fix the two sides and give a locally invertible near-identity change. On the plane the derivative in the $k$th row for $k\ne i$ is $e_k^t-(A_{ik}/A_{ii})e_i^t$. Conjugation by that derivative and division by the Jacobian eliminate mixed normal entries. Now reflect $Z$ oddly across both planes, the density evenly and the matrix by reflecting its two indices. Mixed entries vanish at their reflection planes, so the result is Lipschitz and elliptic. The weak equation holds throughout by restricting the doubly odd part of each test, a zero-Dirichlet test on the planes. Interior difference quotients yield $H^2$, preserved back in the original coordinates. In particular the complete face normal derivatives are in $L^2$ and give Green's formula by the divergence theorem in Lipschitz charts for $H^1$ fluxes, with outward derivative of $E$ on $\Sigma$ equal to $-q$. Any fixed real combination annihilating $g$ would give a real combination of the two totals zero along with its normal derivative on an open face. Zero extension through a subpatch is weak Helmholtz and hence analytic, so the combination vanishes throughout $E$. At infinity the same combination of $\cos z,\sin z$ would be $O(r^{-1})$. Taking fixed $z=0,\pi/2$ and going to infinity in a transverse direction gives both coefficients zero.

Use $X=\{v\in H^1(Q):v|_I=0\}$ with its full $H^1$ norm. The weak operator is represented bilinearly by
$$
 a(u,w)=\int_Q(\nabla u\cdot\nabla w-uw)+
 \int_\Sigma (C\gamma u)\gamma w .
$$
The load is $\ell_j(w)=\int_\Sigma g_j\gamma w$. Conjugation of the test is allowed. Relative to the coercive form with positive mass the two differences are compact by compact volume and $L^2$ trace maps. A null solution tested against its conjugate has zero trace on $\Sigma$ by the positive imaginary part. It has zero conormal there as well, hence vanishes by local continuation and connectedness. This gives the unique bounded inverse even at full Dirichlet resonances. Symmetry gives $V_{ij}=a(v_i,v_j)$. For real $\xi$ test the combination $\sum\xi_jv_j$ against its conjugate. With $K=-\Im V$ (entrywise imaginary part),
$$
 \xi^t K\xi=\|H^{1/2}\textstyle\sum_j\xi_j\gamma v_j\|_2^2,\qquad
 \Phi=\sum_j\|H^{1/2}\gamma v_j\|_2^2 .
 \tag{R1}
$$
Also $\|V\|_2\le \left(\sum\|g_i\|_2^2/c\right)^{1/2}\sqrt\Phi$, using the operator norm for matrices.

If $\Phi=0$ both traces vanish, the nonlocal terms are zero and both solutions are real by conjugation and uniqueness (the conjugate again has zero trace and the same real conormal). Glue $v_1+iv_2$ on $Q$ to $Z$ on $E$. This gives an $H^1_{\rm loc}$ field, also $H^1$ on bounded truncations of the fluid, by equality of the two traces on $\Sigma$. In the distributional equation the two outward fluxes $q$ and $-q$ cancel on the open face. The edge lies on the physical boundary and is avoided by compactly supported tests in the fluid. There is no interior edge source. On $I$ and $M\Sigma$ the trace is zero and the remainder of the wall has area zero. The scattered part is exactly the outgoing one at infinity. Thus it is $U_A$, and reflection gives $U_B$ with the same incident coefficient and the same field on $E$. Conversely equality of far fields gives equality on $E$ by Rellich and continuation, hence zero on both exposed faces and equality with $Z$ by exterior uniqueness. The restriction of $U_A$ to $Q$ has zero Dirichlet trace on both faces. Its real parts in the sense of the two quadratures have conormals $g_j$ on the open $\Sigma$ by interior smoothness there. To pass to weak tests up to the seam, one can first truncate boundedly the real and imaginary parts of an $X$ test and then cut out the edge by a logarithmic cutoff between radii $\delta^2,\delta$. The squared $L^2$ gradient cost is $O(1/|\log\delta|)$ and the cutoffs converge in this use in $H^1$. Integration away from the edge and density prove the mixed identities. Thus the two components are $v_j$, giving $\Phi=0$. At zero the chamber necessarily contains two independent real Dirichlet modes by independence of $g$. For any original $k,d$, the transformation $X=k^{-1}P X_{\rm mod}$, $P$ orthogonal with $P e_z=d$, preserves all the material conditions and sends the far field to $k^{-1}F(P^t\omega)$ by direct substitution.



# Resolving a descending sequence of buried walls from the actual Robin losses

## HR1. A sufficient high-frequency budget and its converse obstruction

This result concerns a single fixed envelope $O$ throughout. It uses the real three-dimensional equations and the true Robin losses at the endpoints. No seam equations, spectral restrictions on the room, slope condition or path between endpoints are assumed. The result pays the higher-order costs of a sequence **if** one obtains small physical losses within the indicated frequency budget. It does not produce that sequence.

Use physical units $k=1$, $p=e^{iz}$ and the one-room mirror setting of the question. Fix a legal smooth starting geometry $A_0,MA_0$. Write the full smooth wall $S_0=\partial A_0$ as the buried face $I_0$, exposed face $M\Sigma$ and common seam $\Gamma$. Use scalar graphs
$$
                P\longmapsto P+h(P)n_0(P),\qquad P\in S_0
$$
in a fixed smooth tube, with $n_0$ pointing into the fluid and $h=0$ on $M\Sigma$. Use only smooth real $h$. Take a sufficiently small fixed closed $C^1$ graph ball inside a larger safe tube of legal graphs with the same envelope, and assume
$$
                            \|h\|_{C^2}\le K.                     \tag{HR.1}
$$
The ball can be chosen before the higher norms. Indeed on a collar of the seam the amplitude is at most the $C^1$ size times distance on the wall to the seam. Transversality bounds from below the distances of the original buried points to the test face and to the reflection plane by positive multiples of that distance. Off the collar the corresponding margins are positive by compactness. Small graphs therefore stay buried on the same side and keep the complete wall embedded. The graph motion extends by a cutoff to a diffeomorphism on the original material and its exterior. It can also be extended bi-Lipschitzly in the room, fixing $\Sigma$. In normal coordinates $(P,t)$ near the rim cut the added displacement off at $|t|$ a small multiple of distance from $P$ to the seam on the buried side, leaving it zero on the other side. Its Lipschitz norm is small by the amplitude bound. The construction extends over the rest of the compact face by a fixed cutoff. Thus the partition and connectedness persist, with a common ball of positive volume in the room. The same geometric statements hold in the $C^1$ closure with the corresponding boundary regularity.

Use impedances as in (1) of the question, bounded in operator norm with a common positive lower bound on the dissipative part. They may be the same at every step. Write $\Phi(h)$ for the actual loss, with the full exterior pressure $g$ for $O$ fixed. In this file $\log$ is natural.

**Summable motion from resolution.** Suppose a sequence in this graph ball satisfies (HR.1) and
$$
            \Phi(h_j)\le C e^{-c j},\qquad c>0,                    \tag{HR.2}
$$
including the case of repeated halving. For each integer $l\ge3$ define
$$
             p_l=\limsup_{j\to\infty}
                       \frac{\log(2+\|h_j\|_{C^l})}{\log(2+j)} .
$$
If
$$
                         \liminf_{l\to\infty} p_l/l<1,             \tag{HR.3}
$$
then for all fixed nonnegative integers $r,N$ one has
$$
             \|h_{j+1}-h_j\|_{C^r}\le C_{r,N}(1+j)^{-N}.           \tag{HR.4}
$$
In particular $\sum_j\|h_{j+1}-h_j\|_{C^r}<\infty$ at each fixed $r\ge0$ by taking $N>1$ in (HR.4). The smooth limit gives a genuine physical mirror match with positive symmetric difference. Starting on a sufficiently late tail makes the total payment in each fixed prescribed finite list of norms arbitrarily small. No finite $C^\infty$ radius is being charged simultaneously.

One instance of (HR.3) is a spatial resolution parameter $\Lambda_j\lesssim (1+j)^\kappa$, $\kappa<1$, with bounds $C_l\Lambda_j^{l-1}$ through each fixed derivative order. Frequencies here are described by derivative bounds, without imposing finite Fourier support. Conversely on a graph ball **without** any genuine smooth completion, an actual sequence satisfying (HR.1) and (HR.2) must have
$$
                         \liminf_{l\to\infty}p_l/l\ \ge\ 1 .       \tag{HR.5}
$$
This necessity concerns the same sequence, including all its higher derivatives. The result does not require $C^\infty$ compactness of the sequence as an input.

Even with only (HR.1), any sequence with $\Phi\to0$ converges in $C^1$ to a single $C^{1,1}$ physical completion in the closure. This completion need not a priori be smooth and cannot on that information alone be claimed as an original counterexample. There is at most one such completion in the closure. In particular if every $C^{1,1}$ completion is excluded, all the losses in this ball have a common positive lower bound.

## HR2. Pair estimate

For two graphs in the stated class put
$$
 d=\|h_1-h_2\|_\infty,\qquad
 e=\sqrt{\Phi(h_1)}+\sqrt{\Phi(h_2)},\qquad U_i=U_{A(h_i)} .
$$
All comparisons use the same reference tube. There are finite $L>0$ and positive constants $C,c$ determined by the low-order bounds and the fixed experiment such that for sufficiently small $e>0$ and $0<r<r_*$,
$$
                  d^L\le C\left(r^{1/2}
                             +r^{-2}\exp(-c r|\log e|)\right).    \tag{HR.6}
$$
There is a higher-order version. For any integer $m\ge1$ and $mr<r_*$,
$$
                  d^L\le C_m\left(
                          r^m M_m+r^{-2}\exp(-c r|\log e|)\right),
                  \qquad
 M_m=1+\sum_i\|U_i\|_{C^m(\text{fixed wall collar on its fluid side})}.
                                                                    \tag{HR.7}
$$
The radius $r_*$ and the exponent $L$ need only the low-order assumptions. The essential linear factor $r$ in the exponent of the propagation term comes from **one common interior ball tangent at each observed point**. A propagation chain all the way to scale $r$ without this construction could change the threshold in (HR.3).

For instance (HR.6) implies $d\le C_\eta|\log e|^{-\eta}$ for every fixed $0<\eta<1/(2L)$ by taking $r=|\log e|^{-2L\eta}$. Thus the graph costs of low-order motion are linked to the actual losses and not to a prescribed speed. We prove the estimates in HR3–HR6 and use (HR.7) for (HR.4) in HR7.

## HR3. From both physical losses to the common fluid

Denote by $Z$ the total field of $O$. Fix a ball $B_*$ in the far exterior. The uniform estimates used first are
$$
 \begin{split}
  \|U_i\|_{H^2(G_{A_i}\cap B_R)}&\le C_R,\\
  \|U_i-Z\|_{L^2(B_*)}&\le C\sqrt{\Phi(h_i)} .                    \tag{HR.8}
 \end{split}
$$
Take $R$ large enough for the wall collars and the fixed bounded paths below. Here is a verification of uniformity at the indicated low orders. The graph class is precompact in $C^1$ with $C^{1,1}$ limits in the same safe ball. The ordinary exterior Dirichlet problem, with the exact outgoing sphere operator on a larger sphere, has a bounded $H^1$ inverse. This uses the mass-shift compactness argument and Rellich uniqueness, as in G2 of [flow-glue.md](flow-glue.md). On the fixed truncation the usual graph extensions give $C^1$-convergent identifications, fixed near the outer sphere. The pulled-back variational operators are norm continuous and invertible also at every limit. Thus the inverse bounds are uniform. The same holds for compactly supported $L^2$ forcing and zero boundary data. Local $H^2$ up to the complete wall is uniform by boundary flattening with uniformly Lipschitz first derivatives. In a flat half box take first tangential difference quotients of the weak equation with nested cutoffs. The coefficient differences divided by the shift are bounded, and the forcing is paired against the opposite difference quotient of the test. Ellipticity gives all second derivatives with a tangential index in $L^2$. The equation solves for the remaining second derivative. Interior regularity and a fixed finite cover give the claim. In particular $U_i$ are uniformly bounded and $1/2$-Hölder up to the wall by extension in these charts and the three-dimensional Sobolev estimate.

For the second line the following part of the gluing estimate suffices. Write $w=v_1+i v_2$ for the complex combination of the two Robin solutions on this room and $t=\gamma w$ on $\Sigma$. The positive imaginary part identity gives $\|t\|_2\le C\sqrt\Phi$. Use the field $Z$ on $E$ and $w$ on $Q$ as a piecewise comparison with $U_i$. Test against the outgoing solution of $(-\Delta-1)\varphi=f$ on $G_{A_i}$ with zero Dirichlet data and $f$ supported on $B_*$. Bilinear Green identities have no outer term for the difference since both outgoing fields have the same symmetric sphere operator. The noncanceling interface data of the piecewise field are its jump $t$ and the sum of its two outward derivatives $-Ct$. The remaining complete physical boundary has zero values. Thus the pairing of $U_i-Z$ with $f$ is bounded by
$$
 \big(\|t\|_2+\|Ct\|_2\big)
               \big(\|\varphi\|_{L^2(\Sigma)}
                      +\|\partial_\nu\varphi\|_{L^2(\Sigma)}\big)
                       \le C\sqrt\Phi\,\|f\|_2.
$$
Here use the uniform $H^2$ estimate and traces, also up to the rim by local extension on the complete wall. The Green identity on the room uses the Robin weak equation. On $E$ use the actual Dirichlet pressure on the two faces as in G2. This proves (HR.8) for varying impedances under the stated bounds.

In particular $U_1-U_2$ is small on the fixed exterior ball. Under $C^1$ graph convergence the physical fields pulled back in the truncation converge in $H^1$, by the same inverse argument. Therefore any $C^1$ limit of graphs with losses tending to zero has total equal to $Z$ on $E$ by (HR.8) and interior analyticity. By mirror symmetry of the fixed envelope and incidence its two far fields agree. This conclusion also applies to $C^{1,1}$ limits.

## HR4. A uniform lower bound on the fluid side of the wall

There are $c_0,r_0,L>0$ such that, for every graph in (HR.1) and its $C^1$ limits and every point $P$ on the resulting complete wall,
$$
   \sup_{G_{A(h)}\cap B(P,r)}|\Re U_{A(h)}|\ge c_0 r^L,
                                      \qquad 0<r<r_0.               \tag{HR.9}
$$
We explain the frequency argument since no uniform bound on any higher wall derivative may be used.

Translate and rotate locally to write the wall as $x_3=H(y)$ with $y\in\mathbb R^2$, $H(0)=0$, $\nabla H(0)=0$, fluid above. The $C^{1,1}$ bounds and radii are uniform. In a smaller patch, using a smooth compactly supported unit-integral mollifier at scale $t$, put $P_t=\eta_t*\nabla H$, $P_0=\nabla H$. For $t\ge0$ the map
$$
            (y,t)\mapsto (y-tP_t(y),\,H(y)+t)
$$
is a uniform $C^{1,1}$ chart with normal last vector on the boundary. Indeed derivatives of order $a\ge1$ of $P_t$ in $y,t$ have size at most $C_a t^{1-a}$ by the Lipschitz bound and cancellation of the differentiated kernels. Also $P_t-P_0=O(t)$. These give the asserted Lipschitz bound of the first chart derivatives and invertibility by closeness to identity on a small patch. Include an additional real variable $\tau$ without change.

The lift $w=e^\tau\Re U_{A(h)}$ is harmonic in physical four-dimensional coordinates. In this half-space chart its equation is $\operatorname{div}(A\nabla w)=0$ with uniformly Lipschitz symmetric positive $A$, $A(0)=1_{\rm mat}$ and no normal-tangential mixed terms on the flat boundary. Its Dirichlet trace there is zero. With $K$ now the half-space in four dimensions, centered radial variable $r$, sphere normal $\nu$, $\mu=\nu\cdot A\nu$ and $T=Ay'/\mu$ for the full four-vector $y'$, use
$$
 D(r)=\int_{K\cap B_r}\nabla w\cdot A\nabla w,\quad
 H_0(r)=\int_{K\cap\partial B_r}\mu w^2,\quad J=A\nabla w\cdot\nu .
$$
The identities (HC.6) of [flow-hardy.md](flow-hardy.md) apply to this half-space cone. For convenience, $D=\int wJ$ on the hemisphere. Differentiating $H_0$ gives $3H_0/r+2D+O(H_0)$ by integrating the tangential error $A\nu-\mu\nu$ by parts on the hemisphere. It has size $O(r)$ and bounded surface divergence. Integrating the divergence of $(\nabla w\cdot A\nabla w)T-2(T\cdot\nabla w)A\nabla w$ gives
$$
                 D'=2D/r+2\int_{K\cap\partial B_r}J^2/\mu+O(D).
$$
The flat wall term vanishes by tangency and the zero trace. These formulas use $T\cdot\nu=r$ and $DT=1_{\rm mat}+O(r)$. They hold for almost every radius with $H^2$ fields and Lipschitz coefficients by integration by parts, or by approximation in $H^2$ and the trace estimates on the flat face and almost every radial slice. All errors have uniform constants. Nontriviality on every open fluid set follows by interior analyticity, connectedness and the real incident component $\cos z$ at infinity. Thus $H_0,D>0$. By Cauchy–Schwarz the frequency $N=rD/H_0$ has $N'\ge-CN$.

To get a uniform starting bound use a fixed small half annulus in these charts. Its $L^2$ mass for $w$ is bounded below uniformly. Otherwise choose converging graphs, wall points and orthonormal frames by compactness. On a smaller interior ball of the limit annulus the charts converge and the fields converge to the physical limit by HR3, contradicting nontriviality. The chart convergence on such a ball follows directly from the local graph convergence and the mollifier formula. Consequently at some radius in this fixed annulus $H_0$ is bounded below. The energy at that radius is bounded above uniformly by HR3, so $N$ is bounded there and hence at every smaller radius. Integrating the identity for $H_0'$ gives $H_0(r)\ge c r^{C'}$. The uniform chart bounds and bounded $\tau$ give (HR.9) after changing the constants and exponent.

## HR5. Comparison on a thin patch and uniqueness in the closure

Write $(y,t)$ for a smooth local reference tube chart, with $y$ coordinates on $S_0$ and $t$ signed normal displacement. Constants below are uniform on a finite cover. Suppose near some $y_0$ the functions $h_1,h_2$ have
$$
          h_1(y_0)-h_2(y_0)=a>0,\qquad
                     |\nabla(h_1-h_2)(y_0)|\le C_0\sqrt a .        \tag{HR.10}
$$
The order can be reversed if needed. For small $a>0$, throughout the patch $|y-y_0|_\infty\le R=c_1\sqrt a$ one then has
$$
       a/2\le h_1-h_2\le 2a,\qquad |\nabla(h_1-h_2)|\le C_2\sqrt a
$$
by the $C^{1,1}$ bound and small fixed $c_1$. In the thin region $h_2(y)<t<h_1(y)$ over this patch the field $U_2$ has zero trace on the lower wall. Let
$$
             E_*=\sup_{|y-y_0|_\infty\le R}|U_2(y,h_1(y))|.
$$
On the central half patch in this region,
$$
                     |U_2|\le C(E_*+e^{-c_2/\sqrt a}).            \tag{HR.11}
$$
Here is a direct barrier. Put $f=t-h_2(y)$ and $B=\cos(f/(2a))\ge\cos 1$. Each of $B$ and
$$
            B\exp\!\left(\zeta(\pm(y_l-y_{0,l})-R)/a\right),
                       \qquad l=1,2 ,
$$
is a positive supersolution for $\Delta+1$, with value of the operator bounded above by $-c a^{-2}$ times the function, for small fixed $\zeta>0$ and small $a$. Indeed physical $|\nabla f|$ is bounded below by a positive constant, and the second derivatives of $f,y_l$ are bounded. The negative term $-|\nabla f|^2/(4a^2)$ after division dominates the terms of sizes $O((\zeta+\zeta^2)/a^2)$ and $O(1/a+1)$. This holds almost everywhere for the $C^{1,1}$ graphs as well. Use $C E_* B$ and a fixed large multiple of the four side terms to dominate both signs of each real component on the boundary by HR3. Comparison follows by testing the positive part of the difference. The zero-boundary Poincaré inequality in $t$ has constant $O(a)$, so the mass term is absorbed. This gives (HR.11).

The central half patch contains the fluid of $A_2$ in a ball of radius $c_3a$ about the lower point at $y_0$, by the Lipschitz bound and the gap. By (HR.9) it follows that
$$
                c_4 a^L\le E_*+e^{-c_2/\sqrt a}.
$$
For all sufficiently small $a$ this gives $a^L\le C E_*$.

We now prove uniqueness in the closure, including the possible $C^{1,1}$ limits. Suppose two graphs have true fields equal to $Z$ on $E$. Then the fields agree on the whole common outside fluid by analyticity. Indeed the outside of the union is the exterior of the larger graph $\max(h_1,h_2)$ in the reference tube and is connected by the same small Lipschitz displacement construction. On any patch with a gap as above $E_*=0$ by continuity on the outer wall. Consequently (HR.10) cannot occur for arbitrarily small $a>0$ with a fixed constant.

If the graphs differ, their difference vanishes on the nonempty open $M\Sigma$. By connectedness there is a boundary point of the interior of its zero set approached by nonzero values and with zero gradient. Near this point there are nonzero values tending to zero where (HR.10) holds after possible interchange. To see this start at any sequence approaching the point with $D=h_1-h_2\ne0$. Write $s=|\nabla D|$ there. If $s^2\le |D|$ there is nothing to show. Otherwise move a distance $s/(2K_1)$ along the unit gradient of $\operatorname{sgn}(D)D$ with the sign fixed at that starting point, where $K_1\ge1$ bounds the gradient Lipschitz constant. The signed value increases by at least $s^2/(4K_1)$ and the gradient at the new point has length at most $3s/2$. Since $s$ tends to zero, these new points converge to the same contact and give (HR.10) with a fixed constant. This contradicts the small-gap bound. Uniqueness follows.

It now follows from HR3 and $C^1$ compactness that $d\to0$ uniformly as $e\to0$ for pairs of graphs. Otherwise two subsequential limits would be distinct completions in the closure. The same argument gives the $C^1$ convergence and the no-completion lower bound asserted in HR1.

## HR6. Reaching the moving wall with a linear exponent

Take $e$ small, so that $d$ is small by HR5. For $d>0$ interchange labels to take a positive maximum $a=d$ of the difference at $y_0$. Then (HR.10) holds with zero gradient. For every point $P=(y,h_1(y))$ of the resulting outer patch there is a ball of **fixed** radius $D>0$ in the common exterior, tangent at $P$, centered at
$$
                           P+D n_1(P).
$$
Here $n_1$ points into the fluid of $A_1$. To verify this, use the two defining functions $f_i=t-h_i(y)$ in the smooth tube chart, positive in their fluids. Their physical gradients have uniform lower bounds and are uniformly Lipschitz. At $P$,
$$
 f_1(P)=0,\qquad f_2(P)\ge d/2,\qquad
                  |\nabla f_1(P)-\nabla f_2(P)|\le C\sqrt d .
$$
For a physical displacement $v$ into the ball one has $n_1(P)\cdot v>|v|^2/(2D)$. Taylor's lower estimate gives
$$
 \begin{split}
    f_1(P+v)&\ge (c/D-C)|v|^2,\\
    f_2(P+v)&\ge d/2+(c/D-C)|v|^2-C\sqrt d\,|v|.
 \end{split}
$$
These are positive by taking $D$ small in terms of the fixed bounds. Use a radius small enough to stay in the chart. The proof uses both the gap and the gradient bound on the whole patch, not smoothness of the maximum graph at a crossing.

The function $W=U_1-U_2$ is homogeneous Helmholtz on the common fluid. The harmonic lift $e^\tau W$ is small in $L^2$ on a fixed four-dimensional ball by (HR.8). At each tangent-ball center with extra coordinate zero the lift has $L^2$ norm bounded by $C e^\sigma$ on a ball of radius $D_1\in(0,D/2)$, with uniform $\sigma>0$. In this expression $e$ is the sum of the two errors from HR2. Indeed reach the center by a finite chain of overlapping interior balls starting at $B_*$. These chains can be taken with uniformly positive clearances and uniformly bounded lengths and number of balls. Otherwise select converging graphs and centers. The limiting center is at distance at least $D$ from the complement of the common fluid and the latter fluid is connected by the maximum graph description. A compact path to the limiting center has positive clearance and supplies a chain for the converging pairs as well. One can use the same path at $\tau=0$ in four dimensions. The three-ball inequality along such a chain follows from log convexity in log radius of the harmonic $L^2$ ball norm. The squared norm is a positive sum of powers by spherical harmonic expansion, giving this convexity by Hölder's inequality. Take each step within a fixed factor of the preceding small ball and interpolate to cover the next one using a fixed larger concentric ball inside the common fluid. The uniform larger-ball bound follows from HR3.

Now interpolate directly between radii $D_1$ and $D$ at that center, with intermediate radius $D-r/2$ and $0<r<D/4$. The exponent for the small norm is
$$
                \frac{\log(D/(D-r/2))}{\log(D/D_1)}
                                      \ge c r .
$$
One may take the outer radius by a limit from below. For every $r\le t\le D/2$ the four-dimensional ball of radius $r/2$ centered at $(P+t n_1(P),0)$ lies inside the intermediate ball. The harmonic mean value estimate therefore gives
$$
          |W(P+t n_1(P))|
                     \le C r^{-2}\exp(-c r|\log e|).              \tag{HR.12}
$$
The norm factor is the reciprocal square root of four-dimensional ball volume. All constants are uniform on the outer patch.

At $P$ itself, $|W(P)|=|U_2(P)|$. The $1/2$-Hölder bound of HR3 and the reading at $t=r$ give (HR.6) by the estimate $d^L\le C E_*$ of HR5. For (HR.7) use the readings at $t=r,2r,\ldots,mr$ on the same normal segment, taking $r_*$ small enough for the fixed collars and $mr<r_*$. The $m$th forward difference starting at zero has magnitude at most $r^m M_m$ by its iterated integral formula. The coefficients on the other $m$ readings have total absolute value at most $2^m$. This proves (HR.7). At $e=0$ the fields agree and $d=0$ by HR5.

## HR7. Summing every fixed derivative order

Under (HR.3) choose $\kappa<1$ strictly larger than the indicated liminf and positive. For arbitrarily large $l$,
$$
                      \|h_j\|_{C^l}\le C_l (1+j)^{\kappa l}.
$$
For each fixed $m\ge3$ interpolate this estimate with the fixed $C^2$ bound, taking $l$ sufficiently large relative to $m$. The exponent is at most $\kappa l(m-2)/(l-2)\le\kappa(m-1)$ for that choice. Here and below one can use the elementary integer derivative interpolation estimate on fixed smooth compact charts. In local coordinates a derivative of order $s$ between orders zero and $p$ is bounded by $C(\delta^{-s}\|f\|_\infty+\delta^{p-s}\|f\|_{C^p})$ by polynomial interpolation over a fixed scaled stencil of size $\delta$ and Taylor's formula. Optimize $\delta$ up to the fixed chart radius and apply to second derivatives for the first interpolation. Thus
$$
                  \|h_j\|_{C^m}\le C'_m(1+j)^{\kappa(m-1)}
                              \qquad (m\ge1).                    \tag{HR.13}
$$
On balls of radii comparable to $(1+j)^{-\kappa}$ the walls after rescaling have all fixed derivative orders bounded uniformly, by (HR.13) in the smooth reference charts. One can center these charts on the actual wall and subtract the constant displacement before scaling. The wave number in the new units is bounded, the boundary values are zero, and the field suprema are bounded by HR3. The ordinary smooth boundary estimates for the homogeneous equation in the scaled charts therefore give $C^m$ field bounds independent of $j$ there. They follow also by differentiating tangentially with nested cutoffs in the flattened equation, using the equation for the remaining normal derivatives and then Sobolev embedding. Use interior estimates where there is a full ball. Returning to original coordinates gives
$$
                 M_m\le C_m (1+j)^{\kappa m}
$$
for the pair of consecutive graphs $h_j,h_{j+1}$.

Choose $\kappa<\beta<1$ and use $r=(1+j)^{-\beta}$ in (HR.7). For each fixed $m$ this is permitted for all sufficiently large $j$. By (HR.2) the right side is at most
$$
           C_m\left((1+j)^{-m(\beta-\kappa)}
               +(1+j)^{2\beta}\exp(-c'(1+j)^{1-\beta})\right).
$$
Since $L$ is fixed and $m$ is arbitrary, the sup-norm increments decay faster than every fixed inverse power of $1+j$. Interpolate with (HR.13) at any higher fixed order to get (HR.4).

The summed increments converge in every $C^r$ on the same full reference wall. The limit is smooth and retains the identically fixed exposed arm and the smooth join. The closed low-order graph ball lies inside the legal regime, so the embedded connected boundaries, material connectivity, connected exteriors, single chamber partition and positive asymmetric volume survive. By HR3 the actual fields of the limit and $O$ agree on $E$. The reflected field is the actual total for the mirror because the same incident plane is invariant under the mirror, and $Z$ is mirror even by uniqueness. Hence the two complete complex far fields agree. This is a conditional consequence of (HR.1)–(HR.3), not an existence result. Without (HR.3) a paid sequence of low-order movements can still lose smoothness. In particular the high-frequency cost of a procedure that obtains the small actual losses cannot be dropped from the verification.


Use AGENTS.md to verify the above proof for the statement.