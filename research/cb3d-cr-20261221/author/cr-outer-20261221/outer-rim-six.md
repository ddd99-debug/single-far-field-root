# Actual pressure alignment through degree six and simultaneous vanishing of the tenth exterior obstruction

## J4. Claim and the enlarged moment table

**Theorem J.** One can obtain the physical assertions of Theorem H on one and the same finite $J$-symmetric geometry, together with
$$
                  e_E=e_Q,\qquad T=0
                             \quad\text{on }S^1.                   \tag{J.9}
$$
Use the precise normalization in J1. The two physical conormals in each phase then agree through degree six in the distance to the seam, and the true exterior expansion has no logarithm through degree ten. The graph has the same five-jet as in F1, with possibly changed seventh and ninth jets. This statement does not impose the next free chamber harmonic, or the interior-face conditions needed for a zero of the Robin loss.

We give the proof as a single iteration starting with J3. In F1 take the norm order $K$ sufficiently large for the fixed extractions and formulas below. In the space $\mathcal X$ allow changes with zero jets through **six** instead of $K$, keeping the same $C^K$ norm. The graph pullbacks, smallness estimates and the rotated analytic bounds of F5–F6 hold without the extra vanishing conditions. Indeed their form estimates use only the small first derivatives and the fixed leading geometry. For coefficient estimates we use E in the quadrant formulation of F1 through degree eight, permitting logs, with a fixed finite number of angular derivatives. The trace formula J1 is then an analytic function of these data and two additional graph jets. The usual basis and end correction will be made for every graph change. Retain $h_6=0$ throughout, with all functions even in $\theta$.

Use $R=c_E-c_Q,\ d=d_Q,\ S=e_E-e_Q$ and the actual $T$ of J1. The symbol $T_{\rm a}$ below denotes the antisymmetric displacement called $T$ in H2. Introduce the enlarged table with $P,T_{\rm a}$ having exactly the displacement meanings in H2:
$$
 \begin{array}{c|rrrrrr}
              j&6&4&3&2&1&0\\ \hline
        [P]_j      &X_6&Y_6&0&A&0&B_1\\
        [T_{\rm a}]_j&0&X&0&Y&t_1\cos(3\theta)&D .
 \end{array}                                                       \tag{J.10}
$$
Here $A=A_1+Y/2,\ B_1=B_2+D/2$. In addition the moments against $\log s$ are set to zero. Smooth dual profiles on $(1,2)$ exist by linear independence of the listed powers and the logarithm. Use the construction in H2 and add a multiple of the log dual, scaled by $\delta^{-1}$, of amplitude $-(\log\delta)$ times the prescribed zeroth moment. This realizes the absolute log moment exactly on $(\delta,2\delta)$. The maximal size is now at most $C\delta^{-1}(1+|\log\delta|)M_*$, where $M_*$ is the sum of the amplitude supremum norms, including the scalar $|t_1|$.

In what follows a weak error means a quantity bounded on Fourier character $l$ by
$$
                   C (1+|l|)^k\delta^{1/3}M_*                    \tag{J.11}
$$
for some fixed finite $k$. It includes errors multiplied by fixed-order differential operators with uniformly bounded sufficiently smooth coefficients, by testing on the adjoint applied to the character. Estimates G2 and H4 apply with the additional logarithmic factor, absorbed into (J.11). In using the face expansions one may first take one extra radial degree if necessary, so all terms of positive degree with fixed log powers are $O(s^{1/2})$.

The individual $c$ equations preceding (H.3), (H.3) itself and (H.10) hold with weak errors also for (J.10). The additional index $6$ is absent from those products. Index $4$ for $P$ cancels by the opposite coefficients in (H.7). At index $1$ in (H.7) one has $A_{-1}=B_{-1}$. Indeed this uses only the degree-five field against the leading test, the degree-two field against the degree $-1$ test, and possible face evaluation corrections. Under exchange of the two arms the degree-five field is antisymmetric, the leading test antisymmetric, the degree-two field symmetric and the degree $-1$ test symmetric. The asymmetry of the weight at this order is already included in those recursions. The graph correction to an increasing-coordinate derivative of a leading harmonic starts at relative order four, and there is no relative first correction to pair with a second one. The conormal factor likewise starts changing at relative order four. Thus opposite displacements at index $1$ cancel from $d$. These facts justify the two earlier solves without assuming that $d$ is zero in the iteration.

