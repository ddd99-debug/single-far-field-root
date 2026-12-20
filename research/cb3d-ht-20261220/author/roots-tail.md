# The first unpaid evanescent mode on the two loaded ends

## An obstruction to correcting the actual pair by two real end displacements

This author calculation continues [roots-loaded.md](roots-loaded.md). It addresses the original single-plane three-dimensional CB test at $k=1$, $d=e_z$. Equations (G1)–(G34) refer to that manuscript. It gives no assertion of general uniqueness. Its purpose is to try to remove the actual leading defect, including both quadratures and all evanescent orders. We vary **both** ends of the comparison, not just the three spectral parameters.

Use the fixed aperture $C=C_{a,b}$, the two speeds $\beta_1=2\pi/a$, $\beta_2=\pi/a$, the extra depth $D=a$, $L=2ja+1$ and $M=L+D$. The width $a$ may be fixed sufficiently large in the initial choice of §3 of that manuscript. Put
\[
            \sigma=\sqrt{\lambda_{31}-1}=2\pi/a,\qquad
            e_L=e^{-\sigma L}.
\]
For large enough fixed $a$, $(3,1)$ is the unique first evanescent index. The next attenuation is strictly larger. The index $(3,1)$ is even in the narrow coordinate. We choose consistent signs of the wide modes with factor
$\sqrt{2/a}\sin(n\pi(1/2-x/a))$.

### Results

1. The positive comparison quantity $\Gamma_L$ in (G17) satisfies
\[
                       e_L^{-4}\Gamma_L\longrightarrow c_0>0 .    \tag{T1}
\]
Thus the actual far discrepancy on the final analytic family of that proof can be taken of exact order $e_L^2$, since its positive margin is preserved there.
2. Allow a real shallow graph $s=L+h_S(v)$ and a real deep graph $s=M+h_D(v)$, $v=(x,y)\in C$. In the first test impose only
\[
                       \|h_S\|_\infty+\|h_D\|_\infty\le C_0 e_L  \tag{T2}
\]
for a fixed constant $C_0$. The individual graphs can be smooth with arbitrarily large derivatives. In the deep pocket drive from the actual limiting mouth (G10) with the exterior map (G6). The trace of that solution on the proposed shallow graph has an $L^2(C,dv)$ norm at least $c(C_0)e_L$ for all sufficiently large $L$. The same estimate holds for the actual stepped spherical bodies of §§5–6 of the cited proof with these perturbed caps, provided $R$ is sufficiently large after $L$ and the centers are chosen by (G23). No extra incidence is introduced. For fixed choices of these graphs, smooth rounding sufficiently close to the stepped geometry retains the lower bound up to a fixed factor.
3. A second version covers perturbations tending to zero with **no relation to** $e_L$, when the two real profiles after removing their common translation and dividing by the remaining sup norm belong to a fixed precompact set of continuous functions. This includes arbitrary small retunings by a fixed finite smooth system on either cap. An exact matching sequence is impossible in this class. The obstruction is not a general result for larger, increasingly oscillatory controls, alterations to the entire length, or a change of the cross section.

## 1. A nonzero leading component in a particular real direction

With $f_\infty$ from (G11) define
\[
      c_k=\frac{\beta_k}{\sin\beta_k}(f_\infty)_k,\qquad
      p_+=c_1\psi_1+c_2\psi_2,\quad p_-=c_1\psi_1-c_2\psi_2 .
\]
These symbols $p_\pm$ are limiting conormal factors, unrelated to a change of incident plane. The two complex numbers $c_1,c_2$ are real-linearly independent. We need the stronger property that in
\[
        (1-e^{-2\sigma D})(f_\infty)_{31}
                                      =q_1 c_1+q_2 c_2,\qquad q_i\in\mathbb R ,
                                                                    \tag{T3}
\]
one has $q_1\ne0$.

