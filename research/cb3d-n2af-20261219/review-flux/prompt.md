Run_id: 20261219T045725Z_14bf1a79e3c9. Statement: In the geometry of Lemmas 1 and 3 use the physical matching hypothesis that the coefficient-one plane $e^{iz}$ gives the same complete complex far fields for the two exterior Dirichlet problems with Sommerfeld outgoing corrections. For any N nonnegative $C_c^1(I^\circ)$ tests with supports separated from one another and from the endpoints by $\Delta>0$, put $K_1=\max_j\|\psi'_j\|_\infty$, $K_0=\max_j\|\psi_j\|_\infty$. It is impossible that all the following strict tests hold simultaneously, using the quantities in those lemmas:
\[
 T>M,\qquad T c_h>\sup_{|x|=S}|U_A|,\qquad
 J_0^*(P+B_0 M)/T<\Delta^2/4,
\]
\[
 \min_j\int_I\psi_j\lambda>
           K_1\sqrt{P E_0}+16 K_0 E_0/\Delta^2 .                     \tag{F3}
\]
In particular, for fixed housing, cuts, h and I with uniformly bounded sphere data and $r\downarrow0$, a matching sequence is impossible if for $L=1+\log(1/r)$ there are $T\to\infty$ with
\[
          M/T\to0,\qquad PT r^2 L^2\to0,\qquad (P+M)/(TL)\to0,
\]
and the left side of (F3) is uniformly positive for a fixed such list. The result holds independently of the shell spectrum and the real rank of the shell pressure transform.. Proof:
# Lemma 1. First passage in a weighted meridian

## statement
Use $k=1$ after scaling. Consider smooth bounded connected open materials $\bar A\subset B$ with compact connected embedded one-sided complete boundaries, connected own exteriors and rotational symmetry about the z-axis. Suppose the true Dirichlet total $U_A$ for the sole plane $e^{iz}$, with outgoing scattered part, vanishes on $\partial B$. Use the material exterior $G_A$ also for the meridian section when unambiguous. Let $v=\Re(cU_A)$ with $|c|=1$. Let h be fixed positive smooth for $\rho>0$, radial in the two transverse variables, satisfying
\[
 h\ge c_h>0,\qquad 0\le D h\le C_h,\quad D=\Delta_3+1,\qquad
 D h=0\quad(0<\rho<r_0),\quad h=\log(1/\rho)+O(1),\quad \rho h'\to-1.
\]
Take $I=[a,b]$, $Q=(0,r)\times(a,b)$ with $0<r<\min(r_0,1)$. The whole segment $S_r=\{r\}\times I$ is in $G_B$, and $\bar B$ contains a continuous meridian crossing from $z=a$ to $z=b$ in $0<\rho<r,\ z\in I$. Write
\[
 w=v/h,\quad A_0=\rho h^2,\quad \lambda(z)=A_0 w_\rho(r,z),\quad
 M=1+\sup_{S_r}|w|,\quad P=1+\int_I|\lambda|,\quad T>M .
\]
For entries with $\lambda>0$ follow the decreasing gradient of w from the open segment up to level $-3T$, first return to the segment, horizontal exit or breakdown of the regular trajectory in $G_A\cap Q$. With $\ell$ its traveled length, $\mathcal D$ the entries reaching the target regularly inside Q, and $\lambda_\pm=\max(\pm\lambda,0)$, one has
\[
 \int_{\lambda>0}\lambda\ell^2 dz\le E_0:=(3T+M)|I|\int_0^r A_0\,d\rho ,
\quad
 \int_I\psi\lambda\le\int_{\mathcal D}\psi\lambda_+ +\|\psi'\|_\infty\sqrt{P E_0}
 \quad (0\le\psi\in C_c^1(I^\circ)).                                  \tag{F1}
\]