## J5. The sixth extraction on both sides

We specify a finite linear expression for the individual changes of $e_E,e_Q$, modulo (J.11). This also specifies the terms of these responses used in the tenth exterior equation. In each quadrant take the singular function
$$
 K_6=r^{-6}\psi\sin(6\varphi)+r^{-4}
       \left((L_0\psi)\sin(6\varphi)/20-6k\psi\cos(4\varphi)\right)+\cdots ,
                                                                    \tag{J.12}
$$
where $k$ is the common cubic graph coefficient in this quadrant. Continue through degree two by the separate-trace recursion of G3, setting the free sine harmonic at each later resonance equal to zero, using the angular harmonic convention for trigonometric polynomials. More generally if a particular solution is not trigonometric, one can use zero orthogonal projection on the angular kernel after subtracting a fixed endpoint lift. Use the polynomial convention whenever trigonometric. In the applications through degree zero one may equivalently use the construction below. Subtract the exact residual face traces as in G3 and cut off. The $L^2$ residual estimate is uniform with finitely many derivatives of $\psi$.

There is no logarithm through degree zero in (J.12). The cubic graph gives the displayed $-4$ term and there is no $-5$ term. The only remaining possible resonance through zero is at $-2$. Its possible log is a multiple of $r^{-2}\log r\sin(2\varphi)$. Pair the test by Green's identity with a local field polynomial through degree six having arbitrary smooth leading datum $c$, constructed as in H3. Its equation error is $O(r^5)$ and its two traces are $O(r^7)$, so all bulk and side integrals have limits at the vertex. The only log at power zero in the inner cylinder pairing is then a nonzero constant times the integral of $c$ against this multiple. Hence the multiple vanishes identically.

For clarity one can make a fixed smooth linear choice at all these orders without any piecewise convention. The negative orders in the **exterior** are Laurent polynomials in $z=p+iq,\bar z$ with coefficients differential in $\theta$. To see this start with pure powers $z^{-6},\bar z^{-6}$ and invert monomials by raising both exponents by one and dividing by their product times four. Through relative degree five, each term starting from a pure negative power at a lower step keeps its negative exponent strictly negative after these operations. In fact a starting total degree $-a$ has at most $a-1$ degrees left to add, and all exponent increments are nonnegative. The argument includes pure negative harmonic corrections. The particular terms therefore exist, and are symmetric under $p,q$ interchange. The trace corrections use symmetric homogeneous harmonics of each degree with equal traces, except when the residual is already zero at a resonance. Choose no free sine at such a resonance. Through degree $-1$ the chamber test can be chosen by negating and reflecting this exterior Laurent polynomial in $p$. The wall jets on its two sides give the reflected equations through those degrees. This prescription gives (J.12) in the chamber and fixes the lower resonant choices smoothly. At degree zero and beyond use the linear angular solve with endpoint lifts and a fixed kernel convention. We use these choices below.

Here is the precise response algorithm. Set the basis speed to zero during the following Green pairing.

1. Form the face products of the increasing-coordinate derivatives of $W$ and $K_6$, times $1+f_s^2+R_c^{-2}f_\theta^2$ on the corresponding graph. Denote them by $M_i^E,M_i^Q$, with the two faces indexed by $i$. Use the field data through degree eight, test data through degree zero, and all current graph coefficients contributing through the constant product term. Retain every nonpositive power of $s$, including its logarithmic part. The possible field log at degree eight is at most first power by H3 and the next simple resonance. Thus these are only the moments listed in (J.10), including $\log s$. There is no $s^{-5}$ term.
2. For each quadrant sum the two integrated products against the following displacements with the indicated signs:
$$
     E:\ (P-T_{\rm a}, P-T_{\rm a}),\qquad
     Q:\ (-P-T_{\rm a},-P+T_{\rm a})\quad (I,\Sigma).
$$
Here the signs include the Dirichlet differentiation. Integrate by parts in $\theta$ to pair against $\psi$.
3. Add the constant term of the inner cylinder integral
$$
        \int\!\int (Y\,\partial_r K_6-K_6\,\partial_r Y)\,r\,d\varphi\,d\theta
