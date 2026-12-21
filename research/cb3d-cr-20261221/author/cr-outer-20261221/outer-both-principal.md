# The simultaneous principal system with two boundary inputs

## JB1. Ideal face inputs

At a fixed high even grade $m$ introduce two real inputs $F,B$ on the buried arm. The first is an ordinary graph height with weight $G$, so the height is $F/G$. The second is for the moment an ideal boundary response, pure in component two. In the sign of (HA.3) the singular face rule at the target is
$$
       \int s\,\partial_q K_l[\psi]\,
                     \big[(1,\mu)F+(0,1)B\big]\,ds\,d\theta .   \tag{JB.1}
$$
The second term corresponds to a field boundary datum $-2s B/H$ in the second component of both fields. The same singular rule is used for each test, with its proper $K_l$. In particular no independence of the two fields is being assumed here. The second input will be realized to the required accuracy by a common physical graph, using JD–JF.

Introduce a small scale $\delta$, $\epsilon=\delta^{m-9}$, and
$$
                u_i=\epsilon\delta^{1-i}.
$$
Use the real moments of $F$ and $B$ as in (HA.4), now applying the integrations to $F$ or $B$ directly. The moment $V_i$ is ordinary and $D_i$ uses one logarithm. First take the following independent even function labels, in both inputs:
$$
          V_l \ (1\le l\le m),\qquad
          D_{l-4}\ (8\le l\le m,\ l\ \mathrm{even}),\qquad D_{-1}.
                                                                    \tag{JB.2}
$$
Use units $u_i$ at the index $i$ of **each** of these labels. In $F$ alone take also the eight repeated-log labels of HC1, all in units $u_{-1}=\epsilon\delta^2$. Include a finite list of real disk parameters in the units $u_{-1}$, specified in JC. Require all other moments to vanish through the used orders:
* for $F$ take indices from $-17$ through $m+1$ as in HA3,
* for $B$ take indices from $-1$ through $m+1$.

In each case include every log power in the relevant singular products through that range, also any needed by the regular products of HE3. A common finite larger range of log powers can be used. The $F$ profile is implemented exactly by the smooth annular duals in K2 and HA3, with $t=s/\delta$ in a fixed open interval, bounded by $C\epsilon\delta^{-16}$ times powers of $1+|\log\delta|$ for bounded labels. Its fixed scaled derivatives satisfy the same bound. We do not use such a dual profile to impose $B$.

Scale the physical rows as follows:
$$
       X_l/u_l,\qquad
       Y_l/u_{-1}\ (l=2,4,6),\qquad
       Y_l/u_{l-4}\ (l\ge8\text{ even}).                         \tag{JB.3}
$$
In these rows we describe an operator on labels in their respective units. It keeps the terms of equal scale in the principal response (JB.1). Disk columns use their actual derivatives in the three lower $Y_l$. At higher rows and in $X_l$ their response is relatively small. Every other omitted coefficient of (JB.1) from the displayed labels is smaller by at least a factor $\delta$, with finite angular derivatives, as follows from the order checks below. Constants at a fixed grade can depend on the fixed target jets.

## JB2. The ordinary and logarithmic blocks

Each $X_l/u_l$ has the leading ordinary pair
$$
                   l(V_l^1,\ \mu_0 V_l^1+V_l^2)
$$
where superscripts denote the first and second inputs and the labels here are in their units. This follows from (HA.5). All other ordinary moments here have strictly smaller index. A half-plane test has no pole log, and has no log at degree zero or repeated log at any order. Thus the $X$ equations in this scaled map are invertible independently at each degree.

In $Y_l/u_{l-4}$ for $l\ge8$, the first possible difference of ordinary terms is at index $l-4$. It is a known expression on the already solved ordinary labels. By LM2 and the common test choices in JA2 the single log at this same index gives
$$
                  (l-4)L_l(D_{l-4}^1,\ \mu_0 D_{l-4}^1+D_{l-4}^2).
$$
All other terms are at smaller indices or involve the separately small $u_{-1}$ controls. This proves the inversion of all higher differences without a transport equation.

In $Y_2,Y_6$ the ordinary moments through index zero cancel by HB2. At four they cancel through index one, and $V_0=0$ was required in both inputs. A log at a nonpositive degree is absent in these tests. At $s\log s$ in (JB.1) only the half-plane log occurs. In $Y_2,Y_6$ the entire equal-scale principal response from $D_{-1}$ is therefore
$$
             -A_l^*(D_{-1}^1,\ \mu_0 D_{-1}^1+D_{-1}^2).