## proof
All derivatives in the weighted identity are planar:
\[
 \operatorname{div}(A_0\nabla w)=-\rho v D h.
\]
This is zero on the free part of Q. Parametrize by $\dot X=-\nabla w/|\nabla w|^2$, so w decreases by the elapsed s. The initial velocity points strictly left. Use the open parameter domain $0<s<\tau(z)$ with the trajectory regular, above target and interior to the free rectangle for all positive times up to s. Openness follows by transversality initially and continuous dependence on compact interior pieces. Its map to the plane is injective. If two trajectories meet, following backwards from that point gives the same last entry at the right side, as no intervening boundary contact is allowed. A self-intersection is impossible by strict decrease. The velocity preserves the density $A_0|\nabla w|^2$ by the divergence identity. The initial transversal factor is $w_\rho/|\nabla w|^2$, hence
\[
            |\det \partial_{(z,s)}X|=\frac{\lambda(z)}{A_0(X)|\nabla w(X)|^2}.
\]
In particular the integral of $\lambda|\dot X|^2$ over the open domain is the integral of **$A_0$** on its image, bounded by the integral over Q. Since $\tau\le 3T+M$, Cauchy-Schwarz gives the first inequality. One can exhaust the open parameter set before taking the limit. The stopping time is measurable by openness and the endpoint and length are measurable by limits, for instance at $(1-1/j)\tau$ on finite length trajectories. Almost every entry for $\lambda_+dz$ has finite length and a unique terminal limit. Even convergence only at infinite ordinary gradient time is covered since the decrease time is bounded.

Interior critical endpoints have zero entering flux. On each simply connected small disk in the free rectangle there is a smooth stream primitive with differential
$-A_0 w_z\,d\rho+A_0 w_\rho\,dz$.
It is constant on trajectory pieces. Its critical values have measure zero by Sard. In the chart at any fixed interior time the derivative of the stream value with respect to the initial z has absolute value $\lambda(z)$ by the Jacobian. Use countably many disks, rational times in the terminal tails, and local inverse charts. This discards all such endpoints without requiring a global stream primitive. At the free right side use the same disks extending across that side. Tangencies, including critical contacts, give critical values of the stream restricted to the side, since its derivative there is $\lambda$. Sard in one dimension and the same countability argument discard them. The two right corners contribute at most individual stream values. All endpoints with height a or b may also simply be charged as horizontal exits.

An endpoint on $\partial A$ with interior height would have limiting $w=0$ by regularity. It would first have to cross $\partial B$ at an earlier time, also with value zero, impossible. An axis endpoint also has limit zero, since for each fixed material v is bounded up to its own wall on bounded sets. The continuous path to the axis with no earlier exit must meet the assumed bottom-to-top crossing of $\bar B$, by planar crossing separation in a rectangle. This holds for continuous paths by disjoint compact polygonal approximation in case of disjointness, followed by Jordan separation. The crossing stays a positive distance from the axis for this fixed configuration. Thus the path first meets $\partial B$ before its limiting endpoint, giving the same contradiction. The internal zero wall is in the open fluid and is traversed normally by the flow whenever encountered at a regular point. The actual flow uses $U_A$ throughout. Except for the discarded cases and horizontal exits, continuation of a regular trajectory now leaves exactly the target or a transverse return. The latter meets $\lambda<0$ by the outward velocity.

For a transverse first return with no earlier contact the return map $R:z\mapsto z'$ is locally smooth by the implicit function theorem. Initial and terminal transversality and compactness of the intervening interior path ensure this is still the first return locally. The Jacobian formula, evaluated with a variable terminal time (the added velocity term does not change the determinant), gives
\[
                      |\lambda(Rz)|\,|R'(z)|=\lambda(z).
\]
There is at most one returning entry for each output, by backward uniqueness up to first contact. Cover the return domain by countably many such charts and take successive measurable differences. Change of variables shows the transported flux is a submeasure of $\lambda_- dz$, regardless of holes, the number of branches or the unused outputs. Thus in the signed integral the return contribution is bounded above by $\int_{\rm ret}\lambda(z)(\psi(z)-\psi(Rz))\,dz$. The unused negative flux has nonpositive contribution. On horizontal exits use $\psi(a)=\psi(b)=0$. On these two disjoint classes the differences are bounded by $\|\psi'\|_\infty\ell$ and Cauchy-Schwarz gives (F1). The target term is retained with its original entry weight.

# Lemma 2. A short-return check

## statement
In a sufficiently small free neighborhood of $(r,0)$ in the preceding local equation, let $w=z B(\rho)$, $A_0 B'=1$ and $B(r)>0$. Then $\lambda=z$ and every sufficiently small positive entry z returns first at $-z$ when unobstructed and the negative target is fixed away from zero.

