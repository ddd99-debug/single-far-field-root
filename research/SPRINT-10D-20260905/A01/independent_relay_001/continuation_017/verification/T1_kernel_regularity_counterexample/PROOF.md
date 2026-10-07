# Full explicit physical counterexample to distributional kernel regularity

AUTHOR_CANDIDATE / NOT_FRESH_VERIFIED. This proof addresses T1 only; its incidence is not delta_d.

## 1. Exact finite incident measure

Set M=N=2048. For 0<=i<M and 0<=j<N put

    theta_i=(i+1/2)pi/M, phi_j=2pi(j+1/2)/N,
    omega_ij=(sin(theta_i)cos(phi_j),sin(theta_i)sin(phi_j),cos(theta_i)),
    w_ij=[cos(i pi/M)-cos((i+1)pi/M)]/(2N),
    g=sum_(i,j) w_ij delta_(omega_ij).

All weights are strictly positive, all M N directions are distinct, and telescoping gives sum w_ij=1. The map (i,j)->(M-1-i,j+N/2 mod N) sends omega to -omega and preserves its weight. Thus

    V(y)=sum w_ij exp(i y dot omega_ij)=sum w_ij cos(y dot omega_ij)

is real valued for real y, is real analytic, satisfies (Delta+1)V=0, and V(0)=1. The physical incident wave is v_g(x)=V(kx). No outgoing contribution has yet been added.

These formulas specify finitely many exact real constants, not floating-point approximations. Evaluating or publishing a table of all directions is unnecessary.

## 2. Uniform C1 error, from an explicit sphere partition

Partition the sphere into cells theta in [i pi/M,(i+1)pi/M], phi in [2pi j/N,2pi(j+1)/N]. The normalized surface measure of each cell is exactly w_ij. The coordinate map omega(theta,phi) has derivatives of lengths 1 and sin(theta)<=1. Hence every point of the cell obeys

    |omega-omega_ij| <= delta := pi/(2M)+pi/N =3pi/4096.

This remains true at the poles; the polar coordinate seams are measure zero and the Lipschitz path estimate is valid on the closed parameter rectangles.

The normalized continuous average is

    W(y)=(1/(4pi)) integral_S2 exp(i y dot omega) dS(omega)
        =sin(|y|)/|y|=:j0(|y|),

with value 1 at zero. To see the equality, rotate y to the north axis and integrate (1/2) integral_-1^1 exp(i|y|t)dt. For real y and unit omega,eta,

    |exp(i y dot omega)-exp(i y dot eta)| <= |y| |omega-eta|,
    |i omega exp(i y dot omega)-i eta exp(i y dot eta)|
        <= (1+|y|)|omega-eta|.

Integrating these differences on every cell, then summing positive weights, proves on |y|<=7

    |V-W| <=7 delta,
    |grad V-grad W| <=8 delta <1/50.                 (1)

The last strict inequality is exact: pi<22/7 gives 8delta<528/28672<1/50. In particular the C0 error is also less than 1/50. Differentiation under the continuous integral is justified on compact sets by the bounded smooth integrand.

## 3. Two monotone zero bands

Let I1=[pi-1/4,pi+1/4] and I2=[2pi-1/4,2pi+1/4]. Both lie inside (0,7). At their four endpoints,

    |j0(r)|=sin(1/4)/r > (95/384)/7 >1/32,          (2)

using sin(1/4)>=1/4-(1/4)^3/6=95/384. On I1 the endpoint signs are positive then negative; on I2 they are negative then positive.

Also j0'(r)=(r cos r-sin r)/r^2. If r=pi+t with |t|<=1/4, then cos r=-cos t, sin r=-sin t. The inequalities pi>3, cos t>=31/32 and |sin t|<=1/4 imply

    -j0'(r) >=[(11/4)(31/32)-1/4]/(7/2)^2
               =309/1568 >1/10.                    (3)

Here r>11/4 and r<7/2, so the displayed nonstrict lower bound is conservative. If r=2pi+t, the analogous estimate is

    j0'(r) >=[(23/4)(31/32)-1/4]/7^2
               =681/6272 >1/10.                    (4)

For every theta in S2, equations (1)--(4) show that r->V(r theta) has the same endpoint signs on each band, and its radial derivative is respectively less than -2/25 and greater than 2/25 throughout that band. In particular neither band contains a radial critical point.

The intermediate value theorem and strict monotonicity give a unique r_a(theta) in the interior of Ia for a=1,2, with

    V(r_a(theta)theta)=0.

The implicit function theorem in every spherical coordinate chart makes r_a real analytic. Uniqueness glues these functions on chart overlaps, including charts around the poles. There is no global smoothness assumption hidden in this construction. The positive uniform radial derivative bound also proves that each graph is a regular component of the real zero set of V.

## 4. Complete obstacle boundaries and radiation

Define, for a=1,2,

    D_a={0} union {x!=0: k|x|<r_a(x/|x|)}.

Since r_a is continuous and strictly positive on the compact sphere, this is a bounded open star-shaped set containing a ball about zero. Its entire boundary is exactly

    Gamma_a={k^-1 r_a(theta)theta:theta in S2}.

This radial graph is embedded and real analytic: the derivative of the radial projection is inverse to that of its graph map in tangential directions, and its radial defining derivative is nonzero. In particular the full boundary is C-infinity. Every point outside the closure can be joined along its outward ray to a sufficiently large sphere; that sphere is connected. Thus each exterior is connected. The two bands are disjoint and ordered, so closure(D1) is contained in D2 and the obstacles are different.

The field v_g=V(kx) solves (Delta+k^2)v_g=0 throughout R3 and vanishes on ALL of Gamma_a. Choose

    u_a=v_g, u_a^s=0 in R3\closure(D_a).

These satisfy the complete exterior Helmholtz, Dirichlet and Sommerfeld conditions. Exterior Dirichlet uniqueness identifies them as the physical scattering solutions for that incidence. Their scattered fields and their full complex far fields are identically zero, with no numerical tolerance or neglected term.

The distribution g is a nonzero positive finite atomic probability measure. If it were represented by an L2(S2) function it would be absolutely continuous with respect to surface measure, whereas it assigns positive mass to each singleton omega_ij. Hence it is not L2 and is not smooth. This proves T1, including physical realization.

## 5. Scope and hostile checks

The example uses a real standing incidence made from many directions. It cannot be renamed exp(ikx dot d); these two incidences have different Fourier distributions, and V is real and has compact zero walls while a single plane wave is nowhere zero. The zero scattered fields therefore do not give an original-problem counterpair.

The interiors need not be nodal domains, and no condition on the total field INSIDE an impenetrable obstacle is required. The second obstacle legitimately contains the first zero wall in its interior. The full outer boundary is still zero. The admitted obstacle class contains these connected star-shaped examples, so they already disprove the universal stronger regularity statement without imposing those restrictions on the original target.

For completeness, angular-distribution representation is injective: the Fourier transform of v_g as a tempered distribution is a nonzero fixed normalization times the pushforward of g onto the sphere {|xi|=k}. Thus the same entire field cannot secretly have an L2 angular density. This observation is not needed for the atom-versus-surface-measure argument but rules out a representational ambiguity.

All constants in this proof are analytic inequalities. No giant certificate, sampled zero search, assumed obstacle realization or old verifier label is a premise.
