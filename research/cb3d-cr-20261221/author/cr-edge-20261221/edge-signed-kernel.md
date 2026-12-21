# Scaled singular tests for one true angular coefficient

## SK1. A decaying local parametrix

Use ST. Fix an even free degree $\mu\le m$ and a large nonzero output frequency $k$. Put $K=|k|$, $\sigma=\mathrm{sgn}(k)$, $Z=(KS,KT)$ and $r=|Z|$. Let $\phi$ be the angle in this quadrant. Use the conjugated differential expression $\mathcal L$ of F1 in the exact additive chart of ST2. It is symmetric for the bilinear Green formula with its pulled-back density. The same formal identities hold on the shifted charts of ST2 by continuation. Conjugate by $e^{-ik\theta}$ and divide by $K^2$. Taylor expansion in $1/K$ gives
$$
     \mathcal L_0+\sum_{j=1}^J K^{-j}\mathcal L_j
                        +\mathcal R_{J,K},
                \qquad \mathcal L_0=\Delta_Z-1 .                \tag{SK.1}
$$
Each $\mathcal L_j$ is a finite sum of monomials in $Z$ times derivatives in $Z,\theta$ of total order at most two, with angular coefficients from a finite number of graph jets. On a homogeneous term of degree $v$ in $Z$ every such monomial produces degree at least $v+j-2$. Indeed a derivative in $S,T$ contributes a factor $K$, an angular derivative of the exponential contributes $K$ and an angular derivative on the amplitude contributes none. For a polynomial coefficient of degree $a$ paired with $b$ derivatives in $Z$ and $c$ powers from the exponential we have $j=a+2-b-c$. Its degree change is $a-b=j-2+c$. The same degree bounds for Taylor remainders hold with one further power, with uniform constants in the fixed finite chart norms. This proves (SK.1), including the use of (ST.3).

For any fixed $J\ge\mu+3$ there is a test of the form
$$
  \Psi=e^{-ik\theta}K^\mu\,\chi(S,T)
                  \sum_{j=0}^{J} K^{-j} V_j(Z,\theta),            \tag{SK.2}
$$
zero on the sides, with $\chi$ a fixed cutoff in the core equal to one nearer zero. Its singular part starts with
$$
           e^{-ik\theta}|(S,T)|^{-\mu}\sin(\mu\phi)
$$
and all remaining terms have strictly higher integral degrees with possible log powers. Its residual on the whole core has
$$
                  \|\mathcal L\Psi\|_{L^2}\le C_J K^{\mu-J}.
                                                                  \tag{SK.3}
$$
For each $j$, $V_j$ is a sum of a finite list of universal functions of $Z$ times smooth angular coefficients. The list depends only on the fixed orders, the sign and the quadrant calculation. At infinity all its functions and derivatives through any specified fixed order decay exponentially. At zero they have power and log expansions to any required fixed order with scaled differentiated remainders, with no powers below $-\mu$. In particular the normal derivatives on the scaled straight sides are bounded by
$C r^{-\mu-1}(1+|\log r|)^C$ near zero, also after any specified number of $r\partial_r$ derivatives. These estimates and (SK.3) are uniform on the translation rectangle under the corresponding fixed background bounds.

To construct the list, solve successively
$$
     (\Delta_Z-1)V_j=-\sum_{i=1}^j\mathcal L_i V_{j-i}.           \tag{SK.4}
$$
At $j=0$ start with the specified leading harmonic and at $j>0$ add no initial singular harmonic. At each step the forcing separates into finitely many radial-angular functions of $Z$ and coefficients depending only on $\theta$. Here are details of the scalar solve on the infinite quadrant. Remove the singular terms of the forcing near zero by the ordinary power-log recurrence for $\Delta_Z$. At degree $v$ the angular operator is $\partial_\phi^2+v^2$ on the zero-side interval. On the sine kernel, when present, use the primitive for $2v\partial_{\log r}+\partial_{\log r}^2$ with zero constant. There is no kernel at $v=0$. On its complement invert the angular operator down the finite log polynomial, as in E. The mass term $-1$ feeds only later orders. For $j=0$ do this on the residual of the leading term. For $j>0$ (SK.1) shows the required degrees are strictly greater than $-\mu$. Continue until the remaining forcing is $L^2$ near zero, and cut off the subtracted terms there. Solve for the regular part in $H^1_0$ on the infinite quadrant by the coercive form for $-\Delta_Z+1$. Forcings at infinity are exponentially decaying by induction. The regular solution has an exponentially weighted energy estimate: test with its conjugate times $e^{2\alpha\min(r,R)}$ for small fixed positive $\alpha$, absorb the derivative of the weight by the energy and let $R$ increase. Ordinary interior and flat-side estimates on unit boxes give exponential bounds for the fixed derivatives, with the rate reduced if necessary. The use of a cutoff in the initial subtraction and the coercive inverse specifies linear choices throughout.

For the expansion of this regular part one can continue the same formal subtraction to any needed order, taking more terms in the preceding forcings. All terms further subtracted can be taken of positive degree. To see the remainder estimate, after cutting off near zero write the equation in the log radius with leading part $\partial_{\log r}^2+\partial_\phi^2$ and a factor $r^2$ for the mass and forcing. The energy solution starts on the unweighted strip by the angular Poincaré inequality. The Dirichlet sine expansion and the half-integer weight shifts of E extract the positive free degrees, adding the just computed particular powers and logs at each step. In detail a single sine component of frequency $2h$ is inverted by the exponential kernel of $(\partial_{\log r}^2-4h^2)$, with the crossed pole yielding the homogeneous power. Away from the integral exponents the weighted strip estimates are uniform over the frequencies, as in E, and local estimates on enlarged annuli supply scaled derivative bounds up to the faces. The forcing here has exactly these finite expansions with differentiated remainders by the induction in (SK.4). This proves the claims at zero. The construction uses only a finite list at fixed orders, since the coefficient multiplications and differentiations in (SK.4) are finite and the quadrant inverse at each step is independent of the angular coefficients.