## proof
The divergence is zero. The stream is $z^2/2-\int_r^\rho A_0 B\,d\rho$. Along decreasing trajectories height strictly decreases since $B>0$. At starting height $z_0>0$ the stream equation gives
$\int_r^\rho A_0B=(z^2-z_0^2)/2$,
so the trajectory lies just left of the side for $|z|<z_0$, turns at height zero and exits at $-z_0$. The contact at entry zero itself has zero flux. The positive flux $z_0\,dz_0$ is precisely paired with the output. For symmetric tests it cancels locally and in general the difference uses $\psi(z_0)-\psi(-z_0)$. This local solution makes no claim about a physical wall.

# Lemma 3. Counting and a connecting level

## statement
Use the assumptions of Lemma 1. Take the ball of radius S centered at the origin containing both closed materials and $\bar Q$ on rotation strictly inside. Assume
\[
                  T c_h>\sup_{|x|=S}|U_A|.
\]
Define
\[
 V_S=4\pi S^3/3,\quad d_0=(1+2 C_h/c_h)^{-3/2},\quad
 H_0=\max(1,\lfloor V_S/d_0\rfloor),\quad m=\lfloor 8V_S\rfloor+4,
\quad N=H_0(m-1)+1,
\]
\[
 B_0=\iint_{\rho>0,\ \rho^2+z^2<S^2}\rho(h+C_h)D h\,d\rho dz,
 \qquad J_0^* = 2|I|\int_0^r A_0^{-1}\,d\rho .
\]
Suppose N regular target trajectories have starting heights mutually separated and separated from the endpoints of I by at least $\Delta>0$, and each has length $<\Delta/4$. Then
\[
                         \Delta^2/4\ \le\ J_0^*(P+B_0M)/T.          \tag{F2}
\]

## proof
By coarea in the positive-radius free rectangle and Sard in the entire open positive-radius meridian fluid, one can take $t\in(T,2T)$ with $-t$ a regular value and
\[
           \int_{Q\cap G_A\cap\{w=-t\}}\frac{dl}{A_0|\nabla w|}
                         \le J_0^*/T .
\]
Indeed the integral over t is at most $|I|\int_0^r A_0^{-1}d\rho$ by exhaustion off the critical set. This is the **reciprocal** weight. The factor two allows slack.

Consider the components of $\{w<-t\}$ containing the target points inside the open meridian half-disk of radius S in the own fluid. They cannot touch the circular cut, axis or own wall by the strict cut bound and the individual boundary limits. Each has rotational volume at least $d_0$. In fact on its rotation $Y=-v-t h$ is positive, vanishes on the boundary and has supremum $K\ge T c_h$ by the target. It satisfies $-\Delta_3Y=Y+t D h\le K+2T C_h$. The Newton potential of a constant $F\ge0$ on a region of volume V has supremum at most $F V^{2/3}$ by splitting the integral of $1/(4\pi |x-y|)$ at $V^{1/3}$ (constant $1/2+1/(4\pi)<1$). Comparison by the maximum principle gives $K\le(K+2T C_h)V^{2/3}$, proving the bound independently of T. Thus at most $H_0$ components occur. Select m entries ending in the same one.

Attach their first points at $-t$ to one another by an embedded finite tree inside that component except for these leaves, retaining small terminal continuations of their trajectories past $-t$. For example keep the arcs to the targets and join targets by polygonal paths in the open component. One can arrange finitely many crossings by general position with the finitely many compact smooth regular arcs (subdivide, perturb interior edges transversally and take short transverse attachments in disjoint small endpoint disks). Trim cycles and extraneous leaves while retaining the designated leaves, which have a short initial part without any other incident edge. No tree interior point can hit the earlier trajectories by the level inequality, or the full segment $S_r$ since $w>-t$ there. Attach those earlier arcs to form a tree with m leaves at distinct starts. They are disjoint by first passage, and all attach to the segment from the left.

For each pair of consecutive starts take the simple path in this tree and the intervening interval on $S_r$. They give a Jordan curve. On the sphere with infinity added choose its open side to the left locally along that interval. All other starts lie on the opposite side, since a detour just right of the vertical segment connects them to the right of the interval. Such a detour can be taken arbitrarily close, by compactness off the starts and transverse left attachments at them. No remaining tree branch enters the selected side, since it would end there at another start or return to the path, making a cycle. No other segment interval lies there either. The selected sides are therefore faces of the graph and are distinct, as the left of every other interval is on the opposite side of this curve. This argument allows the tree to go around the ends of the vertical segment.

