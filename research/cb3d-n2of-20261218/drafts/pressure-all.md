
# Lemma L3. Two fixed rotation tests near a match, including a rank drop

## statement
Use the hypotheses of L1 and L2, without any independence assumption on the far patterns. Keep B fixed and use a smooth real frame $\Phi=(\phi_1,\phi_2)$ of the tuned shell eigenspaces agreeing with $(\Re u,\Im u)$ at the base pair. Denote the tuned parameters by t and the base point by zero. On the fixed wall B put
\[
 g_i(\mu)=-\frac1{4\pi}\int_{\partial B} e^{-ik\omega\cdot x}
                 \partial_{\nu_B}\phi_i\,dS,\qquad w=1-\mu^2,\qquad
 L=-\partial_\mu(w\partial_\mu).
\]
For a real polynomial R in one variable define
\[
 \begin{split}
 D_R&=-A_0 T R(E)/4,\qquad
 \widehat D_R h=-L[wR(i\mu)h]/4,\qquad
 A_0=-\sum_{a<b}(x_a\partial_b-x_b\partial_a)^2,\\
 (M_R)_{ij}&=\frac1{4\pi}\int_{\partial B}
            (\partial_{\nu_B}\phi_i) D_R\phi_j\,dS,\qquad
 (N_R)_{ij}=\int_{-1}^1\overline{g_i}\widehat D_R g_j\,d\mu .
 \end{split}
\]
There are two fixed finite real polynomials $R_0,R_1$ and a fixed column j, chosen at zero. For t close to zero consider the two complex scalar equations on c, one for each R in this pair,
\[
 c^t M_R e_j-R(-i)g_j(-1)
 -ik(c^tN_R\bar c)(0,1)[c\ \bar c]^{-1}e_j=0 .                       \tag{L6}
\]
Here the superscript t means transpose. These equations define a unique smooth branch $c=c(t)$ near $c(0)=(1,i)^t$, and every sufficiently close physical match in the tuned family has precisely these coefficients. One uses complete angular integrals in $N_R$ but only fixed finite differential orders. The ranks of the angular moment maps need not be locally constant.

## proof
The entries depend smoothly on the tuned family. For the wall jets one can apply fixed Dirichlet boundary estimates on nested collars of B to the smooth parameter dependence in $L^2$ of the eigenfunctions there. The differences and their parameter derivatives satisfy the same constant-coefficient equation with zero trace on B, so the estimates give smooth dependence to every fixed order on the smaller collar. Differentiation of the complete wall integral gives smooth angular dependence also at the poles by axial evenness. The entries of $M_R$ are real. The identity $g_i(-\mu)=\overline{g_i(\mu)}$ follows by reality and a half-turn in azimuth. Reflection with conjugation is preserved by $\widehat D_R$, so $N_R$ is real as well, with no symmetry required.

At any physical match $u_t=\Phi c$ in the shell. As in L1, using the outer total on B and its exterior gives the physical amplitude $f=g^t c$. The operator $D_R$ kills the plane since $TR(E)p=0$, and acts on outgoing amplitudes by $\widehat D_R$ with the indicated order of factors. Since $w(\pm1)=0$ and $w'(\pm1)=\mp 2$, one has $\widehat D_R h(\pm1)=R(\pm i)h(\pm1)$. For an axial outgoing field V of amplitude a the pairings with the planes are
\[
 B(p,V)=-a(-1),\qquad B(\bar p,V)=-a(1).
\]
Indeed on a large sphere of radius r the first pairing equals
$\frac12\int_{-1}^1 e^{ikr(1+\mu)}\{ikr(1-\mu)a(\mu)+O(1)\}\,d\mu$ with differentiably bounded remainder by the compact layer expansion for the fields in use. Integration by parts leaves the lower endpoint term, while changing $\mu$ to $-\mu$ gives the second formula. The outgoing-outgoing bilinear pairing vanishes, and pairing a conjugated outgoing field of original amplitude f with V gives $ik\int\bar f a$ by the radial Wronskian. On the wall the zero trace of $u_t$ gives $B(u_t,D_Ru_t)=-c^tM_R c$ and $B(\overline{u_t},D_Ru_t)=-c^*M_R c$. Thus
\[
 c^t M_R c=R(-i)g(-1)^tc,\qquad
 c^* M_R c=R(i)g(1)^t c-ik c^*N_R c .                              \tag{L7}
\]
Conjugate the second relation. Since $M_R,N_R$ are real, the row $c^t M_R-R(-i)g(-1)^t$ applied to the two columns $c,\bar c$ gives $0,ik c^tN_R\bar c$, respectively. Hence (L6) holds whenever those columns are independent. This follows at a physical match by the nondecaying plane as in the preceding theorem.