$$
using the two actual angular endpoints expanded at small $r$. In this instruction $Y$ denotes the differentiated **field**, computed through degree six by (G.7) and H3, with differentiated $c,d$ taken from the individual H2 formulas and (H.10) at $\mu=0$, omitting weak errors. Set its free sixth harmonic to zero for this calculation. Only graph jets through degree five are needed in this instruction, since the most singular product has power $-4$. The $c,d$ data enter by finite differential expressions.
4. Divide the resulting function paired against $\psi$ by $3\pi$. Finally add $i\mu e_Q$ to the chamber response only.

Indeed the omitted inner harmonic contributes exactly $-3\pi\int\psi\,\dot e$. The lower changes used in step 3 differ from the actual ones by weak errors, giving weak errors again. The bulk is bounded by G2 and the residual estimate, and the omitted positive-power terms on the annulus contribute at most (J.11). All endpoint and trace expansions here use bounded finite derivatives by F1. This proves the algorithm on actual varied fields including end retuning, without an unknown matching term at the current sixth order.

In particular the additional moments $X_6,Y_6$ enter the derivative of $S$ by
$$
    \frac4{3\pi}\left(12c X_6+\frac35 L_0(cY_6)-Y_6 L_0c\right),
                    \qquad c=(c_E+c_Q)/2 .                       \tag{J.13}
