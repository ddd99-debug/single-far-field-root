# Exact simultaneous response of the ordinary full pressure loss, the four-power loss and the entire doublet

## EQ1. Statement

Use DC with the regular-level test (DC.1) or its closed-loop alternative. Keep the **one fixed** impedance of (5), with the four indicated powers, profiles, actual exterior pressure and small constant. Keep $O$ fixed. The objective $\Psi$ is the ordinary squared $L^2$ pressure distance to the full doublet traces as in DC7, with no alteration of the metric. Assume the matrix $\int_\Sigma B^t g$ is invertible and the match fails, so that both losses are strictly positive.

Use any finite independent real $L^2$ tests $\ell_1,\ldots,\ell_b$ on pairs that are smooth and supported in the open face away from the edge, with the additional independence
$$
         E_*=2(BC_*-g)C_*^t\notin\operatorname{span}\{\ell_i\},
 \qquad C_*=(\int B^t B)^{-1}\int B^t g .                        \tag{EQ.1}
$$
The matrix and integrals use the orthonormal basis at the given room. The test list may be empty. In particular when $E_*$ does not vanish on any whole rim collar, the additional independence is automatic.

**Theorem EQ.** On a single finite-dimensional family of buried graph motions and real basis changes, fixed at the given room, the map to
$$
     \left(\Phi,\ \Psi,\ 
          \big(\langle\ell_i,\widetilde B\rangle\big)_{i=1}^b\right)
                                                                  \tag{EQ.2}
$$
on the exact doublet constraint fills a neighborhood of its current value. Here $\widetilde B$ is the pressure pair of the varying real basis and the two losses are basis-independent. For any target increment of Euclidean norm $d$ sufficiently small, the motion in every $C^m$ and the basis change relative to the moving frame can be taken at most $C_m\sqrt d$. In particular there are genuine finite steps with
$$
          \Phi_{\rm new}=(1-\eta)\Phi,\qquad
          \Psi_{\rm new}=(1-\eta)\Psi                           \tag{EQ.3}
$$
for every sufficiently small positive $\eta$, at unchanged prescribed finite observations. This can be done again at the new point. No assumption is made that the first derivative of $\Psi$ is nonzero. Only the current room needs to be fixed for the list-free conclusion. The estimate also holds locally uniformly in a sufficiently small smooth chart neighborhood of a given member, with transported finite choices as in the proof. The step size still depends on the room and on the observation space.

This result concerns actual exteriors at the given plane wave and actual doublets. It is a local pressure and motion assertion; it does not supply a uniform budget to continue to zero. The extra motions compared with DC can be arbitrarily near the seam but all have compact support in $I$.

## EQ2. A quadratic openness fact

Consider a smooth finite-output map $F$ into $\mathbb R^d$, defined on the finite-dimensional slices of a space of parameters at the origin, with consistent differentials. Suppose for every nonzero $\lambda$ annihilating the first derivative there is a subspace of dimension $d+1$ on which $\lambda\cdot F''$ is negative definite. Then on a **fixed** finite-dimensional slice the image contains every sufficiently close target $z$ with cost at most $C\sqrt{|z-F(0)|}$.

Indeed take finitely many parameters spanning the first image. Cover the compact unit annihilator by finitely many open sets of strict negativity on the given subspaces, and adjoin their bases. In this finite space take a Euclidean norm. On a sufficiently small closed ball minimize
$$
                    |F(x)-z|+\epsilon |x|^2 .
$$
There exist fixed $\epsilon>0$ and such a ball for which every sufficiently close target is attained at the minimum. To see this, on the unit annihilator some listed subspace has Hessian bounded above by $-\alpha$ times the squared norm with uniform $\alpha>0$ by compactness. Use the same statement with $\alpha/2$ near that annihilator and at nearby parameters. Away from this neighborhood $|F'(0)^t\lambda|$ has a positive lower bound for unit vectors; it stays bounded below on a small ball. Choose $\epsilon$ with $2\epsilon<\alpha/2$ and the ball so small that $2\epsilon|x|$ is below this lower bound. If the annihilator has no unit vector use just this latter argument. The minimizer is interior for sufficiently small target change, with $\epsilon|x|^2\le |F(0)-z|$. If the residual is nonzero its unit direction $\lambda$ satisfies $F'(x)^t\lambda=-2\epsilon x$. Thus it is near the annihilator. Some negative subspace must intersect $\ker F'(x)$ nontrivially by dimension. In such a direction the Hessian of the residual norm equals that of $\lambda\cdot F$ because the derivative vanishes. This contradicts minimality even with the penalty. The same finite choices work under small $C^2$ changes of the map with the origin value recentered.

