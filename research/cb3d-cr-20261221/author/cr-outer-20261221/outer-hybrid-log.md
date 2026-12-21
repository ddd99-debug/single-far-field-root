# Logarithmic rows for one smooth wall and one chamber

## HB1. A half-plane singular test without repeated logs

Continue with HA. Write $z=p+iq$. Starting with $r^{-m}\sin(m\varphi)$ times $\psi$, the half-plane test through any fixed finite order is a sum of

* ordinary Laurent terms $z^i\bar z^j$ with at most one exponent negative,
* polynomials of **positive** degree times $\log z$ or $\log\bar z$, with arguments chosen continuously across the open half space.

Here and below each coefficient is a finite angular differential operator on $\psi$. For the induction, invert $4\partial_z\partial_{\bar z}$ term by term on the source from lower orders. One exponent $-1$ in the source yields a log with positive degree after integration. The two exponents cannot both be $-1$, and integration of a polynomial times one log requires no higher logarithm. On the signed graph $z=p+i h(-p,\theta)$ write
$$
             \log z=\log|p|+i\pi\,\mathbf1_{p<0}
                              +\log(1+i h(-p,\theta)/p)
$$
and use the conjugate formula for $\log\bar z$. The last terms have ordinary signed Taylor series. At degree $d>0$ first cancel the two log coefficients **separately** by harmonic multiples of $z^d\log z,\bar z^d\log\bar z$. This eliminates the argument jump too. Every remaining ordinary Laurent trace on the two rays has just one signed coefficient at a given degree. At nonzero degree $d$ remove it by a cosine of that degree, at zero by the constant. At negative degrees keep freedom to add sine multiples. All constructions can be real on real arguments. Truncating far enough and lifting the final trace errors as in K3 gives a test with zero traces and residual vanishing to any preassigned finite order, also after prescribed derivatives. In particular **there is no log through degree zero and no squared log at any degree**.

## HB2. Coincidences through degree zero

For the chamber singular tests $m=2,4,6$ choose the LM2 exchange parity $\tau_m(-1)^j$ at relative order $j$, where $\tau_m=(-1)^{m/2+1}$. In fact this choice works to all orders in the signed Taylor graph. At degree $i$ the coefficients of $q=h(-p)$ and $p=-h(q)$ have ratio $(-1)^{i+1}$, the relative order of that substitution is $i-1$, and the potential has the same alternating parity. At each stage the angular problem can thus be projected to the claimed parity. The relative first correction is zero.

There is no chamber log at a nonpositive degree in these three tests. At negative degrees the only possible even corrections are relative two, compatible by LM2, and relative four for $m=6$, compatible by $L_6=0$. At degree zero the angular Dirichlet problem is invertible, and no earlier logarithm occurs. For $m=2,6$ the zero-degree coefficient requires **no term linear in** $\varphi$. Indeed a particular inversion to this degree is Laurent by HB1, since a forced log needs positive degree. It may be projected to the exchange parity, which at zero here is symmetric. The remaining endpoint data agree and a constant suffices. For $m=4$ we make no corresponding assertion about $\varphi$.

Consequently for $m=2,6$ we take the half-plane and chamber tests **identical through degree zero**. To see this directly, a Laurent coefficient matching on the positive $p$ ray has the correct trace also across the negative $p$ ray, by signed substitution. At each negative degree the possible sine difference is free in the half plane. At zero the constant is fixed and the chamber uses no $\varphi$ term. For $m=4$ the same choice is available through degree $-1$. These are choices of triangular coordinates in HA3.

## HB3. The first half-plane logarithm for $m=2,6$

Let $A_m$ denote the operator multiplying $s\log s$ in $s\partial_q K_m^A[\psi]$ on the buried ray. With $\lambda=\sqrt2/4$, its highest differential terms are
$$
                  A_2\sim-\lambda Y,\qquad
                  A_6\sim-\lambda Y^3/640 .                     \tag{HB.1}
$$
Here $\sim$ means equality modulo strictly lower angular order. We supply the calculation because a free choice of the lower pole strengths would not suffice in this comparison.