$$
They do not affect the inner lower terms. The face calculation is exactly that of J2 with $c$ restored, taking $\psi$ arbitrary and averaging over the two quadrants with opposite domain signs. The $d$ terms cancel. Projecting the expression in parentheses against $\bar c$ by imaginary part gives
$$
          \frac65(\omega Y_6'-\omega'Y_6/3),\qquad
                          \omega=\Im(\bar c c').
$$
The range on real even functions therefore has one scalar condition, (C.2) with $\gamma=1/3$, by the proof of C2 verbatim for this nonintegral exponent. We next show that the $t_1$ direction supplies the missing scalar.

## J6. A scalar missed by the principal sixth transport

Compute at the reference data $b=0,\ c_E=c_Q=1+i\cos\theta,\ d=0$. These are reference *coefficients* of the linear response, to be used by continuity on the actual configurations. No restriction on $e_E,e_Q$ is needed for this calculation. The $s^{-1}$ product, at relative order five in J5, is independent of the sixth free field harmonic, since the relative first corrections are zero and the homogeneous sixth harmonic creates no degree-seven term. It uses only the graph through degree six, with $h_6=0$.

Denote the relative order five exterior density by $M_5^E$, common to its two faces. On $\Sigma$ the chamber density at this order is $M_5^E$ and on $I$ it is $-M_5^E$. Indeed we can use zero sixth free harmonic on both sides for this coefficient. Then the field polynomials through degree seven are negatives of one another after $p$ reflection, by H3 and the nonresonant seventh equation. The tests are so related through degree $-1$ by J5. On $\Sigma$ reflection leaves the face parameter unchanged. On $I$ it evaluates the exterior Laurent density at $-s$, changing the sign of the $s^{-1}$ coefficient. Thus the $t_1$ derivative of $S$ paired against $\psi$ is
$$
                       -\frac4{3\pi}\int\cos(3\theta) M_5^E .
                                                                    \tag{J.14}
$$
There is no inner lower change for this control by J4.

We give reproducible exact arithmetic for (J.14). Use $P=p/\sqrt2,\ Q=q/\sqrt2,\ z=P+iQ$, and in these coordinates start the regular field and singular test with respective coefficient one at degrees $2,-6$ for their positive angular sines. The scaled graph divided by $P$ is
$$
                          H=P^2/2-P^3/48+O(P^6)
$$
at this reference. For angular Fourier order $j$ the lower operator is $2(1/4-j^2)(1+P+Q)^{-2}$. For either starting degree $a=2,-6$, form each homogeneous term $V_n$ up to $a+5$ as follows.

* Invert the source
$$
       -\sum_{r=0}^{n-a-2}2(1/4-j^2)(-1)^r(r+1)
                                          (P+Q)^r V_{n-2-r}
$$
by replacing $z^d\bar z^e$ with $z^{d+1}\bar z^{e+1}/(4(d+1)(e+1))$. At these degrees the denominators are nonzero as in J5.
* Subtract the order $n$ trace coefficient of the partial sum at $Q=PH$ times
$$
               \frac{\Re z^n+\Re(i\bar z)^n}{1+\cos(n\pi/2)}
$$
when the denominator is nonzero. When it is zero the trace vanishes, and use zero additional harmonic.

For input order $j$ and test order $l$ write $a_{j,l}$ for the coefficient at relative order five of the resulting product of $Q$ derivatives on the graph times $1+((PH)')^2$. This convention removes a common factor $2^{-5/2}$ from the corresponding physical scaled coefficient. Indeed the two fields contribute factors $2$ and $2^{-3}$ from their respective leading homogeneous normalizations, the two derivatives another $2^{-1}$, and $P^{-1}=\sqrt2\,s^{-1}$. The recurrence yields
$$
                    a_{1,2}-a_{0,3}=14/15,\qquad
                    a_{1,4}-a_{0,3}=-472/15.                       \tag{J.15}
$$
The accompanying standard-library script [outer-rim-lattice.py](outer-rim-lattice.py) implements these finite sums with rational pairs for Gaussian rationals. To reproduce its trace operation by hand, use $z^d\bar z^e=P^{d+e}(1+iH)^d(1-iH)^e$ and retain the binomial factors only through $H^2$ at relative order five.

In the imaginary projection against $1-i\cos\theta$, omitting the common factors $-4/(3\pi)$ and $2^{-5/2}$, the result is
$$
     \tfrac12[(a_{1,2}-a_{0,3})\cos(2\theta)
                       +(a_{1,4}-a_{0,3})\cos(4\theta)] .
$$
Indeed the imaginary input is $\cos\theta$ and the real input one, with the test-side derivatives transferred onto the products. Here $\omega=-\sin\theta$. Let $\ell$ denote the functional (C.2) for $\gamma=1/3$. Applying it to the transport of $\cos(n\theta)$ for $n=1,3$ shows
$$
       \ell(\cos 2\theta)=2\ell(1),\qquad
       \ell(\cos4\theta)=\tfrac54\ell(\cos2\theta).
$$
In fact the transport gives $(n+\gamma)\cos((n-1)\theta)/2-(n-\gamma)\cos((n+1)\theta)/2$. Also $\ell(1)\ne0$ since $\ell(\sin^2\theta)$ is an ordinary nonzero integral. Thus the displayed projected density has period $-(192/5)\ell(1)\ne0$. The choice $\cos\theta$ in place of $\cos 3\theta$ would fail this test.

The nonzero scalar persists under small perturbations in sufficiently high fixed angular norms of the lower data and for small positive $b$. This follows directly from J5 and (C.4) with $\gamma=1/3$, which also gives continuity of the finite part by subtracting the constant terms of the integrand after factoring out the endpoint singularities. At general current data the $t_1$ response is computed by the full J5 prescription. In particular no rotational or artificial standing-wave hypothesis is made on that data.

## J7. Supplying the missing scalar of the tenth test uniformly

The eighth and higher true coefficients are not external knobs in computing $T$. A direct jet control will change $T$ via (J.1), and the annular controls via the actual changes of $c_E,e_E$. Write this latter derivative as
$$
                   T_{\rm a}'=T_c\dot c_E+T_e\dot e_E ,
$$
using the individual H2 and J5 formulas with weak errors suppressed. Here $T_c,T_e$ are exactly the linear operators specified in J1 for fixed current graph coefficients. The direct transverse variation is $(\omega_E f'-\omega_E'f)/9$, where $\omega_E=\Im(\bar c_E c_E')$. Thus (C.2) with exponent one leaves one scalar again. Using $T_e$ alone would lose uniformity since it vanishes as $b\to0$. We instead use a free direction of the earlier $D$ control.

Work at the same reference as J6 with
$$
 c=1+i u,\quad u=\cos\theta,\quad \omega=u'=-\sin\theta,\quad
            e_Q=E_0+i E_1 u
$$
for arbitrary bounded real $E_0,E_1$, and take $h_7=f_0,h_9=g_0$ as in J1. We calculate a homogeneous direction of the principal solves of W2, H5 and J5–J6. Choose $A_1=B_2=\mu=0$. First take an arbitrary real smooth $D$ compactly supported inside $(0,\pi)$ and extend evenly. It contributes nothing at the two endpoints in (H.9). Choose $Y(0)=0$ and $X,Y$ from (H.11) with zero right side. Thus
$$
  Y'=-\tfrac18D'''-\tfrac7{48}\cot\theta\,D''
                               +aD'+b_*\cot\theta\,D                \tag{J.16}
$$
with bounded real constants $a,b_*$. Indeed (H.8) gives
$$
 \Im(\bar c\,\mathcal H)=\omega D'''/6+(7/36)\omega'D''
                                +a_1\omega D'+a_2\omega'D .
$$
The first two terms follow by differentiating the three products following (H.9). Every remaining term has the indicated lower form: the other operators have constant real coefficients in this angular model and use even total angular derivative order at most two, except for the multiple $24e_QD$ whose transverse part is a constant times $uD$. Solving $(4/3)\omega Y'+\Im(\bar c\,\mathcal H)=0$ yields (J.16). Use $t_1,X_6,Y_6$ from J6 and (J.13) to restore the sixth response to zero. This last operation leaves the earlier $c_E$ response unchanged.

Now $\dot c_E=-4(cY+\mathcal B(c,D))/\pi$. Apart from the factor $-4/\pi$ this is the pair
$$
                   F+i(uF+\omega D'/2-uD/6),\qquad
                    F=Y+D''/4+D/24.
$$
At this reference the tenth response is $C_4 L\dot c_E$, $L=\partial_\theta^4+\partial_\theta^2$ by J1. Its transverse period up to a nonzero fixed factor is
$$
 \int_0^\pi\frac{[L,u]F+L(\omega D'/2-uD/6)}{\sin^2\theta}\,d\theta,
 \qquad [L,u]F=4\omega F'''+6\omega'F''-2\omega F'.                 \tag{J.17}
$$
This is an ordinary integral because $F$ is constant near either endpoint and $L$ kills both $u$ and constants.

We check nonvanishing by integration by parts against $D$. At $x=\theta\downarrow0$ the leading coefficient on $D$ in (J.17) is
$$
                         -\frac{1235}{3}x^{-6}+O(x^{-4}).
$$
Indeed the first term of (J.17), after transferring derivatives to leave $F'$, has coefficient $-20x^{-3}+O(x^{-1})$. The two most singular contributions use $F'=D'''/8-7\cot\theta\,D''/48+\cdots$, giving $-150+175/3$ at $x^{-6}$. The second term uses $L(\sin^{-2}\theta)=120x^{-6}+O(x^{-4})$ and $-xD'/2-D/6$ at leading order, giving $-300-20$. The lower terms are uniformly bounded at the stated order for bounded $E_0,E_1$, by the convergent endpoint Laurent expansions. There is no cancellation. Choose a fixed nonnegative nonzero $D$ supported in a sufficiently small interval just inside zero to make this scalar bounded away from zero uniformly on the compact range needed in J3.

For the iteration take instead a fixed even trigonometric polynomial $D_*$ with $D_*=D_*''=0$ at both endpoints, retaining this nonzero scalar. To obtain it approximate the even smooth quotient of the chosen compact function by $\sin^4\theta$ by its Fourier polynomials in a sufficiently high fixed norm and multiply back by $\sin^4\theta$. Continuity here follows by the endpoint quotient in H5, by (J.17) understood as finite part for general even smooth inputs, and by C2. All coefficients used in these steps are bounded in the required norms uniformly in the compact range of the parameters. Thus the same scalar pivot persists for nearby data, with $b>0$ small. More explicitly for such data solve the earlier homogeneous principal equations with $D=D_*$, including the sixth solve of J6. Form the actual principal $T_{\rm a}'$ and take (C.2) of $\Im(\bar c_E T_{\rm a}')$ at $\omega_E,\gamma=1$. This scalar depends continuously on the input data in fixed finite norms, since all operations are finite differentiations, endpoint quotients, integrations, the finite-part operations of C2, and divisions by quantities bounded away from zero. Its value at the reference is the nonzero test just proved. In particular the higher current coefficients in J5 may be arbitrary in bounded sets: their contribution to the tenth pivot is multiplied by $T_e=4b^2/105$. There are no growing $\log\delta$ coefficients in these solves by the last moment condition in J4.

## J8. The simultaneous physical iteration

Here we describe the exact order of one linear solve, the tail estimates and the actual common update. Choose data as in J3 and restrict to a common small graph and frame neighborhood as in F5. In addition to the uniform fixed finite bounds, require the closeness conditions of W2, H5 and J6–J7 for all the pivots. This can be done uniformly. The reference values $(E_0,E_1)$ range over a fixed compact set by J3. All needed closeness apart from the bounded higher coefficients follows at the start from J1–J3, including the jets $h_7,h_9$. All maps of these data have uniform derivative bounds by F5, E, and the finite graph-jet evaluations. Even if an enlarged fixed norm raises the constants, these choices precede the final choice of $b,\eta$.

Use W3's $N,M,N'$, and define
$$
        E_*=\|R\|_\infty+\|d\|_\infty+\|S\|_\infty+\|T\|_\infty .
$$
Truncate current true data at $N$, including the four discrepancies separately. All input coefficients through degree eight, the needed graph jets and the data of $T$ have discarded tails bounded by $C e^{-a(\log N)^2}$ in any of the required fixed finite norms. In fact F6 and the same E estimate extend to all these inputs, and the graph itself has bandwidth bounded by the previous $M$, with trigonometric end motions as there. At the initial rotational graph the incident wave is still the prescribed one, and F6 gives a fixed-width strip. Products used in computing $T$ require only a fixed number of derivatives; either retain these derivatives in the uniform strip estimates or shrink the strip by a fixed factor, at polynomial cost in its inverse width. In particular the pivots stay away from zero on the truncated real data for all large $N$. In the following solve all coefficient data and discrepancies mean these truncations. The solve itself operates on whole angular functions.

1. Use (W.2) for $A_1,B_2,\mu$ as in H5. In $\dot R$ omit terms involving the products of $R,d$ with controls, and in $\dot d$ omit the terms involving $d$ times controls, as in H5. Take
$$
               D=\sin^2\theta(a_*+b_*\cos\theta)+t_*D_* .
$$
Choose $a_*,b_*$ by H5 to solve both transverse endpoint conditions. The scalar $t_*$ is free by the endpoint vanishing of $D_*$ and (H.9). Solve for $X,Y$ by (H.11) with this $D$.
2. Compute the full J5 response to the controls so far. Determine $t_1$ by compatibility of $\dot S=-S$ after transverse projection of (J.13), using J6. Solve for $Y_6$ by (C.4) at $\gamma=1/3$, then $X_6$ by real projection. These variables leave the preceding two solves unchanged. The individual change $\dot e_E$ used next includes all contributions, even from the earlier controls.
3. Determine $t_*$ by imposing (C.2) with $\gamma=1$ on
$$
                   \Im(\bar c_E[-T-T_{\rm a}']) .
$$
All previous answers are affine in $t_*$ and the coefficient here is bounded away from zero by J7. Substitute this scalar into **all** earlier answers. Solve (J.1) with right side $-T-T_{\rm a}'$ by (C.4) with $\gamma=1$ on its transverse equation, then use the real part to determine $g$. In forming the two individual responses in $T_{\rm a}'$ retain the H2 and J5 expressions before taking any differences.
4. Use the annular motions (J.10) and add on the full signed graph
$$
                \zeta(u/\delta)(u^7 f(\theta)+u^9 g(\theta)),
                                                                    \tag{J.18}
$$
with the cutoff from J3. This last motion implements the direct jets exactly. Its other linear responses in $c_E,c_Q,d,e_E,e_Q$ are bounded in any requisite fixed angular norm $C^j$ by
$$
                   C\delta(\|f\|_{C^{j+18}}+\|g\|_{C^{j+18}}).
$$
Indeed the graph in (J.18) has that bound in the mixed $C^6_u C^{j+18}_\theta$ norm. The proof of F5 for the variation of the local fields and retuning uses only first graph derivatives, and E in the version for the low mixed norm applies to the derivatives of the pulled-back fields. More explicitly the analytic form and coefficient estimates hold on a common ball in that mixed norm with these six fixed jets, so Cauchy's estimate gives the derivative bound. Thus the contribution of (J.18) to $T$ through the lower responses, beyond its direct jet term, has the same small factor with a fixed extra angular loss.

Each angular control above has norm at most $C N^{L_1}E_*$ on a strip of width $a_1/N$, for fixed $L_1,a_1>0$. The finite-dimensional scalars have the same bound. Indeed W2 and H5 apply, and all smooth input data have polynomial bounds on the initial strip, the discrepancies bounded by $CN E_*$ there. For (C.2) and (C.4), factor the endpoint zero of the odd Wronskian as in W2. On each endpoint rectangle use the Taylor subtraction in (C.4), taking a fixed integer $q>\gamma$. The differentiated remainder estimate there also holds on complex segments in the rectangle and costs at most a fixed power of $N$ by Cauchy's estimates on slightly smaller rectangles. For the finite part integrate the subtracted expression over the real interval, including the explicit finite parts of the subtracted powers. Away from the endpoints the primitive uses bounded paths on a zero-free strip, with the same real-sign choice of powers of the Wronskian analytically continued as in W2. The pieces agree by the scalar compatibility. These estimates and a fixed number of products, differentiations and nonvanishing divisions prove the claimed strip bounds. The homogeneous coefficient for $t_*$ can be computed separately with unit scalar and zero discrepancies, with polynomial bounds and the uniform inverse bound already proved. The radial factor $\log\delta$ in realizing (J.10) enters none of the principal equations.

Truncate the **solved controls** at $M$, including $f,g$, with the corresponding tail estimate (W.7) through all fixed derivatives used. Take $\delta=N^{-D_0}$ and implement one actual graph update, one basis update as in W3 and one retuning by the full four-dimensional map of F5 on this total graph. Recompute the true exterior and interior data. The combined graph and frame cost in the working norm is bounded by $C N^L E_*$ for a finite $L$ after fixing $D_0$, since all radial derivatives cost fixed powers of $\delta^{-1}$ and the log costs at most one extra such power. In any other fixed smooth norm the analogous bound has an exponent depending on the norm.

We detail how the estimates close on this **single new geometry**. In the low frequencies $|l|\le N'$ all weak errors (J.11) sum to at most $C N^{-4}E_*$ for sufficiently large $D_0$. Indeed their exponent $k$ and all angular polynomial losses are fixed independently of $D_0$, and $N'\le N^2$. The same estimate applies to the indirect linear error from (J.18), including the finite derivatives used in $T_c$. Truncation of input data or of solved controls in the principal formulas costs $C e^{-a_2(\log N)^2}$ after decreasing $a_2$, since the formulas use only fixed finite derivatives and products once the controls have been solved. The discarded discrepancy products from H5 cost $CN^{L_2}E_*^2+C e^{-a_2(\log N)^2}$ by its proof. The uniform analytic estimates of F5 and E in the working norm bound the true nonlinear Taylor remainder by $C N^{2L}E_*^2$ in $C^2$ for all four residuals, increasing $L$ if needed. Beyond $N'$ use F6 on the actual new fields with angular bandwidth parameter $M$ for the graph, and on the new jets and their finite differential expressions. Summing the tails gives a further $C e^{-a_3(\log N)^2}$ as in W3. Hence
$$
          E_{\rm new}\le C(e^{-a_4(\log N)^2}+N^{-4}E_*+N^{2L}E_*^2)
                                                                    \tag{J.19}
$$
with common constants for the starting family. In particular no uniform relative bound of the Fourier tails by their current discrepancy was needed.

Choose $N_0$ as in W3 with these constants, then choose $b,\eta$ and the starting member of J3 giving $E_*\le N_0^{-2L-8}$. The induction of W3 using (J.19) yields superpolynomial decay in the current $N$ and summable costs in every fixed smooth norm. All four discrepancies tend to zero on a common limiting graph. The sum can be made arbitrarily small in the working norm by increasing $N_0$ first. The actual triplet, exact normalization and physical hypotheses persist as in W3. The signed jets (J.18) and the smooth limit preserve the single smooth wall on both sides of zero.

The order-six and order-seven normalized chamber polynomials now agree with the negatives of the corresponding exterior polynomials after $p$ reflection. At degree six this uses $S=0$ and H3. At degree seven there is no angular kernel, the reflected equations and traces agree, and the lower data have already matched. Through degree seven there is no logarithm, and (J.9) also rules out the tenth-order exterior logarithm. Returning to physical units and differentiating in the common direction on $\Sigma$ gives agreement of the conormals through order six, with an $o(s^6)$ remainder. The first further free harmonic in the chamber occurs at degree eight. No equality of that coefficient or of the full pressures on the open face follows here. This proves Theorem J.