At zero the map $R\mapsto(N_R,\Re R(i),\Im R(i))$ has image a real linear subspace of dimension at most six, hence closed. Integrating twice by parts gives
\[
 (N_R)_{ij}=-\tfrac14\int_{-1}^1 w\,\overline{Lg_i}\,g_j R(i\mu)\,d\mu
\]
since w vanishes at the endpoints and derivatives are bounded. For $R=X^{4m}$ and $X^{4m+1}$ dominated convergence gives limiting matrices zero and the evaluations at i are respectively 1 and i. Closedness yields actual finite polynomials $R_0,R_1$ attaining these two triples with zero matrix at the base. They are kept fixed for all t. At least one $g_j(-1)$ at zero is nonzero. Otherwise both $g_i(1)$ vanish and $f(1)=0$, contradicting $2\Im f(1)=k\int|f|^2>0$. The latter identity follows from $B(\bar u,u)=0$ by the same plane and outgoing pairings, the plane-plane term being zero by regularity in the ball, and nonvanishing by L1.

At zero set $v=M_{R_0}e_j$, $s=M_{R_1}e_j$. By (L6), $c(0)^t[v\ s]=g_j(-1)(1,-i)$. Thus v,s are real independent, since a real linear relation would annihilate this last complex row. The real differential in the two complex entries of c of the two left sides of (L6) at zero is $\delta c\mapsto\delta c^t[v\ s]$, invertible because both $N_R$ vanish there. The real implicit function theorem proves the local branch assertion.

To see that physical coefficients cannot escape this neighborhood, put $b_i(t)=\partial_{\nu_B}\phi_i(t)$ and let $q_B$ be the physical pressure for the fixed outer body and fixed unit plane. Every matched pair has $\sum_i b_i(t)c_i=q_B$ by exterior uniqueness and continuation across B. The real Gram matrix of the $b_i$ in $L^2(\partial B)$ is invertible at zero by Cauchy uniqueness and stays so by continuity. Pairing against the two $b_i(t)$ therefore forces physical coefficients to converge to $c(0)$ along any sequence of matches tending to zero. The Gram formula is used to justify localization. The branch tested in (L6) uses the shell integrals alone.

# Theorem. Local finite ordered tests at arbitrary pressure rank

## statement
Suppose a physical match of smooth strictly nested coaxial sound-soft materials at fixed k for the sole unit plane $e^{ikz}$ satisfies the one-lower-value doublet and pressure hypotheses of L1 and L2. No independence of $g_1,g_2$ is required. For any positive integer N and any open inner meridian patch away from the poles there are $N+3$ smooth axial normal velocities supported in that patch, keeping B fixed, with the following property. On their normal graph family the exact prescribed doublet with one lower axial eigenvalue is locally a smooth N-dimensional locus. There, two fixed finite rotation tests (L6) select a smooth complex column $c(t)$ near the physical one, and N real components of finitely many equations
\[
                       c(t)^t H_S(t)c(t)=0                            \tag{L8}
\]
have independent differentials at the base pair. Every nearby physical match satisfies all these tests. Their common zero on the tuned family is locally isolated. After enlargement by any finite number of independent smooth velocities in the patch, their common zeros in the tuned family are locally contained in a smooth submanifold of codimension N. Under independence of the far patterns the preceding theorem also gives the version using only proportionality of ordered matrices. Neither local assertion decides whether the assumed base match can exist.

## proof
Use the same three correcting velocities as in L2. Choose S with $H_S(0)=0$. At a physical match $H_S$ is a real combination of the matrices $2H(Y,E^{2j+1}Y)$ from the preceding theorem, and both operators of each pair kill the plane. The outgoing bilinear pairing therefore gives (L8) for the true coefficient column, which is the local branch by L3. At the base pair the derivative of (L8) receives no terms from the derivative of c because $H_S(0)=0$. The derivative is precisely (L4). Choose N independent real components and N velocities in (L3) by L2. The implicit function theorem first tunes the three spectral entries. The inverse function theorem then isolates the common zero of these N real components. In any finite enlargement the same directions establish surjectivity, hence codimension N by the implicit function theorem. All polynomials, velocities and the initial frame can be fixed at the base point. The local conclusion admits arbitrary folds outside or inside the patch.
