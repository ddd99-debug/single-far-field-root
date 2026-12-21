# RR3 所需的一条非齐次频率估计

本次提交省略了 RR2 和式 (RR.8)。以下独立推导一条足以支持 (RR.14) 的估计，供补稿核对。原引理的假设、常数和证明仍待提供。本文要求解在中心无限阶消失，这一前提在提交稿的 RR3 中尚未成立。

## 条件与结论

在三维单位球中，设实对称矩阵 $A$ 一致椭圆、Lipschitz，$A(0)=I$。设实函数 $u\in C^{1,1}_{\rm loc}(B_1)$ 满足
\[
 \operatorname{div}(A\nabla u)=f,\qquad
 |u|\le M,\qquad |f(x)|\le M e^{-aN}|x|^{aN},\qquad a>0.
\]
椭圆性常数、Lipschitz 上界、$M,a$ 均与 $N$ 无关。假设对每个 $m$ 有 $u(x)=O_{m,N}(|x|^m)$。则存在仅依赖这些统一界的 $C,c>0$，使
\[
 \|u\|_{L^2(B_{1/4})}+\|\nabla u\|_{L^2(B_{1/8})}
 \le C e^{-cN}.
\]
证明只用到 $|f|\le M|x|^{aN}$。对复解可分别处理实部和虚部。

## 球面恒等式

记 $\nu=x/r,\ \mu=\nu\cdot A\nu,\ g=A\nabla u\cdot\nu$，并令
\[
 H=\int_{\partial B_r}\mu u^2,\quad
 D=\int_{B_r}\nabla u\cdot A\nabla u,\quad
 J=\int_{B_r}uf,\quad I=\int_{\partial B_r}ug=D+J .
\]
最后一个等式来自分部积分。以下各式在 $0<r\le 1/2$ 上按几乎处处的半径理解。积分量在远离零的闭区间上绝对连续。由 $A(0)=I$，切向量 $A\nu-\mu\nu$ 为 $O(r)$，其球面散度与 $\partial_r\mu$ 有界。对 $H$ 求导并在球面上分部积分，得到
\[
 H'=\frac2rH+2I+O(H).
\]
置 $Z=Ax/\mu$，$e=\nabla u\cdot A\nabla u$。有 $Z=x+O(r^2)$、$\nabla Z=I_3+O(r)$。向量场 $eZ-2(Z\cdot\nabla u)A\nabla u$ 的散度中，含 $D^2u$ 的两项由对称性相消，其余各项为
\[
 (\operatorname{div}Z)e+
 \sum_{i,j}(Z\cdot\nabla A_{ij})u_i u_j
 -2\sum_{i,j}(\partial_i Z_j)u_j(A\nabla u)_i
 -2(Z\cdot\nabla u)f
 =e+O(r)e-2(Z\cdot\nabla u)f .
\]
在球面上 $Z\cdot\nu=r$ 且 $Z\cdot\nabla u=rg/\mu$。积分给出
\[
 rD'=D+2r\int_{\partial B_r}g^2/\mu
       +O(rD)+O\!\left(r\int_{B_r}|f||\nabla u|\right).
\]
这里 $I'=D'+\int_{\partial B_r}uf$，故不需要微分 $f$。

## 只在球面质量超过阈值时估计频率

置 $\beta=aN/2$，$h=H/r^2$。只考察 $h>r^{2\beta}$ 的各个区间，记 $b=rD/H,\ n=rI/H$。积分 $\operatorname{div}(xu^2)$ 并吸收交叉项，得到
\[
 \|u\|_{L^2(B_r)}\le C\big(\sqrt{rH}+r\sqrt D\big).
\]
用 $\sqrt H\ge r^{1+\beta}$、$\|f\|_{L^2(B_r)}\le C r^{3/2+aN}$ 和 $\|f\|_{L^2(\partial B_r)}\le C r^{1+aN}$ 得
\[
 \frac{|J|+r\int_{B_r}|f||\nabla u|+r\int_{\partial B_r}|uf|}{H}
 \le C r^{1+aN-\beta}(1+\sqrt b).
\]
因此 $|n-b|\le C(1+\sqrt b)$，选定常数 $C_0$ 可使 $n+C_0\ge(1+b)/2$。由上节两式，
\[
 n'=\frac{2r}{H}\left(\int_{\partial B_r}g^2/\mu-\frac{I^2}{H}\right)
      -\frac{J}{H}+O(b+|n|)
      +O\!\left(\frac{r\int_{B_r}|f||\nabla u|+r\int_{\partial B_r}|uf|}{H}\right).
\]
括号中的球面差由 Cauchy–Schwarz 非负。因此 $n'\ge-C(1+b)\ge-C_1(n+C_0)$，即 $e^{C_1r}(n+C_0)$ 在每个这样的区间上单调不减。

## 由区间端点得到一致指数界

设 $(s,t)$ 为 $\{0<r<1/2: h(r)>r^{2\beta}\}$ 的一个连通分支。由无限阶消失，$s>0$，且 $h(s)=s^{2\beta}$。区间内
\[
 (\log(h/r^{2\beta}))'=\frac{2(n-\beta)}{r}+O(1).
\]
在 $s$ 处 $H(s)>0$，故 $n$ 连续。若 $n(s)<\beta-Cs$ 且 $C$ 充分大，右端会在 $s$ 右侧小区间内严格为负，与该分支的定义矛盾。于是 $n(s)\ge\beta-Cs$。上述单调性给出
\[
 n(r)\ge e^{-C_1(r-s)}(\beta-Cs+C_0)-C_0\ge c_1\beta
\]
对所有充分大的 $N$ 一致成立。减小固定常数 $0<\gamma\le1$，得 $(\log h)'\ge\gamma\beta/r$，从 $r$ 积分到 $t$ 得
\[
 h(r)\le h(t)(r/t)^{\gamma\beta}.
\]
若 $t<1/2$，用 $h(t)=t^{2\beta}$ 得 $h(r)\le r^{\gamma\beta}$。若 $t=1/2$，用 $h(1/2)\le C$ 得 $h(r)\le C(2r)^{\gamma\beta}$。在所有分支以外已有 $h\le r^{2\beta}$，包括 $H=0$ 的情形。故 $r\le1/4$ 时 $H(r)\le Cr^2 e^{-cN}$。径向积分和椭圆性给所需的 $L^2$ 界。以截断平方乘 $u$ 测试，在 $B_{1/8}$ 得梯度估计。减小指数常数并增大前置常数即可包含小 $N$。

回到 RR3 时，需先完成棱点柯西数据与正则性的论证，并从负臂界得到上述统一源项界。对半径为固定倍数 $R_N$ 的球作换元、反射和缩放后，固定次幂的 $R_N^{-1}$ 在保留指标 $R_N\ge N^{-2}$ 上可以吸收到指数界中。
