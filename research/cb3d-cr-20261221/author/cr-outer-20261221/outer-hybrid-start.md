# A real physical jet and the full resonant pair on one fixed envelope

## HA1. Simultaneous result

Work in the units, symmetries and one-room geometry of U, AF and FA. The incident wave throughout is $e^{iz_{\rm phys}}$. Use the signs for $\Sigma$ and the normalized frame of (U.8) with $B=\mathrm{Id}$. Write $U_A$ for the unique actual total field of the single smooth material $A$, $Z$ for the total field of the union envelope $O$, and $g$ for the two real conormals of $Z$ on $\Sigma$. In particular the physical solution of $A$ is **not** obtained by declaring its trace on $\Sigma$ to be zero.

**Theorem HA.** There are a single fixed $O$ as in FA2, a constant $|\eta|=1$, and a sequence of finite legal rooms $Q_j$ such that all of U1 holds on this same envelope and additionally
$$
 j_\Gamma^\infty\Re(\eta U_{A_j})=
 j_\Gamma^\infty\Re(\eta Z)
 \quad\text{on the entire circle }\Gamma .                         \tag{HA.1}
$$
The left side consists of ordinary fluid-side derivatives at the smooth complete wall of $A_j$. The right side is taken from the actual unbounded exterior using its log-free expansion. In particular all (PI.3), the real BG2 conditions, hold at **every** angle. Simultaneously, on each of these very chambers the complete Dirichlet pair at
$\lambda_1<1=\lambda_2=\lambda_3<\lambda_4$
has exact pressure jets of **both** components of $g$, with pressure error tending to zero in every fixed smooth norm on the closed face. All angular data near the rim can be taken analytic in a positive, member-dependent strip. One can make the CU selection of FA2. There is no assumption of an arbitrary auxiliary illumination.

The claim about the single-material field is an exact statement for a fixed real projection. It does not give the orthogonal projection. Neither (HA.1) nor the pair of conormal jet identities gives equality of pressures on an open face. We use FA2 for the fixed positive arm and local comparison, FA4 and AF2–4 for the initial approximations and the limiting transmission system. We do not assume that the correction of FA preserves (HA.1).

## HA2. Equations and a choice of real projection

Choose $b>0$ sufficiently small in U2 and FA2. In LM1 coordinates $p=-u,\ q=a,\ p+iq=re^{i\varphi}$, put
$$
 R_c=1+(q-p)/\sqrt2,\quad Y=\partial_\theta^2+1/4,\quad
 L=\partial_p^2+\partial_q^2+b^2+R_c^{-2}Y .
$$
Use the fixed normalizing matrix $T_b$ of U in (U.8) and write $c=(c_1,c_2)$ for the two components of $y_2^E$. We take $c_1>0$, available from the proximity to the positive zeroth angular component in F3, U2 and FA2. Write $\omega=c_1c_2'-c_2c_1'$ and $\mu_0=c_2/c_1$. In particular $\mu_0'=\omega/c_1^2$ has just the two simple zeros $0,\pi$, with these nonvanishing margins on a sufficiently small complex strip. Use the first row of $T_b$ to specify $\Re(\eta\,\cdot)$ after dividing by its positive Euclidean length.

Use the chamber pair $W_Q$ of (U.8) and the scalar
$$
 W_A=-\sqrt{R_c}\,[T_b(\Re U_A,\Im U_A)^{\mathsf T}]_1 .
$$
The chamber has the two walls of LM1. The smooth exterior of $A$ fills the local half space above $q=h(-p,\theta)$, for **both** signs of $p$. These are weighted solutions of $L=0$ on their respective sides. The polynomial data
$$
                       P(p,q)=-W_E(-p,q)
$$
mean the formal series of the actual $W_E$, not its continuation. By K1 they satisfy both wall conditions order by order and the same equation. The leading term is $2cpq$, there is no degree three, and the fourth sine vanishes. All series computations in this proof use finite orders at a time.

Use all chamber rows of LM1. In addition at **each** integer degree $m\ge1$ require
$$
               y_m^A=y_m(P_1),                                  \tag{HA.2}
