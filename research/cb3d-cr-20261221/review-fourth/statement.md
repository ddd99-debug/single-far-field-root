In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Write $\Phi=-\Im\operatorname{tr} V$. Prove Theorem U in the final chapters U1–U12, including all the preliminary proofs from the distinct N and V geometry, Z and the other sections that are actually used. The aperture argument features a new reference layer, its own interior doublet, and the different sequence of large envelopes of U2. In particular the triple from F through N is not to be asserted for the new domains. Verify each limit for the actual two fields, full pressures, interior room and original unit incidence. Here (NC1) for the graph means the bounded holomorphic extension under the (S1) bounds as in V. No exact equality in the open face, no limit geometry within the class and no CB counterexample is asserted.

Use the entire proof of U, RA and MV in their respective chapters below with all their actual premises. In RA and wherever RI5 is used, RV later in the manuscript supersedes all former instructions on the scalar kernel slots. All increments must use these projections. Omit any optional extensions not needed for the theorems being proved. The common conventions in OM1–2 give the low jets referred to in RC as NS1–2. 
Use only the radius-twelve option. Prove the following RK obstruction and RY physical selection with their precise quantifiers, including all dependencies they actually use from the preceding chapters. Use OM1–OM5, RC, the LG profile formulas and RG1 as preliminary estimates. Use RD only as far as RY needs its construction and estimates, not as a separate theorem to be proved here. No RF theorem is asserted. The named leading RF functional for comparison is $4\int(\int xRdx)\zeta\,d\sigma+\frac23\int(\int x^3 Fdx)\omega\zeta' d\sigma$ on real smooth angular tests. No claim is made for arbitrary moving profiles or exact equality.
# A fourth-order obstruction when the angular diagonal disappears

## RK1. Statement on actual RC responses

Use the MV2 initial sequence and notation of RC, OM, RD, with $G_1>0$, and write $[v,w]=v_1w_2-v_2w_1$ for real pairs, extended bilinearly on transformed components. We use the two physical phases in one fixed rotated basis. In this chapter the leading angular diagonal of the carrier tensor is **zero**. The pointwise tensor inequality at the next powers still constrains the actual transverse signal.

Fix $D>4$, $\eta=a^D$, $x=r/\eta$, $y=\log x$, and $t=\eta^{B_*}$ with sufficiently large fixed $B_*$. The same statements hold for a range between two such fixed powers with uniform hypotheses. Use the true normal and area and recomputed pressure and impedance as in MV. Impose the following specific hypotheses on a sequence of real motions.

* The MV4–5 uniform comparisons hold on the original cut and all exposed heights in the indicated low neighborhood. The height ball can be made smaller by increasing its fixed power of $a$. As in RC the exposed change keeps the intersection fixed. In every fixed compact $y$ interval in a fixed subcone about $\phi_o=\pi/2$, the change of the weighted intersection total before the exposed motion equals $t\eta V_\eta+o(t\eta^5)$ through values and first derivatives there. This is required locally uniformly, with physical or scaled first derivatives. Here $V_\eta$ is a genuine weighted homogeneous Helmholtz response on the old sector $r<c a$, bounded in (OM.5), with equal side values $f_\eta$. It is sufficient to have (RC.4) with $N=12$, the norm bound (RD.21) and the bounded side lift of RD7. In this case $V_\eta=\widetilde W/(t\eta)$, and use interior ball estimates away from the local terms.
* The side values, extended by zero above the tube, have an expansion through $\eta^4$ with remainder $o(\eta^4)$ in $L^2(dy\,d\sigma)$. Denote the coefficients by $f_j$, $0\le j\le4$. They are the following real-pair coefficients from (RC.3). Use the common Taylor comparison of RD2, writing $P(r)=p_I/r$ and $N(r)=-p_\Sigma/r$ as series through degree four in $r$. Let $P_{(1)}$ denote the first component and $\mu=P_{(2)}/P_{(1)}$. In particular
$$
  P_0=N_0=G,\qquad P_1=N_1=0,\qquad
  P_2=N_2=-\mathcal L G/12,\qquad P_3=-N_3=\mathcal B G .         \tag{RK.1}