$$
The sign uses the subtraction in (JA.3). There is no ordinary label at index $-1$. The eight extra labels in $F$ give $B_l^*P^b$ in these two rows and $(C_4^4)^*P^a$ in the fourth row after subtracting the known contributions, by HC1. Here $B_l$ denotes (HB.5), distinct from the second input $B$. The two input components for $D_{-1}$ are now independent. Thus for each real component solve exactly system (HC.3), and then solve the fourth row as at the end of HC3. The coefficients and orders in (HB.1), (HB.4), (HB.6) give regular ordinary differential systems throughout. We need **no** system (HC.6) in this proof.

## JB3. A fixed smooth cokernel

At first allow all smooth even functions as labels in the three lower difference equations of JB2, without the disks. The image contains a closed finite-codimensional subspace. Indeed (HC.3) for both components is a regular periodic system, and so is the last equation with $(C_4^4)^*$. The finite matching constructions of HC2–3, including HC1 for realizing the intermediate pairs, suffice to give finitely many continuous scalar tests and an inverse on their common kernel, with the same finite-loss estimates on small closed strips. At this point the tests of a particular procedure may involve endpoint evaluations. Take instead the **actual cokernel** of the lower differential map on the original labels. Its image is closed since it contains the closed finite-codimensional subspace just obtained. Passing from the procedural kernel to the image costs only finite linear algebra. Choose finitely many smooth input columns giving a basis of the missing image directions modulo that kernel. They can be chosen trigonometric by approximation in the finitely many tested orders. After subtracting their finite-dimensional correction use the original inverse. This preserves all finite-loss bounds.

We prove that the actual annihilators have smooth densities. Write their three even distribution pairs as $\psi_2,\psi_4,\psi_6$. Testing with the second group of four labels of HC1 gives $C_4^4\psi_4=0$, since the intermediate pair $P^a$ ranges over every smooth pair and the other two rows are unchanged. This implies smoothness by the ordinary elliptic equation (HB.4), also on distributions by reduction to a regular first-order system and a smooth fundamental matrix. Testing the two independent $D_{-1}$ components next shows that $A_2\psi_2+A_6\psi_6$ is smooth, since the terms in the fourth row are finite differential expressions on those labels.

Put $W=B_2\psi_2+B_6\psi_6$. The first group of four labels of HC1 pairs $W$ with the intermediate input $P^b$. The transpose on these labels has smooth right sides coming from $\psi_4$, because the fourth-row contributions are finite differential expressions in the **original** labels. The leading labels alone give smoothness of $W_1+\mu_0 W_2$. Subtract its contributions on the other two labels. By (HC.2) the remaining scalar distribution $W_2/c_1$ pairs with two nonzero multiples of $\mathcal L_\gamma$ at distinct exponents, on arbitrary even smooth inputs after the invertible division by $c_1$. The two transposes therefore give smooth distributions. Their difference gives smoothness of $\omega'W_2/c_1$, and either one then gives smoothness of $(\omega W_2/c_1)'$. These statements are ordinary distribution equations on the circle by parity. Near a zero of $\omega$ divide by $\omega'\ne0$; elsewhere integrate the smooth derivative and divide by $\omega$. Hence $W$ is smooth.

The two equations for $\psi_2,\psi_6$ now have smooth right sides. To see regularity explicitly, use the first equation with $A_2,A_6$ to express the second derivative of $\psi_2$ in terms of derivatives of $\psi_6$ through six and lower derivatives of $\psi_2$. In the $B_2,B_6$ equation this makes the coefficient of the twelfth derivative of $\psi_6$ equal to $b_6-b_2/640\ne0$ by HB3–4. Reduction to a regular first-order system gives smoothness. This proves the assertion for every actual annihilator.

Call a basis of these tests $\mathcal T_0$. It is a fixed surjective real map from the three lower difference pairs $Y_2,Y_4,Y_6$ onto $\mathbb R^d$. It involves no higher jet data and no internal geometry. The strict rank condition for the disk parameters is that their $d$ columns in these tests form an invertible matrix. Under this condition they remove the scalar errors, after which their full lower response is subtracted. This gives a linear right inverse for the whole scaled map of JB2 with a finite derivative cost at each finite grade. The only inverse in this solver depending on the particular room is the fixed-dimensional disk matrix. Its uniform rank will be checked below.