To prove it, perform the same **one-time** width choice as in (G14). Use the normalized variables on $I^2$ there. For the third wide factor the limiting narrow equation differs from the first two only in its first diagonal entry, which is zero since $s_{31}\to0$. More precisely let $\mathcal D_\mu$ have first entry $\mu$ and higher entries $\sqrt{m^2-1}$. Let $v_\mu=(\mathcal D_\mu-\mathcal T_*)^{-1}1$, where $\mathcal T_*$ is the compressed one-dimensional operator of (G14). For $\mu=0$ invertibility follows either by the rotated coercive estimate of §3.1 there or by the Schur calculation below. Testing against each fixed product mode as there gives
\[
      (ab)^{-1/2}(f_\infty)_{n1}
              \ \longrightarrow\ -2i\,b_n (v_{\mu_n})_1,
       \qquad b_n=\int_I e^{iu} e_n(u)\,du,\quad
         (\mu_1,\mu_2,\mu_3)=(1,1,0).
\]
Here the auxiliary limit is $a\to\infty$. In particular $b_3$ is real and nonzero by integrating $-\sqrt2\cos(3\pi u)$ against $e^{iu}$, and $b_2/b_1$ is nonzero purely imaginary.

Eliminate the orthogonal complement of the first narrow mode in $\mathcal D_0-\mathcal T_*$. The high block is invertible by the real diagonal bound. Let $z$ have first coefficient one and make all high rows of $(\mathcal D_0-\mathcal T_*)z$ zero. Its first row is a scalar $\Lambda$, with
\[
        \Lambda=\langle(\mathcal D_0-\mathcal T_*)z,z\rangle,
                  \qquad \Re\Lambda\ge0,\qquad \Im\Lambda<0 .
\]
The strict sign follows from the one-dimensional version of (G7) since $z\ne0$ is compactly supported. Thus $(v_\mu)_1=C/(\mu+\Lambda)$ with the same numerator for $\mu=0,1$. It is nonzero by the proof following (G14). The ratio $(v_0)_1/(v_1)_1=1+1/\Lambda$ has strictly positive real part. Therefore $c_2/c_1$ tends to a nonzero imaginary number while $(f_\infty)_{31}/c_1$ has limit with nonzero real part. Since $\sigma D=2\pi$, (T3) has $q_1\ne0$ for every sufficiently large fixed $a$. Fix such a width.