$$
Subscripts without parentheses on $P,N$ are series indices, unrelated to the names of ordinary heights in RD. The smooth fourth coefficients need not be evaluated. Use real smooth rapidly decreasing profiles in the sense of LG2 for every coefficient in
$$
  F_\eta=\sum_{j=0}^4\eta^j F^{[j]},\quad
  X_\eta=X+\eta X^{[1]}+\eta^2 X^{[2]},\quad
  U_\eta=U+\eta U^{[1]}+\eta^2 U^{[2]},\quad
  D_{1,\eta}=\eta^2 D^{[2]} .
$$
We abbreviate $F^{[0]}=F$. Formally put $r=\eta x$ and set
$$
    T_\eta=\begin{pmatrix}X_\eta&rU_\eta\\rU_\eta&D_{1,\eta}\end{pmatrix}.
$$
The $f_j$ are the coefficients through $\eta^4$ of
$$
  P(r) F_\eta+
    i\,\frac{\eta}{H_{\rm gr} r P_{(1)}(r)}
          \operatorname{div}_{r,\sigma}
            \left(r^2 P_{(1)}(r)^2 T_\eta \nabla_{r,\sigma}\mu(r)\right).
                                                               \tag{RK.2}
$$
Here $i$ times a real number means the second-coordinate vector, $\partial_r=r^{-1}\partial_y$ acts also on profiles, and $H_{\rm gr}=1+O(r^4)$ is the RC graph factor, irrelevant at these orders. The expression in (RK.2) is just division of (RC.3) by $t\eta$, with ordinary real height $-t F_\eta/x$.
* At every fixed $(x,\sigma)$ the tensor entries $X_\eta,U_\eta,D_{1,\eta}$ are the corresponding expansions through order two up to $o(\eta^2)$ of entries of actual tensors with nonnegative diagonals and $|r U_{\rm act}|\le\sqrt{X_{\rm act}D_{1,\rm act}}$. This is only pointwise in the expansion variables. We require no bound on $|U|/\sqrt{X}$ independent of radius.

Write $b_*$ for a simple zero of $\omega=\Im(\bar G G')$, with prime denoting physical arclength derivative. The name $b_*$ here is an angular location.

**Theorem RK.** If along any subsequence some allowed exposed graphs satisfy $\Phi_{\rm new}(h)=o(t^2\eta^{11})$, then at every simple zero $b_*$ one has, identically in $x$,
$$
      F=F'=F''=F^{[1]}=0,\qquad
      X=X^{[1]}=X^{[2]}=U=0,
 \qquad
   U'=\frac{X''}{12},\qquad D^{[2]}=\frac{x^2 X''}{72}.           \tag{RK.3}
$$
In particular if $F=\omega^2 f(x)$ with $f$ not identically zero, then for sufficiently late members and **all** the allowed graphs
$$
                       \Phi_{\rm new}(h)\ge c t^2\eta^{11}.        \tag{RK.4}
$$
The quantifier is over a fixed expansion with the stated error control. RY below realizes such a choice with the matching upper order. This test neither assumes that all ordinary moments vanish nor replaces physical values by a chosen truncation of a radiation map.

# A physical vanishing-angular-diagonal family with a sharp fourth-order loss

## RY1. Result

Use the same actual MV2 initial members as in RD, the same angular selection, and $\eta=a^D$ with any fixed $D>4$. Use $t=\eta^{B_*}$ with sufficiently large fixed exponent for each prescribed finite set of small graph costs. We give real motions of the two buried arms and real variations of the exposed normal height. The leading tensor has $D_1=0$, $X\not\equiv0$ and its physical angular entry starts at $\eta^2$. The two leading inputs $F,R$ are both nonzero. The full projected profiles at orders two and three cancel and the leading $-2$ test of (RF.2) is zero. Nevertheless on the finite legal motions
$$
        \Phi_{\rm new}(0)\asymp t^2\eta^3,\qquad
       \inf_{h}\Phi_{\rm new}(h)\asymp t^2\eta^{11}.              \tag{RY.1}
$$
The infimum is over the MV4 low neighborhood with the fixed power sufficiently large as in RK, using true pressure, area and impedance at every height. An explicit real height with costs as in (RD.1) attains the upper order. The lower bound is for **every** height in the neighborhood, including non-symmetric ones under $J$. The construction uses one prescribed wave and the actual radiation condition with no effort to preserve the original doublet after the changes. There is no prescribed nonzero observation on the exposed face.