At relative degree $j$ the angular order is at most $j$, and is even in its top possible power count $2\lfloor j/2\rfloor$ for terms obtained before differentiating coefficients. Each potential use adds at least two relative degrees and at most two angular derivatives. Geometry substitutions cost at least two degrees and add no derivatives. The only way to get order $m$ at relative degree $m+1$ is therefore to use the constant $Y$ and **one** insertion of $\sqrt2(p-q)Y$. Through degree zero the lower sine choices are determined by imposing the quadrant traces, with zero free quadrant sine at resonances of permitted parity unless a particular convention is specified. For the calculation at top order take at all negative-degree recursions the convention of direct Laurent inversion followed by harmonic trace correction, leaving no extra free quadrant sine in a compatible step. This convention commutes with exchange after projection. An extra free even sine would itself obey the same estimate at lower pole order. No odd sine is free in the quadrant.

The $q$ term gives no such logarithm. Under $p\mapsto-p$ it retains the antisymmetry of the initial even sine in the flat half plane. Hence the $q$-perturbed Laurent solution can be antisymmetric, imposing the second quadrant trace automatically through zero, and the first log harmonic of degree one is symmetric. For the $p$ term use the first variation of the conformal change $z\mapsto z+\lambda z^2$, whose squared derivative has linear part $1+\sqrt2 p$. Terms with two or more powers of the deformation are irrelevant here. For a flat pole of order $d$ the radial coefficients before resonance are
$$
 R_d(r)=\sum_{h=0}^{d-1}
          \frac{(d-h-1)!}{4^h h!(d-1)!}\,Y^h r^{2h},
 \qquad r^{-d}R_d(r)\sin(d\varphi),                              \tag{HB.2}
$$
by direct inversion. The composed pole of even order $m$ has first-variation trace
$\lambda m(-1)^{m/2}r^{1-m}R_m(r)$ on the positive $q$ axis through zero, since the radial change vanishes there. Add the following odd flat poles to cancel the negative powers on that axis:
$$
 2\lambda K_1\quad(m=2),\qquad
 6\lambda K_5+\frac{6\lambda Y}{80}K_3+
                   \frac{\lambda Y^2}{320}K_1\quad(m=6).
$$
For the latter the successive traces use $\sin(d\pi/2)=1,-1,1$ for $d=5,3,1$, and the coefficients follow from (HB.2). The actual unperturbed and first-variation terms solve the two-ray recursion to the required orders. The linear term alone need not have exchange parity, but its sum with the $q$ term does by uniqueness at the odd degrees in question. Only $K_1$ supplies a degree-one logarithm, with coefficient $-Y/2$ times $r\sin\varphi$. This proves (HB.1).

## HB4. Positive quadratic and cubic logarithms from the chamber poles

Use again $m=2,4,6$. At positive degrees in the chamber tests let $C_j^m$ for $j=2,4,6$ denote the free sine coefficients of the **first log** at degree $j$, as operators on $\psi$. There is no log at degree one by invertibility. There are no squared logs through degree six. Indeed the regular sine of degree two meets its next possible resonance at four compatibly by the relative-two calculation, and at six by (LM.3) with exponent $2$. The degree four sine meets six compatibly. Thus the log coefficients to these degrees are regular Dirichlet polynomials with their free coefficients. For this last statement the coefficient of the highest log solves the regular homogeneous recurrence, and the compatible recursions admit polynomial solutions. More explicitly the transverse Laplacian maps homogeneous polynomials of degree $n$ onto those of degree $n-2$ by monomial inversion, and two harmonic traces solve the remaining two endpoints whenever the odd system is invertible or the even compatibility holds. By parity
$$
              C_4^2=C_4^6=C_2^4=C_6^4=0.                         \tag{HB.3}
$$

The operator $C_m^m$ has angular order $2m$ with principal part
$$
                  -\frac{Y^m}{2m\,4^{m-1}((m-1)!)^2}.           \tag{HB.4}
