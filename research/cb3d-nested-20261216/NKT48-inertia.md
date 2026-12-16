# NKT48-3. Exact inertia of the entire translate span and the leading negative value

Retain the unrestricted physical shell mode of NKT48-1 and the Hilbert space $\mathcal W_\epsilon$ of NKT48-2. Write
\[
 \mathcal E(w,v)=\int_{\mathbb R^3}(\nabla\bar w\cdot\nabla v-k^2\bar w v),
 \quad M=\int_\Omega |u|^2,\qquad
             P_*=\sum_{D=A,B}\int_{\Gamma_D}|q_D|^2\,dS .
\]
For each sufficiently small $\epsilon>0$ the form on this closed span has negative index exactly one and nullity zero. Its first volume Rayleigh value satisfies
\[
        \inf_{w\ne0}\frac{\mathcal E(w,w)}{\|w\|^2}
                         =-\epsilon\,\frac{P_*}{2M}+o(\epsilon).     \tag{1}
\]
The whole plane-null hyperplane is positive with volume cost of order $1/\epsilon$ by NKT48-2. There is no convexity or spectral multiplicity assumption. These conclusions include the true plane and genuine mixed cases.

## 1. The actual spherical cosine pulse

Let $D_x=-i\nabla$ on space, $C_t=\cos(t|D_x|)$. Then $C_t u\in\mathcal W_t$: the multiplier is the derivative in $t$ of $t j_0(t|\xi|)$, so left difference quotients of the spherical averages converge in $H^1$ by the bound one on the differentiated multiplier. For the full shell
\[
 C_t u-\cos(kt)u=
       -\int_0^t r\cos(k(t-r))\,\sigma_r*(Q_B-Q_A)\,dr,              \tag{2}
\]
using the exact wave equation for the difference with zero initial Cauchy data, or the scalar Fourier formula. The trace calculation may be made by integrating first in $r$: the kernel is $1_{|x|<t}\cos(k(t-|x|))/(4\pi |x|)$, continuous as a single-layer integral of the smooth density near either sheet for all sufficiently small fixed $t$. Indeed the near-diagonal singularity is uniformly integrable on smooth local graphs, and the cutoff sphere meets the sheet transversely for evaluations sufficiently near the sheet by the same polar coordinates as in NKT48-2. Thus (2) gives the actual $H^1$ trace there.

For $s_B=1,s_A=-1$, on $\Gamma_D$ and $t$ below the clearance, (2) reads
\[
                   C_t u=-s_D(t/2)q_D+O(t^3).
\]
To check the sharper error, at a sheet point the squared tangent-polar distance differs from $l^2$ by $O(l^4)$ with derivative error $O(l^3)$. The area factor is $1+O(l^2)$ and the linear term of the density cancels on angular integration. The factor $\cos(k(t-r))$ differs from one by $O(t^2)$. The formula also follows with $O(t^2)$ error from NKT48-2, which would suffice here. By selfadjointness, commutation and $C_t^2=(I+C_{2t})/2$,
\[
            \mathcal E(C_tu,C_tu)=
             \tfrac12\langle Q_B-Q_A,C_{2t}u\rangle
                      =-t\,P_*/2+O(t^3) .                           \tag{3}
\]
The pairing writes conjugation on the measure. The supports allow both integrals to be separated for $2t$ within the clearance. Thus there is a negative direction in the closed span, with the upper bound in (1) by $C_tu\to u$.

## 2. Collars at the true scale and the exact carrier

On the kernel of $c(w)=\hat\eta(kd)$ the energy is at least $(1-O(\epsilon))\|\nabla w\|^2$ by NKT48-2. Since $c(u)=1$, this gives negative index at most one. Relative to the gradient Hilbert product the form is identity minus compact by Rellich on a fixed ball. Alternatively complete the square using the coercive hyperplane. Its Schur complement is one-dimensional and strictly negative by (3), so there is no null space of the form. The existence of individual isotropic vectors, such as $u$, is consistent with this nondegeneracy.

For a vector with negative energy normalize $c(w)=1$ and write $w=u+v$, $v\in\mathcal W_\epsilon^0$. Then
\[
        \mathcal E(u,v)=\sum_D s_D\int_{\Gamma_D}\bar q_D v,\qquad
       |\mathcal E(u,v)|\le C\sqrt\epsilon\,\|\nabla v\|.
\]
Indeed $v$ vanishes at the parallel face at distance $\epsilon$ on the nonshell side, so integration on normals gives the bound at the wall. Thus $\|\nabla v\|=O(\sqrt\epsilon)$ and $\|v\|=O(\epsilon)$ uniformly. Along any sequence going to zero pass to a subsequence where $a_\epsilon(v/\sqrt\epsilon)\to a$. Then $v/\epsilon\to L_a u$ in volume, and its inside parallel trace at distance $\epsilon$ converges weakly to $-l_D$ with $l_D=(a\cdot n_D)q_D$ by NKT48-2. Its trace on the original wall is also bounded in $L^2$ by the same normal estimate. Write $b_D$ for a subsequential weak limit there.

Cauchy–Schwarz **separately on the two halves** of each collar and weak lower semicontinuity give
\[
   \liminf\frac{\mathcal E(w,w)}{\epsilon}
       \ \ge\ \sum_D\int_{\Gamma_D}
        \left(|b_D|^2+|b_D+l_D|^2+2s_D\Re(\bar q_D b_D)\right).
\]
Here the $v$ mass contributes $o(1)$ and the energy of $u$ is zero. Completing the square bounds the right side below by
\[
       \sum_D\int_{\Gamma_D}
          \left(\tfrac12 |l_D|^2-\tfrac12 |q_D|^2
                                  -s_D\Re(\bar q_D l_D)\right)
                    =T(a)-P_*/2 .                                   \tag{4}
\]
The last equality uses the true translation Rellich identity
$\sum_D s_D\int_{\Gamma_D}n_D|q_D|^2=0$, obtained by Green pairing the shell mode with each of its spatial derivatives in the shell. The denominator tends to $M$. This proves (1). In particular a normalized carrier sequence attaining the coefficient of (1) must have $a=0$ for every subsequential limit, and $b_D=-s_D q_D/2$.

These are physical, complete-wall calculations with the cusp retained. The undifferentiated carrier creates one genuine negative direction, irrespective of the chosen $d$. Hence the requirement that this negative index be one on the entire translation span cannot eliminate a match. It already holds for every strict-shell mode, including the mixed state of R998 and the nonmatching cavities of N225. The sharp first coefficient depends on the actual pressure, not directly on its incident decomposition.
