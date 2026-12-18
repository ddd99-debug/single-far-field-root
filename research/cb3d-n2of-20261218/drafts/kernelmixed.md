
# Lemma 6. What the mixed ordered entries detect in the rank-one case

## statement

Take an axial shell with a real basis $(v,w_1)$ at $k^2$ with $g_v=0$ and $g=g_{w_1}\ne0$ as functions, using the far transforms just defined. Suppose on the shell
\[
 v=a\cos(kz)+b\sin(kz)+\mathcal J h
\]
with real constants and smooth reflection-conjugate h. This representation is an extra premise here. Set $E=\partial_z/k$, $w=1-\mu^2$, $T=1+E^2$, $A_0=-\sum_{a<b}(x_a\partial_b-x_b\partial_a)^2$ and $L=-\partial_\mu(w\partial_\mu)$. For a real polynomial R use
\[
 D_R=-A_0 T R(E)/4,\qquad
 M_R(i,j)=\frac1{4\pi}\int_{\partial B}\partial_{\nu_B}v_i D_R v_j\,dS,\qquad
 N_R(i,j)=-\tfrac14\int_{-1}^1 w\overline{L g_i}g_j R(i\mu)\,d\mu ,
\]
where $(v_1,v_2)=(v,w_1)$, and the i in $R(i\mu)$ is the imaginary unit. The following are equivalent.
* For every R with $R(i)=0$ and $N_R=0$ the two mixed entries $M_R(1,2),M_R(2,1)$ vanish.
* $h$ is a real multiple of g.

This does not test the remaining diagonal entry.

## proof

For real solutions write $[u,z]=(4\pi)^{-1}\int(u\partial_\nu z-z\partial_\nu u)$ using an interior surface parallel and close to B, oriented outward. The integral agrees with that on B by Green's formula. Transferring a rigid-motion generator from one slot to the other negates it: simultaneously applying the small rigid motion to both arguments gives the flux through the moved surface, unchanged by the divergence identity in a shell collar. Differentiate at zero. Thus the formal transpose reverses products and negates generators. It follows that
\[
 M[D]_{ij}=-[v_i,Dv_j]=-M[D^t]_{ji},\qquad D_R^t=-R(-E)T A_0/4.
\]
On the averaged plane $K_\mu$, $E$ acts by $i\mu$ and $A_0 K_\mu=L_\mu K_\mu$ by rotation invariance of the plane kernel under simultaneous rotation of x and direction, followed by azimuthal averaging. Both $D_R$ and $D_R^t$ kill the endpoint planes when $R(i)=0$. For the transpose, evaluate $L_\mu(wR(-i\mu)K_\mu)$ at the endpoints after taking the outer x derivatives, using the double zero of $wR(-i\mu)$ there. In the regular density part use self-adjointness of L under cosine integration with the endpoint weight vanishing. Also $(4\pi)^{-1}\int_{\partial B}\partial_\nu w_1 K_\mu\,dS=-\bar g(\mu)$. These give
\[
 M_R(2,1)=-\tfrac{k}{8}\int w\overline{Lg}\,h R(i\mu)\,d\mu,\qquad
 M_R(1,2)=\tfrac{k}{8}\int w\bar g\,(Lh) R(-i\mu)\,d\mu.
\]
If $h=\gamma g$ with real $\gamma$, these are opposite multiples of the sole possibly nonzero N entry (the second integral uses conjugation, and that N entry is real).

Conversely restrict to $R(X)=(1+X^2)S(X)$ for real polynomials S. If $Lg\not\equiv0$, vanishing of $M_R(2,1)$ on the kernel of the real scalar $N_R(2,2)$ implies that the former functional is a real multiple of the latter. Thus for some real $\gamma$
\[
 \int w^2\overline{Lg}\,(h-\gamma g) S(i\mu)\,d\mu=0
\]
for all S. Testing monomials and dividing by powers of i gives zero density by polynomial approximation. The function g is analytic in cosine through the poles by its compact plane integral and axial symmetry, so the isolated zeros of $Lg$ cause no loss by continuity. If $Lg\equiv0$, smoothness implies g is constant and nonzero. Then N is zero and $M_R(1,2)=0$ forces $Lh=0$ by the same polynomial argument. Both constants are real by reflection. This proves the equivalence.

# Theorem. An exact ordered exclusion even with the prescribed atoms and optical balance

## statement
For every $k>0$ and unit direction d, the exact smooth rank-one doublets constructed in the preceding optically calibrated theorem, with distinct midpoints of the materials' axial intervals and no common horizontal reflection, fail the ordered kernel inclusion (K). There is a finite real polynomial R with $R(i)=0$, $N_R=0$ and a nonzero mixed entry of $M_R$. This excludes the physical match even though the trial angular function supplied by the entire mode after normalization passes the reflected-phase and optical tests and the entire field contains the required two axial atoms in its real projection. No realization of the trial far field by a shell pressure is asserted. These examples have exactly one lower axial eigenvalue. This is a class exclusion only.

## proof

In the chosen basis on these shells h is not proportional to g by the exterior point singularity argument above. The contrapositive of Lemma 6 produces R. The change of real basis acts by simultaneous congruence on M and N. To see directly why this rules out the match, the two true components would form a real basis and their combination with coefficients c would have outgoing amplitude $g_{\rm col}^t c$ for $g_{\rm col}=(0,g)^t$. The field $D_R U_A$ is outgoing, because T kills the incident wave before the rotations. Its amplitude is $-L(wR(i\mu)g_{\rm col}^tc)/4$, zero at both poles by the double zero. Consequently the brackets of $U_A$ and $\bar U_A$ against $D_R U_A$ at infinity are respectively zero and $ik c^* N_R c=0$. Indeed an outgoing pair has zero bracket, conjugating the first wave gives $ik$ times the Hermitian cosine integral from radial differentiation, and the two incident pairings are minus the backward and forward amplitudes by the plane-wave Green formula. These evaluations use the differentiable far expansion from a fixed enclosing sphere and integration by parts in cosine. On B these same brackets are $-c^t M_R c$ and $-c^* M_R c$. Since $c,\bar c$ are independent and M real, this forces $M_R=0$, a contradiction. Neither the existence of the doublet nor optical balance alone supplies the mixed entries.