$$
Indeed the maximal order comes from the flat constant potential alone. Its chain is (HB.2) up to the last step and the radial resonance divisor there is $2m$. For $C_j^m$ with $j\ne m$ the order is at most $m+j-2$. At the possible order $m+j$ the flat sine remains at angular frequency $m$ in $\varphi$, orthogonal to the other even sine, including after its own radial log starts. Lower potential powers and the walls cannot give this order. In this calculation choose zero extra free sine in the flat angular inversion and use orthogonal sine extraction for particular solutions at any stage where a nonpolynomial term occurs. This is consistent with the Laurent choice for nonpositive degrees, and with K1 for the regular polynomial log coefficients.

For $m=2,6$ put
$$
                 B_m\psi=T_{10}(C_2^m\psi,C_6^m\psi),             \tag{HB.5}
$$
using the regular **scaled** exterior polynomial trace and the free-sine convention. No log assumption on the singular test is being extended. The coefficient of $\log r$ in the chamber test from degree two up to the first repeated-log obstruction is a regular polynomial chain, with zero fourth sine. It is the negated reflection of the formal exterior chain with these two free coefficients, by the proof of K1. Thus the regular obstruction at ten is precisely (HB.5), with the common nonzero reflection sign if computed on the opposite ray. The degree-eight equation for this chain is compatible by parity and reflection.

The two principal coefficients $b_2,b_6$ in
$$
 B_2=b_2\partial_\theta^8+\text{lower orders},\qquad
 B_6=b_6\partial_\theta^{12}+\text{lower orders}
$$
are constants satisfying
$$
     b_2\longrightarrow-\frac{1}{16\cdot32\cdot405},\qquad
     b_6\ne0,\quad b_6=O(b^2),\qquad
     b_6-b_2/640\ne0                                             \tag{HB.6}
$$
for sufficiently small fixed $b>0$. Here is a check on the convention. In the ten-trace formula of T, with $B=b^2$, the center coefficient $A$ is the second sine and the center coefficient $L$ at six is minus the sixth sine plus an operator of order at most four on $A$ with bounded constant coefficients as $b\to0$. This follows by recurrence through six with the fixed low wall jets. In $32T_{10}$ the coefficient of $A''''$ is $1/405+2B/567$ and that of $L$ is $-128B/105$. All high wall jet terms use at most two derivatives of $A$. The direct sixth sine coefficient thus equals $4B/105$, in agreement with (K.2). Combine with (HB.4) and the off-diagonal order bounds. In particular the strict separation in (HB.6) does not require uniform estimates on high wall jets as $b\to0$.

We describe the highest powers of logs needed in the face products. For $k=2,3$ we have the following facts.

* In the $m=4$ test the first possible $(\log r)^k$ is at degree $4k$ with coefficient a nonzero numerical multiple (depending also on $b$) of $C_4^4\psi$ times the ordinary sine harmonic of that degree.
* In the two tests $m=2,6$ the first possible $(\log r)^k$ is at degree $4k+2$ with coefficient a common nonzero multiple of $B_m\psi$ times the sine harmonic of that degree.
* A regular chamber correction with homogeneous walls, having no pole, has first possible $(\log r)^k$ at degree $4k+4$ for $k\ge1$ through these orders.
* In each of these statements the next relative degree one is absent. The relative degrees two and three of the leading log power are the usual regular correction chain from that sine, with zero new free sine at relative two in the pole tests by exchange parity.

To verify the assertions, the obstruction for a regular sine at even $d\ge4$ four degrees later has nonzero factor
$$
             -b^2d(d-2)(d+6)/(120(d+1)(d+3))
$$
on the first ray by (LM.3), valid also for multiples of four by the same trace calculation with the opposite trace sign determined by $\cos((d+4)\pi/2)$. At the next resonance a polynomial in $\log r$ gains at most one in degree, and its new top coefficient is the corresponding linear-log multiplier divided by the new log power. This follows by substituting $r^n v(\log r)$ into the angular equation, whose radial part adds $2nv'+v''$ at degree $n$. The relative-two contribution is compatible, relative one is absent, and at odd positive degrees there is no resonance. This proves the assertions successively from (HB.3), (HB.5), and from the regular chain starting with a free sine at four in the pole-free case. A possible added free sine two orders after the first repeated-log harmonic in the pole tests would have the wrong exchange parity. For a regular correction with no imposed parity, only the first possible degree and the absence of relative one are needed. The argument applies to an inhomogeneous residual vanishing to sufficiently high finite order as well.