$$
where $y_m^A$ is the coefficient of $r^m\sin(m\varphi)$ in the ordinary homogeneous Taylor polynomial of $W_A$. Solely in (HA.2) and in the physical estimates a subscript 1 on a field denotes the first real component. In a smooth half space the difference at the first disagreeing degree is harmonic and vanishes on the tangent line. Thus (HA.2) is exactly (HA.1), including the apex gradients. The target rows imply (PI.3) because the exterior is reflection-even, the weighting is even in $x$, and one may differentiate the expansion to any fixed order. For the chamber pair the implication to pressure jets is K1. Only the buried arm will move near the seam, flat there, so the target series and the graph jets are fixed.

## HA3. Green coordinates for the simultaneous rows

We use triangular coordinates on the right sides of the row equations. For each chamber row take the singular test of K3, leading with $r^{-m}\sin(m\varphi)\psi(\theta)$, where $\psi$ is a scalar even angular test. For $A$ use the same leading term on the half space as constructed in HB1 below. The constants from the inner cylinder in K3 give a fixed triangular differential change of rows. Indeed graph jets are unchanged, solutions satisfy the homogeneous local equation, and the diagonal constants are $m\pi/2$ in the quadrant and $m\pi$ on the half plane. Only lower order coefficients and finitely many of their angular derivatives enter the rest of each row. We absorb the whole triangular change, the common sign of the arm variation and a factor two so that the singular face contribution in these new coordinates is
$$
 \frac12\int F(s,\theta)\,
  (1+f_s^2+R_c^{-2}f_\theta^2)\,\partial_q W\,\partial_q K_m[\psi]
                                                       \,ds\,d\theta ,
 \qquad f(s,\theta)=h(-s,\theta),\quad q=f(s,\theta),             \tag{HA.3}
$$
where $F$ is the variation of $f$ and $s=p>0$. This follows from the Eulerian boundary value $-F\partial_q W$ on the buried wall, as in (K.6). Unchanged boundary portions do not enter. Bulk and remote terms are treated in HE. The triangular change is independent of all buried controls because it uses fixed jets. Hence the new discrepancy rows vanish if and only if the original ones do through the given degree.

Let $G$ be the Taylor polynomial through degree 60 of
$$
       (1+f_s^2+R_c^{-2}f_\theta^2)\,\partial_q P_1(s,f)/(2s) .
$$
It is uniformly positive on a small collar and has a reciprocal on a smaller fixed angular strip since $G(0,\theta)=c_1$. Our labels are moments of $GF$,
$$
 V_i=\int s^{-i}GF\,ds,\quad D_i=\int s^{-i}\log s\,GF\,ds,\quad
 E_i=\int s^{-i}\log^2 s\,GF\,ds,\quad
 H_{j,k}=\int s^j\log^k s\,GF\,ds.                               \tag{HA.4}
$$
The indices can have either sign. Only labels explicitly used will be nonzero. Through any finite even grade $n\ge40$ retain every power in the products after dividing by $G$ from $s^{-n-1}$ through $s^{17}$ and all needed log powers. Use K2 with signed integer indices and the binomial triangular change in LM1, dividing the total profile by $G$. The largest size at $\delta<s<2\delta$ is $C\delta^{-18}(1+|\log\delta|)^C$ times the label norms. Scaled radial derivatives and fixed angular derivatives obey the same estimate with the corresponding angular norms. These large velocities are for a linear inverse only.

At the target the singular contribution to (HA.3) through the indicated orders for the low rows $m\le 10$ uses exactly
$$
           s\partial_q K_m[\psi]\quad(A),\qquad
           s\partial_q K_m[\psi]\,(1,\mu(s))\quad(Q),\qquad
             \mu(s)=\frac{\partial_q P_2(s,f)}{\partial_q P_1(s,f)}
                        =\mu_0+O(s^2).                           \tag{HA.5}
$$
All statements about differential operators on the test $\psi$ are interpreted by transposition with respect to $d\theta$ when acting on a label. In the finite principal solver replace free coefficients of the regular fields through degree 32 by their target values, recomputing their expansions from the fixed graph. Higher free coefficients are retained as measured. This covers all regular coefficients through degree $m+19$ needed for (HA.5). The replacement is used only in forming the inverse, as in BL1. HB–HD calculate this principal system. HE proves the error estimates for using it, including the regular parts of the transposed global inverses.