The first evanescent response now also proves (T1). By the diagonal entries in §2.2,
\[
   e_L^{-2}(\mathcal D_M-\mathcal D_L)
                    \longrightarrow
        -2\sigma(1-e^{-2\sigma D})\,\Pi_{31}
                         \qquad\text{in }\mathcal L(X_C,X_C') ,
\]
where $\Pi_{31}$ is the mass projection. This is a norm limit because all other evanescent attenuations have a fixed gap from $\sigma$, with weights $s_{nm}/\sqrt{1+\lambda_{nm}}\le1$. Thus
\[
      (f_M-f_L)/e_L^2
           \longrightarrow 2\sigma(1-e^{-2\sigma D})(f_\infty)_{31}
                         (\mathcal D_\infty-\mathcal T)^{-1}\psi_{31}
                              \quad\text{in }X_C.
\]
The limit is nonzero by (T3), and applying (G7) proves (T1).

## 2. What an arbitrarily corrugated small end can transmit

Let $f$ be a mouth trace bounded in $X_C$. In the cylinder of length $M+h_D(v)$ compare the true solution with $u^0=\mathcal U_M(f)$ from (G8), continued a fixed small distance through $s=M$ by the same formula. First allow any $\delta\downarrow0$ and $\|h_D\|_\infty\le C_0\delta$. All constants below are uniform in the slopes of $h_D$ and in the growing length. At each fixed design take a smooth graph with the ordinary Lipschitz joins to the straight sides. The difference $v_L$ solves the homogeneous equation with zero data on the sides and the mouth and cap values
\[
                   g_D(x,y)=-u^0(x,y,M+h_D(x,y)).
\]
For a fixed small distance about $M$ the sum of high modes of $u^0$ is $O(e_L\|f\|_{X_C})$ in any fixed derivative norm, by the explicit exponentials and polynomial bounds for derivatives of the rectangle eigenfunctions. This uses the positive distance of order $L$ from the original mouth. In particular $\|g_D\|_\infty\le C\delta\|f\|_{X_C}$ since $u^0$ vanishes at $M$.

### 2.1. Splitting off a uniformly thin terminal layer

Cut at $s=M-c$ with $c=1/4$. In the last portion the axial length lies in $[c/2,2c]$ for all sufficiently small $\delta$. The operator $-\Delta-1$ with zero left data there is coercive by the one-dimensional Poincaré inequality. With zero cap data its derivative form at the cut, for incoming trace $z$ at the cut, is nonnegative: even the one-dimensional inequality with one endpoint free has first level at least $\pi^2/(4(2c)^2)>1$. It is bounded on $X_C$ independently of slopes. Indeed the extension from the cut may be supported in its first $c/3$ and the remaining problem is uniformly coercive.

Solve also on the thin portion with zero left data and the actual $g_D$ at the end. Admissible energy data are obtained from $-u^0$ times an axial cutoff that equals one near the end. This solution has uniform sup bound $C\|g_D\|_\infty$ by comparison of all real projections with a multiple of $\cos(s-(M-c))$, which stays positive. Its derivative at the cut has $X_C'$ norm at most $C\delta\|f\|_{X_C}$. For example in a fixed interval at the left end use odd reflection across the zero cut and the straight rectangular sides, including both reflections at a corner, and the interior derivative bound on fixed balls. The reflected fields solve weakly by the zero data.

On the long left portion with zero mouth data, the outward derivative form at $s=M-c$ has diagonal $\beta_k\cot(\beta_k(1-c))$ and $s_{nm}\coth(s_{nm}(M-c))$. These give a uniform positive lower bound on $X_C$ since $a$ is fixed. Equating derivatives at the cut by adding the two outward forms therefore gives a unique trace $z_L=v_L|_{s=M-c}$ satisfying
\[
                         \|z_L\|_{X_C}\le C\delta\|f\|_{X_C}.       \tag{T4}
\]
This proves existence and uniqueness of the cap correction and bounds the change of the entire mouth operator by $C\delta$ in $X_C\to X_C'$. Indeed the transfer from that cut back to the mouth for the left solution with zero mouth trace has multipliers $-\beta_k/\sin(\beta_k(M-c))$ and $-s_{nm}/\sinh(s_{nm}(M-c))$. The same argument applies to the short depth if it too is varied. In particular a true limiting half-space mouth driven by (G10) on the deep graph has
\[
                             f\longrightarrow f_\infty
                                      \quad\text{in }X_C           \tag{T5}
\]
by (G9), (G11) and perturbation of the inverse.

The cap correction divided by $\delta$ is bounded in energy on every bounded-length interior interval before the cut by (T4) and the scalar formulas. On the fixed straight portion up to $s=M-c/2$ the same is true by the thin-layer extension bound and the uniform sup bound for the solution with zero cut data. For the latter solution only a closed subinterval away from the cap is needed, with interior and reflected estimates there. On a slice at $s=M-3c/4$ the sup bound for $v_L/\delta$ follows by interior estimates and odd reflection in the sides. Between that slice and the end the same comparison with a positive cosine gives a uniform bound up to the moving cap. On any fixed closed subinterval strictly before the limiting end there are also uniform derivative bounds after the side reflections. This last assertion uses only the homogeneous equation on a slightly larger straight interval and its fixed local mass bound.

### 2.2. The limiting end datum is a real multiplier

Assume (T5). In coordinates measured back from the flat end, $\rho=M-s$, take a subsequential interior limit $V(v,\rho)$ of $v_L/\delta$ on $0<\rho<D+1$ using the preceding bounds. Near $\rho=0$ this limit is bounded. We claim that its weak trace at $\rho=0$ exists and has the form
\[
                            g(v)=p_-(v)\,H_D(v),
                      \qquad H_D\text{ real},\quad |H_D|\le C_0 . \tag{T6}
\]
If $h_D/\delta$ converges uniformly to a continuous function, that function is $H_D$.

On the moving boundary the values of $v_L/\delta$ are
$g_D/\delta=(h_D/\delta)p_-+o(1)$ uniformly. This follows from the derivative of (G8) at $M$, where the second low mode has the opposite sign at the extra depth, and the uniformly small high derivatives. Merely using weak convergence on the varying graph could lose the reality constraint. We instead use a local comparison in the physical thin region.

Fix a point $v_0$ strictly inside $C$ and a small fixed radius $r_0$ with the disk of this radius inside $C$. For any real projection of the complex field the boundary value in this disk is bounded above by the support value of the real segment $[-C_0,C_0]p_-(v_0)$ in that projection plus $O(r_0)+o(1)$. The same is true with the segment replaced by the single limiting value when there is uniform convergence of the scalar profiles, using its modulus of continuity. To transfer this estimate to the limiting trace, use local vertical coordinate $t=M+C_0\delta-s$ and the region above the graph $t=C_0\delta-h_D(v)$, below $t=r_0$ and inside the disk. In these coordinates
\[
              B(v,t)=|v-v_0|^2/r_0^2+4t/r_0-3t^2/r_0^2
\]
is nonnegative for $0\le t\le r_0$, at least one on the artificial sides and bottom $t=r_0$, and $(-\Delta-1)B=2/r_0^2-B$. Thus for sufficiently small $r_0$ a bounded constant upper estimate on the graph plus a fixed large multiple of $B$ is a supersolution, dominating the uniform interior sup bound at the other boundaries. Comparison is valid by thinness. Pass to the limit at $v=v_0$ and $0<\rho<r_0$, then let $\rho\downarrow0$ and $r_0\downarrow0$. The errors are uniform for $v_0$ in compact subsets of the interior and for any fixed unit real projection. It follows that every subsequential weak boundary limit lies in the asserted segment almost everywhere, using a countable dense set of projections and the uniform sup bound. Since $c_1,c_2$ are noncollinear and $\psi_1$ has no interior zero, $p_-$ does not vanish in the interior. This gives (T6).

For uniqueness of the weak trace, on every fixed interior slice sufficiently close to the end the limiting Fourier coefficients are the limits of the homogeneous scalar solutions in the entire straight portion, determined by the data at $\rho=c$ and zero at $s=0$. For the low modes and every high index they are
\[
   V_k(\rho)=V_k(c)
              \frac{\sin(\beta_k(M-\rho))}{\sin(\beta_k(M-c))},
       \qquad
   V_{nm}(\rho)=V_{nm}(c)e^{s_{nm}(c-\rho)} .
\]
In the first ratio the common integer periods cancel and it is independent of $j$. These formulas follow by solving on $0<s<M-\rho/2$ for each fixed $\rho>0$ once $\delta$ is small, or by modal evolution from a slice at the cut. No crossing of the rough cap is used. Each coefficient has a limit as $\rho\downarrow0$. Together with the sup bound and completeness this gives a unique weak mass trace. At the old short end $s=L$ the limit is therefore
\[
              V(v,D)=\mathcal Sg,\qquad
        \mathcal S=\operatorname{diag}
                    (1,-1,\ e^{-s_{nm}D}\text{ on high modes}).   \tag{T7}
\]
In particular the second real quadrature of the cap correction has not been treated as an independent control.

## 3. Why even two independently moving ends miss the leading mode

Take first $\delta=e_L$. Suppose the asserted lower bound fails, so along a sequence the deep solution at the shallow graph has mass $o(\delta)$ on $C$. We use the complete deep field $u^0+v_L$ with a mouth trace satisfying (T5). From (G8) evaluated at $s=L$,
\[
 \frac{u^0(\cdot,L)}{e_L}\ \longrightarrow\
              (1-e^{-2\sigma D})(f_\infty)_{31}\psi_{31},\qquad
                 \partial_s u^0(\cdot,L)\longrightarrow-p_+ .   \tag{T8}
\]
Indeed both low sine factors vanish exactly at this slice. The evanescent coefficient there is
$e^{-s_{nm}L}(1-e^{-2s_{nm}D})/(1-e^{-2s_{nm}M})$.
The first evanescent mode is simple and the rest have a fixed gap. The formulas and their derivative bounds are uniform around this interior slice. Thus after division by $\delta$, replacing $s=L$ by $s=L+h_S(v)$ contributes $-p_+(h_S/\delta)+o(1)$, and the change in $v_L/\delta$ is $o(1)$. Extract a weak limit $H_S$ of the real bounded scalars $h_S/\delta$. By (T6)–(T8) the vanishing trace would imply
\[
              p_+ H_S-\mathcal S(p_- H_D)
                                   =(q_1c_1+q_2c_2)\psi_{31}.     \tag{T9}
\]

This linear limiting identity has **no real solution**, even using the entire cross section. Write $u=\psi_1 H_S$, $v=\psi_1 H_D$ and
\[
              r(x)=\psi_2/\psi_1=2\cos(\pi(1/2-x/a)).
\]
The functions $u,v$ are real and square integrable. Splitting in the independent real coordinates $c_1,c_2$ gives
\[
         u-\mathcal S v=q_1\psi_{31},\qquad
         r u+\mathcal S(r v)=q_2\psi_{31}.
\]
Eliminate $u$. On each narrow index, multiplication by $r$ sends the wide sine mode of order $n$ to the sum of the two adjacent modes, with index zero omitted. Thus
\[
        (r\mathcal S+\mathcal S r)v=q_2\psi_{31}-q_1 r\psi_{31}.   \tag{T10}
\]
On narrow index one, the diagonal of $\mathcal S$ has entries
\[
       t_1=1,\qquad t_2=-1,\qquad
       t_n=e^{-\pi\sqrt{n^2-5}}\quad(n\ge3).
\]
Let $b_n=t_n+t_{n+1}$ in this paragraph. The tridiagonal off-diagonal coefficients are $b_n$ with $b_1=0$, $b_2<0$ and $b_3>b_4>\cdots>0$. Write $v_n$ for the corresponding components of $v$. Every even row $n\ge6$ says $b_{n-1}v_{n-1}+b_n v_{n+1}=0$. Square summability forces $v_5=0$, because otherwise the absolute values along the subsequent odd indices would increase. But the rows $2$ and $4$ now say
\[
                         b_2v_3=-q_1,\qquad b_3v_3=-q_1,
\]
contradicting (T3). It is the **whole tail** that forces this conflict. Solving only finitely many rows by allowing a growing last coefficient would miss it. This proves the positive lower bound relative to $e_L$ for (T2) by contradiction.

### 3.1. Other scales when the normalized directions are compact

Allow shifts tending uniformly to zero with no prescribed rate. Subtract their common average
\[
                   c_L=\frac1{2|C|}\int_C(h_D+h_S)
\]
from both and absorb it into the reference lengths $L,M$. All preceding limits are unchanged. The low cotangents now use the residual length $1+c_L\to1$, both low phase advances over $D$ are still exact integer multiples of $\pi$, and $e^{-\sigma (L+c_L)}/e_L\to1$. The limiting formulas only used their values as $c_L\to0$. Set $\delta$ equal to the maximum of $e_L$ and the two recentered sup norms. Along a subsequence $e_L/\delta\to \eta\in[0,1]$. If a residual were $o(\delta)$, the same argument would give (T9) with the right hand side multiplied by $\eta$. For $\eta>0$ the previous contradiction persists.

Suppose $\eta=0$ and the normalized recentered directions are precompact in uniform norm. Their effective limits are the actual uniform limits by §2.2. The only kernel of $r\mathcal S+\mathcal S r$ consists of multiples of $\psi_1$. Indeed on narrow index one the increasing-tail argument kills both parities beyond the entry $b_2$, and the second and third rows then force $v_3=v_2=0$, leaving $v_1$ free. On every other narrow index all diagonal entries are strictly positive decreasing exponentials of the wide frequency, so the first equation forces the second component to vanish and the alternating tail forces every remaining component to vanish. Hence $u=\mathcal S v=v$ and the two limiting controls are equal constants. The recentering makes the constant zero. This contradicts the retained unit sup norm. Consequently on any such compact family of normalized directions the residual even has a lower bound by a positive constant times $\delta$ for all sufficiently small perturbations and large $L$, in the sequential sense. In particular no fixed finite-dimensional choice of both small profiles closes this comparison. The step identifying the effective profile with the actual limit is only used in the compact-direction case.

## 4. An exponential lower bound on the true far response

The interior norm loss in reaching the aperture is not bounded below uniformly over all modes. Nevertheless the chain argument forces a **fixed finite block** of the complete mismatch to be nonzero, with the block size depending on the allowed amplitude $C_0$ or the compact-direction family. We derive its consequence for the actual radiated norm with the two-mouth exterior and the full tails.

### 4.1. Moving the mismatch away from both caps

Consider the two guide solutions at the **same** fixed mouth input $f\to f_\infty$. Let $z$ be their difference, deep minus short, on the cut $s=L-c$, $c=1/4$. In the recentered version use $L+c_L-c$ instead. By (T4) for both ends, the explicit high components of (G8) and propagation from the deep cut to the short cut,
\[
                                \|z\|_{X_C}\le C\delta .            \tag{T11}
\]
For any subsequence the normalized profiles have, after extraction, the effective limits of §2.2 for their two **separate** cap corrections. For the short cap replace $M$ by $L$ there, so the limiting end data have the form $p_+ H_S$. For the deep cap they are $p_- H_D$. On each fixed mode the normalized difference on the cut has limit
\[
       \mathcal S_c\left[\eta(q_1c_1+q_2c_2)\psi_{31}
                      +\mathcal S(p_- H_D)-p_+ H_S\right],        \tag{T12}
\]
where $\eta=e_L/\delta$ in the limit and
\[
   \mathcal S_c=\operatorname{diag}
       \left(\frac{\sin(\beta_k(1-c))}{\sin\beta_k}
                         \ (k=1,2),\quad e^{-s_{nm}c}\right).
\]
Indeed the two flat low modes with common input coincide before the short cap. For a high mode the flat difference at $L-c$, divided by $e^{-s_{nm}L}$, tends to $(1-e^{-2s_{nm}D})e^{-s_{nm}c} f_{nm}$ in the sense of the corresponding limit of $f_{nm}$. The two terminal contributions use exactly the scalar solution ratios in §2.2 evaluated at $c$ and $D+c$. The same formula holds on recentering since $c_L\to0$.

The operator $\mathcal S_c$ has no kernel. Thus if every finite mode of $z/\delta$ tended to zero along a sequence, (T12) would give the impossible equation in §3, including its compact-direction version when $\eta=0$. For the bounded-amplitude version here both normalized profiles are effective limits, but (T9) was contradicted for **all** such real profiles. Consequently there are a fixed number $s^\dagger>0$ and $c_1'>0$ such that
\[
             \|\Pi_{\le s^\dagger} z\|_{L^2(C)}\ge c_1'\delta     \tag{T13}
\]
for all sufficiently large lengths in the stated classes. Here the projection retains the two low modes and the evanescent modes with attenuation at most $s^\dagger$. It can be chosen with $s^\dagger$ equal to a positive attenuation. Otherwise, taking successively larger cutoffs and a tolerance tending to zero would give the forbidden sequence. This is a compactness consequence of the **infinite** chain, not a finite-rank assumption on the physical input.

For precision in the quantifiers on $f$, (T11)–(T13) apply uniformly for $f$ in any predetermined balls $\|f-f_\infty\|_{X_C}\le\epsilon_L\to0$. Equivalently, in applying them to a family of varying input data, it suffices that convergence to $f_\infty$ holds along every sequence in that family.

### 4.2. Transmission through the common straight part

Let $\mathcal D_{S,h_S},\mathcal D_{D,h_D}$ be the exact perturbed derivative forms on the same mouth. Set
\[
                       r=(\mathcal D_{S,h_S}
                                  -\mathcal D_{D,h_D})f .
\]
The difference field on the part before the cut has zero mouth trace and the cut trace $z$. Therefore its inward derivative at the mouth is $r$, with exact scalar factors
\[
     \frac{\beta_k}{\sin(\beta_k(L-c))}\quad(k=1,2),\qquad
     \frac{s_{nm}}{\sinh(s_{nm}(L-c))}\quad(\lambda_{nm}>1)
\]
multiplying the corresponding coefficients of $z$, with $L$ shifted by $c_L$ when recentered. The low denominators stay away from zero. By (T11) and (T13),
\[
      c_2'\delta e^{-s^\dagger L}\le\|r\|_{X_C'}\le C\delta,\qquad
      \|(I-\Pi_{\le s^\dagger})r\|_{X_C'}=o(\delta e^{-s^\dagger L}). \tag{T14}
\]
For the second estimate use the fixed gap from $s^\dagger$ to the next attenuation and $s_{nm}/\sqrt{1+\lambda_{nm}}\le1$. In particular the normalized directions $r/\|r\|_{X_C'}$ are precompact in dual norm with no zero limit.

In the flat problem with the actual input $q_*$ put $f=f_{\rm deep}$. The difference of the two physical traces is
\[
    f_{\rm deep}-f_{\rm short}
               =(\mathcal D_{S,h_S}-\mathcal T)^{-1} r .
\]
Since the inverse converges in norm to the invertible limit in (G11), the traces divided by $\|r\|_{X_C'}$ remain precompact with every limit nonzero. The strict aperture radiation form (G7) is then bounded below on those limits. Thus its square root on the trace difference is at least a constant times $\delta e^{-s^\dagger L}$. This argument is essential because (G7) by itself has no positive uniform coercivity over all evanescent traces.

### 4.3. Spherical placement with arbitrary individual cap slopes

Now use the real stepped bodies (G26), with the perturbed deep cap in the positive-$x$ mouth and the perturbed short cap in the opposite mouth. Interchange them by $T_0$ to give the second body, using the rotated coordinates for the profiles. The area Jacobians at the mouths and the true exterior derivative are those in (G28). The following choices of $R$ after each $L$ work uniformly in the cap slopes in (T2).

First compare the curved pocket forms with the flat forms at the same perturbed end. There is a fixed small $h_0>0$ such that for either nominal length $H=L,M$ the two plane-ended cylinders of lengths $H-h_0$ and $H+h_0$ have the same number of Dirichlet levels below one and avoid one. Indeed the only eligible transverse modes are the two low ones, and the arguments $\beta_k H$ are at residual phase $\beta_k$ modulo $\pi$. Take $h_0<1/2$. Every graph with $\|h\|_\infty<h_0$ lies between these cylinders as a domain, so the ordered levels stay a positive distance $\gamma_L$ from one by Dirichlet bracketing at this fixed $L$. In particular the inverse on the zero-trace energy space is bounded uniformly in the shape for this fixed length. To see it directly, in an orthonormal eigenbasis with levels $\nu_j$ the relative energy inverse norm is bounded by $\sup_j(1+\nu_j)/|1-\nu_j|$.

The metric in (G26) on this whole box differs from the flat metric by $O_L(1/R)$. The norms are compared on the **same** graph domain, with no flattening of a steep cap. A trace lift at the mouth supported within a fixed short distance of the mouth is bounded by the $X_C$ norm with no cap slope dependence. Thus the inverse perturbation argument in (G27) compares the two derivative forms in $X_C\to X_C'$ and the two solution operators in $X_C\to H^1$ with error at most $C_L/R$ uniform over the allowed caps. Choose $R\ge R_L$ sufficiently large that this error is at most $e^{-L^2}$, and take $R_L\to\infty$ with $R_L\ge L^2$. All individual surfaces used here can be smooth caps on stepped guides. Graphs are assumed to have the necessary ordinary Lipschitz corner joins, with no uniform bound on those constants.

The actual pair of sphere traces for the first body after removing $\zeta_R$ tends to $(f_\infty,f_\infty)$ along every sequence in these choices by (G23)–(G24), the comparison just proved, and the norm convergence of each flat derivative form to $\mathcal D_\infty$ from (T4) and (G9). To check the inverse, insert the fixed limiting vector into (G28). Its residual tends to zero, and the real part of the operator is uniformly coercive by the positive limiting diagonal and the sign of the sphere derivative. This also holds for the second body. Notice that no rate of global exterior convergence comparable with $e^{-s^\dagger L}$ is being required here. The identical operator on the sphere exterior will cancel exactly in the difference equation.

Subtract the two sphere equations. With $\mathbf f_A,\mathbf f_B$ the two normalized mouth vectors and $\mathbf D_A,\mathbf D_B$ the two diagonal curved-pocket forms,
\[
        (\mathbf D_B-J_R^*\mathcal T_R J_R)(\mathbf f_A-\mathbf f_B)
                                    =(\mathbf D_B-\mathbf D_A)\mathbf f_A
                                    =:\mathbf r_R .               \tag{T15}
\]
On each component of the right use (T14) for its actual input, with the sign switched on one component. The curved correction is at most $C e^{-L^2}$ in dual norm, negligible against $\delta e^{-s^\dagger L}$ since $\delta\ge e_L$. It follows that $\|\mathbf r_R\|\ge c\delta e^{-s^\dagger L}$ and its normalized directions are precompact with every limit nonzero. By (G24), uniform coercivity and the fixed-vector inverse comparison, the same holds for $(\mathbf f_A-\mathbf f_B)/\|\mathbf r_R\|$ with the limiting inverse $\left[(\mathcal D_\infty-\mathcal T)^{-1}\right]^{\oplus2}$. The two-mouth imaginary radiation form in (G30) tends to the sum of its strictly positive contributions on any nonzero limiting vector by (G7), (G24) and the uniform bounds. We conclude
\[
                  \|F_A-F_B\|_{L^2(S^2)}
                                 \ge c_3'\delta e^{-s^\dagger L}. \tag{T16}
\]
This lower bound is for the actual stepped spherical scatterers in the real unit-plane experiment. In (T2), $\delta=e_L$. In the compact-direction case use the recentered $\delta$ of §3.1. The estimate does not assert the sharp exponent of the unperturbed comparison.

The direct trace bound in the statement transfers to the same spherical bodies. In fact the deep solution pulled back at its actual mouth input differs from the flat solution by at most $C e^{-L^2}$ in energy, so also in $L^2(C,dv)$ at any graph $s=L+h_S(v)$. For the latter use the one-dimensional supremum estimate in $s$ on a fixed interior strip about $L$, followed by integration in $v$. There is no factor involving the slope because this is a lower estimate in the projected measure. The physical graph area density there is bounded below by a positive constant by the metric in (G26).

For each such fixed choice of $L,R,h_S,h_D$, the ordinary rounding and analytic approximation argument of §§7–8 in the loaded construction can retain, for example, half of (T16). For the direct trace bound one may first select a compact subset of the rectangle interior carrying at least half the squared lower estimate on the stepped graph. It lies strictly inside the deep fluid and away from the vertical sides. Sufficiently accurate rounding preserves this subset and its trace estimate by interior convergence. The rounding tolerance in this assertion can depend on the individual profiles and lengths. This is not a bound for all possible rounded geometries. For the specific small smooth tuning family of (G32) the estimates can instead be used uniformly in a compact parameter ball by the same sequential continuity argument as in that construction.

## 5. Remaining freedom

The tridiagonal obstruction uses the relative signs $1,-1$, the actual nonzero coefficient (T3), the rectangular multiplication identity and both unmodified straight sides up to the cap layer. The treatment of the fully oscillatory caps is at the natural scale (T2). If the scale is larger, the compactness of the normalized directions was used to prevent an unnoticed vanishing effective profile. Independent changes to the long sides, input correction in a different geometry, or larger noncompact cap directions are not ruled out. The conclusion is a quantitative negative test of this proposed repair, not the general half-turn assertion or the full CB question.
