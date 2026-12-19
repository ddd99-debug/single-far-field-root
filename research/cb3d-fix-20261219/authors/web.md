# Additional real wall controls away from the sites

## Lemma. The housing separation can include finite spaces of web velocities

### Statement

Use the definitions and Lemmas 1–3 of the point-profile test. In the coordinates of the base housing, fix any countable set of smooth real functions with linearly independent finite subsets, for instance by taking a countable dense family of smooth compactly supported bumps and dropping dependencies. One may include a separate countable family for each finite union of coordinate disks. The basis functions on the current wall are transported as scalars, not as area densities. At any fixed finite array allow any one finite linear combination $v$ whose chosen basis supports avoid all sites. In (G) include
\[
 f=aU_K[p]+\mathcal P_K^+\sum z_j\delta_{s_j}+\mathcal P_K^+(v q_U),
 \qquad q_U=\partial_{\nu_K}U .
\]
Then on a residual set of the **same** analytic housing parameters the lower bound on each compact set of admissible data, with these fixed independent supports and positive distances, is
\[
       \|P_0 L f\|_2\ \ge\ \beta
       (a^2+|z|^2+|\mathbf v|^2)^{1/2},                       \tag{W}
\]
where $\mathbf v$ denotes the real basis coefficients. This is a uniform assertion over the specified compact set, with no restriction on the coefficients. This bound has no asserted uniformity when the number of basis elements grows.

### Proof

Only the infinite-rank assertion used in the housing slice argument needs strengthening. For $v=0$ it is the point-profile Lemma 3. Take $v\ne0$. Vary the housing by a speed $h$ supported off all the basis supports and off the sites. Continue to use the negative of the shape derivative, so $u=\mathcal P_K^+(q_U h)$. Near the support of $v$ neither the wall nor the transported basis functions change. The negative derivative of $q_U$ there is $\Lambda_K^+(q_U h)$. Therefore formula (S) has its field called $v$ there replaced in this notation by
\[
   \mathcal P_K^+(q_f h)+\mathcal P_K^+\left(v\Lambda_K^+(q_U h)\right).
\]
Here $q_f$ is the normal derivative of the new $f$ on the free patch, where $f=0$. The extra term follows by differentiating the Dirichlet data $v q_U$. It is essential even though the supports of $v$ and $h$ are disjoint.

Suppose the unprojected derivative has finite rank. Projection changes rank by at most one. For any real row $\ell$ killing the unprojected derivative let $\Phi(y)$ be its complex bilinear density for $L\mathcal P_K^+$, so the pairing for data $t$ equals $\Re\int\Phi t$. The other two terms from movement of the graph and $b$ in (S) similarly have a single complex density $\Psi$ acting on the inner datum producing $u$. Both densities are real analytic on the whole inner wall by Lemma 2. By bilinear symmetry of the outgoing DtN (Green's identity, with the radiation terms cancelling), annihilation gives off the sites and supports
\[
        \Re\{q_f\Phi+q_U[\Psi+\Lambda_K^+(v\Phi)]\}=0 .
\]
Fix a site with $c_j\ne0$. The term $\Lambda_K^+(v\Phi)$ is real analytic near this site by local analytic boundary regularity, since the datum is zero nearby. The conormals have the same leading singularities as in Lemma 3, with smooth remainders (the added datum is supported away). The parity argument there gives on a neighborhood of the site
\[
       \Re[c_j\Lambda_K^+(v\Phi)]=-\Re(z_j\Phi+c_j\Psi).
\]
In particular the right hand side extends real analytically over the entire housing wall.

The real solution $w=\Re\mathcal P_K^+(c_j v\Phi)$ has zero Dirichlet data in that neighborhood. Its normal derivative there is the last displayed real analytic function. Prescribe zero Dirichlet data and this analytic normal derivative on the **whole** analytic wall. The local analytic Cauchy theorem for the Helmholtz equation at a noncharacteristic analytic surface gives a single analytic collar solution: local analytic germs agree on overlaps by uniqueness of the Cauchy problem, and compactness gives a uniform smaller collar. Zero extension of the difference across the original patch and interior uniqueness imply agreement with $w$ on the connected exterior collar. Consequently $v\Re(c_j\Phi)=0$ on the whole wall. Since $v$ is real and nonzero on an open set, $\Re(c_j\Phi)=0$ globally by analyticity.

This holds for every annihilating row. Hence $h\mapsto L P^+(c_j h)$ on arbitrary real inner data has finite rank. Upon complexification it is a multiplication by $\Im(\mu c_j)$ plus a smoothing operator, composed on the right with $P^-$, by Lemma 1. The latter has dense range. A multiplication by a nonzero continuous function on a surface cannot be compact on $L^2$ (take an orthonormal sequence supported where its modulus is bounded below). Thus $\Im(\mu c_j)\equiv0$, contrary to the two independent values of the graph derivative $W$. This proves infinite rank.

Dependence on the transported functions and on their conormal factor on a separated support is continuously differentiable in any smooth finite-dimensional slice, by the same separated Green estimates as in Lemma 2. Analytic perturbations approximate the test speeds with all needed derivatives. The slice argument for (G) now includes the finitely many real coefficients on the unit sphere for $(a,z,\mathbf v)$ and the positive distances to the supports in the compact exhaustion. A countable intersection proves (W).

The same residual set can be chosen to give (G) and (W) after **any** additional finite spherical-polynomial wall displacement in the base normal coordinates, as long as the sum stays inside the allowed analytic ball. Indeed include its coefficients as further finite real parameters on compact exhaustions. At a given sum one still varies the base through all analytic directions, so the slicing proof uses more rows but is unchanged. This last statement concerns the housing geometry, distinct from the supported velocities in (W).