In (SK.1) applied to (SK.2) all terms through $K^{-J}$ cancel where the cutoff is one. For $i+j\ge J+1$ the forcing $\mathcal L_i V_j$ is square integrable at zero. Indeed the singular powers of $V_j$ start no earlier than $\min(j-\mu,2)$ by the same induction and the first positive free frequency two. Thus the worst resulting degree is at least $\min(i+j-\mu-2,i)$ for $i\ge1$, and the discarded Taylor remainders have the corresponding bound. At infinity the fixed polynomial factors times exponential decay are harmless. The physical prefactor $K^{\mu+2}$, the first omitted power $K^{-J-1}$ and the $L^2$ rescaling $K^{-1}$ give (SK.3). Differentiations of $\chi$ cost less than every fixed inverse power by exponential decay.

## SK2. Pairing against a difference of two shapes

The comparison in SR is made for two scalar directions whose difference $H$ has all signed jets through a large fixed order zero. Take that order at least $m+4$. Both are multiplied by $e^{in\theta}$ and are compact in the translated core for the present computation. Use the difference of their actual Eulerian responses $Y_*$, for one component at a time. The physical retuning is included. The interior equation is homogeneous and its two boundary values are products of $H(\pm x)e^{in\theta}$ with the actual pressure and the smooth scalar velocity factor. In this paragraph $x$ denotes $|\xi|$ and the choice of sign accounts for the buried or the exposed ray. It is not the physical axial coordinate. Use the real angular variation before complex continuation, as in ST3.

Pair $\Psi$ of (SK.2) against this field by the bilinear Green identity on the sector outside a small circle in the fixed chart. The two ray integrals converge absolutely at zero. Besides the bulk term of size at most
$$
                      C_J K^{\mu-J}\|Y_*\|_{L^2},                 \tag{SK.5}
$$
the resulting identity has a nonzero fixed multiple of $\widehat{\dot y_\mu}(k)$ and terms involving only the lower degree responses. Indeed the difference graph jets vanish to the required order and the fixed-coordinate expansion of $Y_*$ is obtained by varying the free data only through degree $\mu$. This uses the moving-chart derivative argument of K3. In the $(S,T)$ coordinates the change of normalization is triangular with the identity on its top harmonic, since the chart has identity first jet. On the inner cylinder, the constant from the leading test and the free degree-$\mu$ term is $-(\mu\pi/2)\int e^{-ik\theta}\dot y_\mu\,d\theta$ for the pairing convention of K3. The density and leading transverse matrix equal their ordinary quadrant values at zero. Other terms of total degree zero use only lower free derivatives after variation. Potential negative powers or log divergences cannot change this identity of constant terms, since the exact bulk and arm integrals have limits. The lower terms are angular integrals against $e^{-ik\theta}$ of finite differential expressions in the lower responses multiplied by background coefficients. Their orders and powers of $K$ are bounded by a constant depending on $m$ **independently of $J$**, with $J\ge m+3$. Indeed only test degrees $\le-2$ can enter this calculation for the degree-two start. By SK1 those are already fixed by the first $m$ recursions. The factors $\log K$ from the substitution $\log r=\log K+\log |(S,T)|$ cost fixed powers as well. On a translated chart the same conclusion holds for the coefficients there, with uniform bounds on the multiplying functions.

We record the form of the two ray integrals. A tangential derivative of the zero test vanishes on the ray, so only the scaled normal derivative of $V_j$ is needed. The remaining coefficient, including pressure, density and the scalar velocity factor, has a finite expansion in $x$ starting at degree one by E and the wall charts. Thus, up to an error controlled below, each contribution is a finite sum of angular coefficients paired against $e^{i(n-k)\theta}$ times
$$
 K^{\mu+1-j}
       \int_0^\infty H(\pm x)\,
              x^v(\log x)^p\,D_j(Kx)\,dx,
                  \qquad v\ge1,\quad p\ge0.                      \tag{SK.6}
$$
Here $D_j$ is one of the scaled side derivatives of the universal functions in SK1, for the sign of $k$ in use. Constants, signs and angular coefficients in front of these expressions can be different for the two rays and the two problems. We will match every radial integral individually. The cutoff at a fixed positive radius in (SK.2) makes only rapidly small errors for a profile bounded by a polynomial in $|n|$ in the range $K\asymp |n|$. If the expansion is kept up to a remainder $O(x^L)$ with $L>\mu$, that error has bound
$$
               C_{L,J} K^{\mu-L} \|H\|_\infty
                                                                  \tag{SK.7}
$$
by integration in $Kx$, with all angular factors bounded. The E estimates yield this bound by keeping sufficiently many terms. At a translated argument the known oscillatory amplitude also costs the factor $|e^{in\lambda}|$. Equations (SK.5)–(SK.7) concern the true domains. The exponential decay of the test takes place in the two-dimensional scaled transverse variables, with angular frequency included through (SK.1), not in a postulated decay of the physical field.