Drop at most one unbounded face. Each remaining face lies in the positive-radius half-disk by convexity. The projection of the closed connected material A is connected and disjoint from the graph, hence can meet at most one face. Discard that face too. Among at least $m-3>8V_S$ faces of disjoint rotational volumes one has volume $V<1/8$. Denote it by G. Its closure is compactly in the positive-radius own fluid. On the boundary $w\le M$. The positive part of $v-Mh$ is bounded above by $M C_h$ there and throughout G: on its positivity set in the rotation it has zero boundary values, and the same Newton comparison gives for its supremum K
\[
                 K\le (K+M C_h)V^{2/3}.
\]
Thus $v_+\le M(h+C_h)$ in G. No bound on the negative part is used.

The level $w=-t$ in the closed face has just two boundary contacts, the points on the two trajectory attachments, each transverse because the initial tree leaves continue along those trajectories. The vertical edge lies above this level and the rest of the tree path below. By regularity and compactness the level is a compact smooth one-manifold with these boundary points, hence an arc joins them, possibly with additional disjoint circles. The boundary of the integration region $G\cap\{w>-t\}$ is piecewise smooth. Integrate the divergence identity there. The two trajectories carry no normal flux, the vertical interval has outward flux $\lambda$ and the level has outward flux $-A_0|\nabla w|$. Consequently
\[
 \int_{G\cap\{w=-t\}} A_0|\nabla w|\,dl
 \le P+ \iint_{G\cap\{w>-t\}}\rho v_+D h\,d\rho dz\le P+B_0 M.
\]
Here $B_0$ is finite on the fixed half-disk, including where h is constant.

The connecting arc starts and ends in Q at heights displaced by less than $\Delta/4$. It misses the axis and the right edge. It has length at least $\Delta/2$ in Q, by the separation if it stays there and by the endpoint margins if it first exits through a horizontal edge. Apply Cauchy-Schwarz to the arc portion in Q using the last bound and the reciprocal coarea bound. This proves (F2).

# Theorem. A finite signed-flux test for an actual interior zero wall

## statement
In the geometry of Lemmas 1 and 3 use the physical matching hypothesis that the coefficient-one plane $e^{iz}$ gives the same complete complex far fields for the two exterior Dirichlet problems with Sommerfeld outgoing corrections. For any N nonnegative $C_c^1(I^\circ)$ tests with supports separated from one another and from the endpoints by $\Delta>0$, put $K_1=\max_j\|\psi'_j\|_\infty$, $K_0=\max_j\|\psi_j\|_\infty$. It is impossible that all the following strict tests hold simultaneously, using the quantities in those lemmas:
\[
 T>M,\qquad T c_h>\sup_{|x|=S}|U_A|,\qquad
 J_0^*(P+B_0 M)/T<\Delta^2/4,
\]
\[
 \min_j\int_I\psi_j\lambda>
           K_1\sqrt{P E_0}+16 K_0 E_0/\Delta^2 .                     \tag{F3}
\]
In particular, for fixed housing, cuts, h and I with uniformly bounded sphere data and $r\downarrow0$, a matching sequence is impossible if for $L=1+\log(1/r)$ there are $T\to\infty$ with
\[
          M/T\to0,\qquad PT r^2 L^2\to0,\qquad (P+M)/(TL)\to0,
\]
and the left side of (F3) is uniformly positive for a fixed such list. The result holds independently of the shell spectrum and the real rank of the shell pressure transform.

## proof
Rellich and exterior continuation give equality outside B, so $U_A$ vanishes on the entire wall of B in its own open fluid. Lemma 1 applies. Target trajectories of length at least $\Delta/4$ have total entry flux at most $16 E_0/\Delta^2$ by the first bound in (F1). By the second bound and (F3) every support supplies a regular target trajectory shorter than this length, contradicting Lemma 3. In a sequence, $\int_0^r A_0=O(r^2L^2)$, $\int_0^r A_0^{-1}=O(1/L)$ by the given asymptotics. Thus $E_0=O(T r^2L^2)$, $P\ge1$ and all strict inequalities hold eventually. For two fixed admissible h one may take the larger required N and restrict to a sublist. A fixed enclosing sphere supplies the uniform bound for the prescribed experiment by the frozen exterior estimate R2467, part 1. The flux and counting arguments themselves only require the stated sphere bound and true zero traces.


Use AGENTS.md to verify the above proof for the statement.