## EQ3. The cokernel and the entire edge

Extend the outputs by $S(h)$ of DC3. In a neighborhood allowing splitting, use the two continued frame members for the least-squares formula and observations even when $S\ne0$. This defines a smooth map on each finite parameter space by DC3 and the Robin inverse. At $S=0$ the data have exactly their stipulated meaning. For the current derivative the functional of the trace increment in $\Psi$ is the pairing with $E_*$ by the normal equations of the minimization. In particular $E_*$ annihilates $BD$ for every matrix $D$.

Let a linear combination annihilate the derivative. Write its coefficients as $M$ on $S$, $\alpha$ on $\Phi$, $\beta$ on $\Psi$ and $c_i$ on the observations. The effective pressure test
$$
                       \ell=\beta E_*+\sum_i c_i\ell_i
$$
annihilates $BD$ for every $D$. The adjoint represented in DC5 is therefore available even before we prove $\alpha=0$. On $I$, in the distributional sense and classically off the seam,
$$
           -P\cdot(PM+\partial_\nu Y)
                     -\alpha\,\Im(b_{\rm R}^t b_{\rm R})=0 ,     \tag{EQ.4}
$$
where $b_{\rm R}$ is the pair of actual auxiliary Robin conormals on $I$. Every smooth compactly supported normal velocity can be used at this stage. No assumption of a local rank on a chosen strip was made.

Here $\partial_\nu Y\in L^4(I)$. We give the edge argument. By the double-Dirichlet expansion in the Robin proof (the local homogeneous Dirichlet calculation on the exterior applies equally to each chamber mode), the first terms of $g,B$ on the face in the same smooth distance chart are $s G(\theta)+O_*(s^{2-1/16})$ with differentiated remainders. The local equations have zero data on both sides and smooth coefficients, so this uses only the first Dirichlet extraction, regardless of later logarithms. Consequently $\ell$ has a lifting in $H^2(Q)$ vanishing on $I$. In simultaneous quadrant coordinates $X,Y$ take the leading term as $X G_0(\theta)$ with a smooth cutoff and lift the remaining term of order $2-1/16$ on $X>0$ by multiplication by a cutoff of $Y/X$, equal to one at zero and supported below two. Its derivatives through order two are square integrable since the second derivatives cost at most $C X^{-1/16}$ on that support. Smooth changes of tangential coordinates preserve the stated estimates. Use ordinary smooth lifts away from the rim. The orthogonality of $\ell$ to the conormals gives solvability by the reduced inverse, hence $Y$ is $H^2$. The derivative trace is in $H^{1/2}$ on each smooth side by local extension and the trace theorem, so in $L^4$ in dimension two.

Now $P=O(y)$ on $I$ where $y$ denotes distance to the seam. Thus the integral of the absolute value of the first term in (EQ.4) on $r<y<2r$ is $O(r^{7/4})$ by Hölder's inequality. With $\alpha\ne0$, the continuous coefficients of all powers of $\Im(b_{\rm R}^t b_{\rm R})$ through exponent $88/128$ must be zero: its first nonzero term of exponent $a$ would give an absolute integral bounded below by $c r^{1+a}$ on some angular interval. The four-power argument then gives $V V^t=0$ and $\Phi=0$, impossible. Hence $\alpha=0$. If $\ell=0$, independence (EQ.1) would imply $\beta=c_i=0$ and the rank of the three matrix entries gives $M=0$. For any nonzero annihilator we thus have $\ell\ne0$.

## EQ4. Negative index without a bound on the number of observations

Let $d=5+b$ be the total output dimension including the three matrix entries. On the steering patch the pair $Q_*$ for $(M,\ell)$ is $a JP$ by (EQ.4). Since $(M,\ell)$ is nonzero, DC5 supplies a carrier of type $k=1$ or $3$ with
$$
                              \int a q_k<0.
