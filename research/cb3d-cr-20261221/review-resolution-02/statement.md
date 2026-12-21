Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Write $\gamma$ for trace on $\Sigma$. For real bounded symmetric $R,H$ on $L^2(\Sigma;\mathbb R)$ acting by complex linearity, $C=R+iH$, $H\ge c\,\mathrm{Id}$ with $c>0$, define
$$
 (\Delta+1)v_j=0\text{ in }Q,\quad v_j|_I=0,\quad
 (\partial_\nu+C\gamma)v_j=g_j\text{ on }\Sigma,\qquad
 V_{ij}=\int_\Sigma g_i\gamma v_j,\quad \Phi=-\Im\mathrm{tr}\,V .
$$
Use well-posedness, independence of the two real inputs, $V^t=V$, $-\Im V\ge0$ and $\Phi=0$ exactly for equality of the two complete complex far fields, without restrictions on multiplicity. 
In the work below prove the well-posedness, positivity, equivalence and rescaling as inputs, then HR1–HR7, including the comparison and accumulation assertions. The HR comparison uses the actual physical loss. The hypotheses of the conditional theorem are not claimed to be realized. No general uniqueness claim. The attached physical preliminaries stop before any shape differentiation.
# Resolving a descending sequence of buried walls from the actual Robin losses

## HR1. A sufficient high-frequency budget and its converse obstruction

This result concerns a single fixed envelope $O$ throughout. It uses the real three-dimensional equations and the true Robin losses at the endpoints. No seam equations, spectral restrictions on the room, slope condition or path between endpoints are assumed. The result pays the higher-order costs of a sequence **if** one obtains small physical losses within the indicated frequency budget. It does not produce that sequence.

Use physical units $k=1$, $p=e^{iz}$ and the one-room mirror setting of the question. Fix a legal smooth starting geometry $A_0,MA_0$. Write the full smooth wall $S_0=\partial A_0$ as the buried face $I_0$, exposed face $M\Sigma$ and common seam $\Gamma$. Use scalar graphs
$$
                P\longmapsto P+h(P)n_0(P),\qquad P\in S_0
$$
in a fixed smooth tube, with $n_0$ pointing into the fluid and $h=0$ on $M\Sigma$. Use only smooth real $h$. Take a sufficiently small fixed closed $C^1$ graph ball inside a larger safe tube of legal graphs with the same envelope, and assume
$$
                            \|h\|_{C^2}\le K.                     \tag{HR.1}
$$
The ball can be chosen before the higher norms. Indeed on a collar of the seam the amplitude is at most the $C^1$ size times distance on the wall to the seam. Transversality bounds from below the distances of the original buried points to the test face and to the reflection plane by positive multiples of that distance. Off the collar the corresponding margins are positive by compactness. Small graphs therefore stay buried on the same side and keep the complete wall embedded. The graph motion extends by a cutoff to a diffeomorphism on the original material and its exterior. It can also be extended bi-Lipschitzly in the room, fixing $\Sigma$. In normal coordinates $(P,t)$ near the rim cut the added displacement off at $|t|$ a small multiple of distance from $P$ to the seam on the buried side, leaving it zero on the other side. Its Lipschitz norm is small by the amplitude bound. The construction extends over the rest of the compact face by a fixed cutoff. Thus the partition and connectedness persist, with a common ball of positive volume in the room. The same geometric statements hold in the $C^1$ closure with the corresponding boundary regularity.

Use impedances as in (1) of the question, bounded in operator norm with a common positive lower bound on the dissipative part. They may be the same at every step. Write $\Phi(h)$ for the actual loss, with the full exterior pressure $g$ for $O$ fixed. In this file $\log$ is natural.

**Summable motion from resolution.** Suppose a sequence in this graph ball satisfies (HR.1) and
$$
            \Phi(h_j)\le C e^{-c j},\qquad c>0,                    \tag{HR.2}
$$
including the case of repeated halving. For each integer $l\ge3$ define
$$
             p_l=\limsup_{j\to\infty}
                       \frac{\log(2+\|h_j\|_{C^l})}{\log(2+j)} .
$$
If
$$
                         \liminf_{l\to\infty} p_l/l<1,             \tag{HR.3}
$$
then for all fixed nonnegative integers $r,N$ one has
$$
             \|h_{j+1}-h_j\|_{C^r}\le C_{r,N}(1+j)^{-N}.           \tag{HR.4}
$$
In particular $\sum_j\|h_{j+1}-h_j\|_{C^r}<\infty$ at each fixed $r\ge0$ by taking $N>1$ in (HR.4). The smooth limit gives a genuine physical mirror match with positive symmetric difference. Starting on a sufficiently late tail makes the total payment in each fixed prescribed finite list of norms arbitrarily small. No finite $C^\infty$ radius is being charged simultaneously.

One instance of (HR.3) is a spatial resolution parameter $\Lambda_j\lesssim (1+j)^\kappa$, $\kappa<1$, with bounds $C_l\Lambda_j^{l-1}$ through each fixed derivative order. Frequencies here are described by derivative bounds, without imposing finite Fourier support. Conversely on a graph ball **without** any genuine smooth completion, an actual sequence satisfying (HR.1) and (HR.2) must have
$$
                         \liminf_{l\to\infty}p_l/l\ \ge\ 1 .       \tag{HR.5}
$$
This necessity concerns the same sequence, including all its higher derivatives. The result does not require $C^\infty$ compactness of the sequence as an input.

Even with only (HR.1), any sequence with $\Phi\to0$ converges in $C^1$ to a single $C^{1,1}$ physical completion in the closure. This completion need not a priori be smooth and cannot on that information alone be claimed as an original counterexample. There is at most one such completion in the closure. In particular if every $C^{1,1}$ completion is excluded, all the losses in this ball have a common positive lower bound.

