# Two moving characteristic roots cannot terminate together at a positive harmonic-measure singularity

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0\), a unit vector \(d\) and an axial body of revolution about a line parallel to \(d\), of either allowed profile topology. Work in signed meridian coordinates, \(r\) the signed radius, \(z\) the axial coordinate along \(d\), \(\alpha=r+iz,\ \beta=r-iz\), independently complexified. Consider the analytic germ
\[
             \psi=\sqrt r\,(U,\overline U)^{\mathsf T}
\]
from any positive-radius real fluid neighborhood, with actual total \(U=U_H\). Its two entries are continued together. Use a simply connected bounded smooth tube \(T\) in the \(\beta\)-plane and a bounded open \(A\) in the \(\alpha\)-plane with
\[
                \inf_{\alpha\in A,\ \beta\in T}|\alpha+\beta|>0.
\]
We allow an analytic correction \(H_0(\alpha,\beta)\), a two-vector on a neighborhood of \(\overline A\) times a neighborhood of the possible **second** root values. It is assumed to satisfy the same meridian equation below. It can be zero, and the resulting fields \(\psi-H_0\) near the second root are assumed to be a nonzero constant times a continuation of the same initial physical pair (a possibly different continuation). For the two sign choices of the connected signed section the correction can for example be twice the plane plus entire sine part multiplied by \(\sqrt r\). Only local single-valuedness of the correction near the possible terminal values is needed if fixed branches there are used throughout.

Suppose there is a continued profile \(\psi(\alpha,\cdot)\) on \(T\) with two roots
\[
                       \psi(\alpha,B)=0,\qquad
           \psi(\alpha,D)-H_0(\alpha,D)=0 .                         \tag{1}
\]
Each root is a locally holomorphic function of \(\alpha\) at the starting germ, neither is constant and \(B,D\) are not identically equal. These are joint zeros of both entries. We consider any simultaneous analytic continuation of this starting configuration on a parameter disk \(\mathbb D\) with holomorphic nonconstant first coordinate \(a:\mathbb D\to A\), profile \(Y(\zeta,b)\) holomorphic on \(\mathbb D\times T\) and holomorphic roots \(B(\zeta),D(\zeta)\) in a fixed compact subset of \(T\), in the correction chart for \(D\). Thus \(Y=\psi(a,\cdot)\) in the initial chart, with the same relations (1) after continuation. Critical points of the parameter map are permitted. No bound on the profile, wall pressures, root speeds or length of the continuation paths is assumed.

Run planar Brownian motion in the disk from an interior point to first exit. Almost surely the first coordinate and both roots have limits, and the continued pair and **both roots admit ordinary joint holomorphic continuation in the first coordinate through its limiting value** on that arrival. More precisely there are profile germs holomorphic on a neighborhood of the limiting first coordinate times \(T\) locally in the second variable, and root germs there, whose pullbacks agree with the incoming germs on a tail of the path. One common first-coordinate neighborhood can be used for any fixed relatively compact subtube containing the root ranges. The two limiting values are distinct almost surely. In particular when \(a\) conformally parametrizes a plane domain, a nonextendible boundary for the corresponding profile cannot have positive harmonic measure under these hypotheses. This result applies also to branch pairs over a common parameter surface after passage to its disk cover.

This statement is local to the physical continuation space. It gives no assumption-free bound for two roots on the way to a singularity and does not by itself exclude a second real wall.

## Proof

### 1. The hidden velocities