$$
In fact nonnegativity for every carrier would imply $a$ constant and then $(M,\ell)=0$. Use $d+1$ copies of this carrier, with the same amplitude and phase correction, at frequencies $jN$, $1\le j\le d+1$, and with basis parameters zero. Denote their velocities by $h_j$. For each fixed $j$ the contribution of (DC.5) to the Hessian of the given combination on $h_j$ equals
$$
                 2(jN)^{-k}\int_I a q_k+O(N^{-k-1}).
$$
Indeed $Q_*\cdot P=0$ pointwise eliminates the parallel part. The frame term vanishes by $\int B_i\ell_j=0$ and the error is superalgebraically small by DC4. This calculation uses the order $-2$ cancellation on the *entire* test $a$ in case 3. For distinct indices the mixed Hessian of this part is superalgebraically small by nonstationarity of the sum and difference, as in DC6 including the estimate on the source error. The other contribution, from the dependence of the optimizing pressure matrix on the frame pressures, is a bounded bilinear form on the two first conormal variations, by the least-squares formula with invertible Gram matrix. It too is superalgebraically small by DC4, even on the diagonal. The Robin Hessian contributes nothing since $\alpha=0$.

At sufficiently large **fixed** $N$ the resulting matrix is negative definite, which also gives independence of these $d+1$ parameter directions. This proves the hypothesis of EQ2 for every nonzero annihilator, without requiring that the same test carrier work for two different annihilators. Apply EQ2, prescribing zero for the spectral matrix, and use equivalence of norms on this finite slice to prove (EQ.2) and (EQ.3). The parameterized graphs have compact support in the open buried side, and the full cluster and all physical assertions persist as in DC3. If the initial pair is represented in a different basis, transport its matrix change to the observations and to their independence tests.

## EQ5. Repetition and its cost

One may center the same finite test motions in smooth normal charts of sufficiently nearby rooms, transporting their supports and multiplying by smooth nonvanishing normal factors if the common reference graph is used for the motions. Transport the initial frame by the spectral projection and orthonormalization, or carry along a nearby independent basis. The inverses and variations used in the proof, as functions of the finite motion parameters, are continuous through two derivatives under such changes. This follows for the Robin problem from the pulled-back weak operator and fixed face traces, and for Dirichlet spectra from the $H^2$ inversion in DC3. In the latter the coefficients up to one derivative converge uniformly on pulling back by smooth diffeomorphisms fixing $\Sigma$ pointwise. In an edge collar use simultaneous smooth quadrant coordinates of the two moving sides, straightening to the old quadrant with the same normalized tangential edge parameter and same coordinates on $\Sigma$. For example graph the moving buried side over the old one along a smooth vector transverse to it and tangent to $\Sigma$ on $\Sigma$, using its flow. Such a field is obtained by extending the inward face tangent transverse to the seam from $\Sigma$ and using the open condition of transversality in the collar. The graph height vanishes at the seam; extending it constantly along flow lines with a fixed cutoff gives the required change fixing $\Sigma$. The conormal there is transformed by a smoothly varying multiplier on the zero Dirichlet trace. These changes converge smoothly to the identity. Thus the uniform perturbation statement of EQ2 applies. The strict margins in DC7, (EQ.1) and positivity of both losses persist in a small neighborhood. In particular one can choose the first step small enough that a second step with the same fractional decrease is possible.

On a compact smooth family with all these strict margins, choose a finite cover. For as long as the iterates remain in that family (including the basis in the presence of observations), there is a common allowed positive fraction $\eta$, with successive costs in common smooth coordinates bounded by
$$
             C_m\sqrt{\eta(\Phi_0+\Psi_0)}(1-\eta)^{n/2}.
$$
Here we use the Euclidean cost estimate of EQ2 and $(\Phi^2+\Psi^2)^{1/2}\le\Phi+\Psi$. On a compact set of strictly positive losses an infinite such iteration is impossible by continuity. In particular the estimate does not place the iterates in a common safe family approaching zero, where the strict margins and the derivative estimates for the output map could degenerate. The simultaneous step controls two different losses at one member and at its nearby updates. It does not pay the infinite tail.