The cylindrical equation gives
\[
 \psi_{\alpha\beta}=V(\alpha,\beta)\psi,\qquad
 V(\alpha,\beta)=-\tfrac14(k^2+(\alpha+\beta)^{-2}).
\]
Thus \(\partial_\zeta Y_b=a' V(a,b)Y\), an identity continuing at critical points of \(a\). In a regular chart use a dot for differentiation with respect to \(a\). Set
\[
 \begin{split}
 P&=Y_b(B),\qquad Q=(Y-H_0)_b(D),\\
 L&=\int_B^D V(a,b)Y(b)\,db-H_{0,\alpha}(a,D).
 \end{split}
\]
All path integrals are primitives on the simply connected tube. The identities at the two roots imply
\[
      \dot Y(b)=-P\dot B+\int_B^b V(a,c)Y(c)\,dc,\qquad
                    P\dot B-Q\dot D=L.                              \tag{2}
\]
Also
\[
                 \dot P=Y_{bb}(B)\dot B,\qquad
              \dot Q=(Y-H_0)_{bb}(D)\dot D.                          \tag{3}
\]
The second identity uses \(H_{0,\alpha\beta}=VH_0\).

The projective directions of \(P,Q\) both vary. Indeed if one vector were identically zero, or lay in a fixed complex line, some nonzero constant scalar combination of the corresponding two fields would have zero value and zero \(b\) derivative along a graph with nonconstant root. Away from the isolated zeros of its slope this is a noncharacteristic analytic Cauchy curve. Cauchy uniqueness follows also by Taylor recursion in the transverse variable \(b-B(a)\) or \(b-D(a)\), whose second derivative has nonzero coefficient there. Hence the scalar combination vanishes identically. Continue back to the true germ and then to the real end. The planes \(e^{ikz},e^{-ikz}\) with decaying corrections are linearly independent, a contradiction. It follows, using (3), that \(\det(P,Y_{bb}(B))\) and \(\det(Q,(Y-H_0)_{bb}(D))\) are not identically zero.

We now show that, except for zeros of **finitely many nonidentically zero holomorphic scalar functions of \(a,B,D,Y\)**, the actual continuations obey a holomorphic ordinary differential equation with independent variable \(a\) in the space of whole profiles and root positions. At this stage neither root is given from a reflected parameter. All the choices of identically vanishing expressions below refer to identities on the connected parameter disk.

* If \(\det(P,Q)\not\equiv0\), use the last equation of (2) for both velocities.
* Otherwise choose a common affine projective coordinate \(\pi\) where the relevant denominator entries are not identically zero. Put
\[
                 R_1=d\pi_P(Y_{bb}(B)),\qquad
                 R_2=d\pi_Q((Y-H_0)_{bb}(D)).
\]
Here \(d\pi_P\) is the differential of the component ratio at \(P\). Both functions are meromorphic and not identically zero. Equality of the projective directions and (3) give \(\dot D=(R_1/R_2)\dot B\). If the vector \(P-Q R_1/R_2\) does not vanish identically, take one nonidentically zero coordinate to solve (2).
* In the remaining case \(L\equiv0\). Differentiate \(L\), substitute (2) and cancel the endpoint at \(D\) using the mixed equation for \(H_0\). This gives
\[
 \begin{split}
          P\dot B\,J&=N,\\
  J&=\int_B^D V(a,b)\,db
       =-\frac{D-B}4\left(k^2+\frac1{(a+B)(a+D)}\right),\\
  N&=\int_B^D\left(V_\alpha(a,b)Y(b)
             +V(a,b)\int_B^b V(a,c)Y(c)\,dc\right)db
                   -H_{0,\alpha\alpha}(a,D).
 \end{split}
\]
If \(J\not\equiv0\), solve for \(\dot B\) using one component and recover \(\dot D\) by the same ratio.
* If \(J\equiv0\), then \(D=-a-1/[k^2(a+B)]\), since \(B\not\equiv D\). Consequently
\[
        \left(\frac{R_1}{R_2}-\frac1{k^2(a+B)^2}\right)\dot B
                     =\frac1{k^2(a+B)^2}-1 .
\]
If the coefficient is not identically zero this suffices. Otherwise the right side is identically zero, forcing \(a+B\) constant, and we use \(\dot B=-1\) and the formula for \(\dot D\).

All divisions have denominators chosen nonidentically zero, after clearing earlier denominators. This procedure uses only evaluation of two profile derivatives at most, primitives, and fixed holomorphic functions. The actual equations in the parameter are the resulting right-hand sides times \(a'\), continuing by the identity theorem wherever these divisions are permitted.

### 2. Bounding a whole profile on a Brownian path without estimates for the root speeds

An obstruction to applying the preceding system is that its denominators and the profile have no a priori boundary estimates. We first eliminate the root velocities entirely from an auxiliary evolution. Choose a relatively compact simply connected smooth subtube \(T_1\) containing the two root ranges and their compact margins, and \(b_0\in T_1\). Such an exhaustion is obtained by smaller concentric disks in a Riemann map of \(T\); each of their closed images is a smooth disk. In the complex Hilbert space \(\mathcal H=L^2_{\rm hol}(T_1;\mathbb C^2)\) of square integrable holomorphic vectors, let
\[
                 X(b)=Y(b)-Y(b_0),\qquad Y(b)=X(b)-X(B).
\]
The second equality uses the first zero. Then
\[
            \partial_\zeta X=a'(\zeta)\,\mathcal L(a,B)X,\qquad
 \mathcal L(a,B)X(b)=\int_{b_0}^{b}V(a,c)(X(c)-X(B))\,dc .             \tag{4}
\]
The operator norm is uniformly bounded. Interior evaluations and jets on compact subsets are bounded by Cauchy estimates. Multiplication by the kernel here is bounded, and the primitive is bounded in the disk Bergman norm by integration of the power series and orthogonality of monomials, with the base point changed by a bounded evaluation. Transfer by the conformal chart, whose derivative and inverse derivative are bounded on this smaller closed disk. The same estimates show that (2) with the chosen velocities is holomorphic and locally Lipschitz in the Banach variables \((B,D,Y)\) in \(\mathbb C^2\times\mathcal H\) away from its denominators and with roots interior, using holomorphic interior evaluations on a slightly larger compact set for the local derivatives.

Let \(\zeta_t\) be planar Brownian motion on the disk stopped at exit time \(\tau\). For any nonconstant holomorphic scalar function its image is Brownian motion up to change of clock \(\int|f'|^2 dt\), by the harmonic components and equal quadratic variations with zero cross variation. This is the planar Brownian conformal invariance theorem, including isolated critical points. In particular bounded holomorphic functions have finite clocks and finite limits almost surely, either by boundedness and the Brownian martingale characterization or by the square increment identity up to compact stopping times. A nonidentically zero holomorphic function with finite limit almost surely cannot have limit zero with positive probability: infinite Brownian clock would preclude a finite limit, and a planar Brownian path does not hit any fixed point at positive finite clock. This also handles a starting zero by nonconstancy and strict clock increase. The limit claims therefore hold for \(a,B,D\), and the last observation applies to \(B-D\).

For completeness the Hilbert-space profile has a finite strong limit almost surely as well. Along the path Itô's formula and (4) give
\[
                 dX=\mathcal L(a,B)X\,da
\]
as a continuous local martingale equation, with \(da=a'(\zeta_t)d\zeta_t\). This follows coordinatewise in a countable orthonormal basis on compact subdisks, with the squared norms summable by local holomorphic bounds. Stop first on compact subdisks, at \(\|X\|\ge M\), and when the clock \(u(t)=\int_0^t|a'|^2 ds\) reaches \(N\). For \(C\) an upper bound for the operator norm, \(e^{-2C^2u}\|X\|^2\) is then a nonnegative supermartingale: the positive drift before discounting is \(2\|\mathcal L X\|^2du\). One may apply the squared norm identity to finite projections and pass to the limit by bounded convergence of the drift integrals and the martingale isometry. The probability of reaching \(M\) before that clock bound and exit is at most \(e^{2C^2N}\|X(0)\|^2/M^2\), writing \(X(0)\) for the initial profile. Let the compact stops increase to exit. Since \(u(\tau)<\infty\) almost surely, \(\sup_{t<\tau}\|X\|<\infty\) almost surely. For fixed \(M,N\) the stopped stochastic integral has finite expected squared norm controlled by \(2C^2M^2N\), hence a strong limit by square-integrable Hilbert martingale convergence, or directly by the isometry and the maximal inequality on tails. Taking the countable union of the localized events proves the claim. Thus \(Y=X-X(B)\) also converges strongly.

### 3. Removing the endpoint

Every holomorphic denominator selected in Section 1 after clearing has a finite path limit by the preceding norm convergence and the compact root margins. None can tend to zero on a set of positive probability by the scalar observation. Almost surely the limiting state is therefore regular for the selected differential equation. Holomorphic local existence by integral contraction gives solutions near that state, including a uniform neighborhood of starting values at a nearby fixed first coordinate. These solutions give a local holomorphic flow with a holomorphic inverse by integrating back. In that chart the initial value at the limiting first coordinate is a holomorphic first integral of the graph equation, and the map from coordinates to this first integral together with the first coordinate is locally invertible.

On a tail of the Brownian path all states stay in this chart. The pullback of the first integral is locally constant on the corresponding open part of the parameter disk, by the differential equation with the factor \(a'\). Its value along the tail must be constant by connectedness and equal to the limiting initial state. This proves actual continuation, without integrating a length bound along the random path. The analytic Hilbert profile gives a jointly holomorphic representative by interior evaluation. Exhaustion by countably many subtubes gives consistency by uniqueness on overlaps with the incoming germs. This proves the statement.

The argument does not identify the two roots at a singularity by taking a limit of arbitrary single-root local graphs. It needs the simultaneous analytic branches in the statement. A breakdown of that hypothesis, for instance by a root leaving the available second-coordinate domain, remains a possible obstruction for the original inverse problem.

