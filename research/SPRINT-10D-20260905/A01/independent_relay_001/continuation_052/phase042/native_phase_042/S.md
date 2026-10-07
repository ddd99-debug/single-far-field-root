# Half-space continuation test with the physical source-wall condition retained

Fix the ORIGINAL k>0 and d in S^2 and p(x)=exp(ik x dot d) with coefficient one. Use coordinates (x',z) adapted to any separating plane; d need not point upward. Put Phi(x)=exp(ik|x|)/(4pi|x|), so (Delta+k^2)Phi=-delta. Let V be a nonempty open ball with compact closure in {z<-h}, h>0. Let K=B_R(c), R=pi/k, and choose delta>0 so that closure(K_+)=closure(B_(R+delta)(c)) lies in {z>h}. Define the entire regular wave v(x)=j_0(k|x-c|)=sin(k|x-c|)/(k|x-c|), with value1 at c.

(A) For every original-admissible fixed D with closure(D) in {z<-h}, its actual scattered field s_D has, in z>0, the complete upward angular spectrum

 s_D(x',z)=-(2pi)^(-2) integral_(R^2) exp(i xi dot x') [i exp(i gamma(xi) z)/(2 gamma(xi))] H_D(xi) dxi,
 H_D(xi)=integral_(boundary D) exp(-i xi dot y'-i gamma(xi)y_3) partial_nu U_D(y) dS_y,
 gamma(xi)=sqrt(k^2-|xi|^2) for |xi|<k and i sqrt(|xi|^2-k^2) for |xi|>k.

The square-root singularity at |xi|=k is locally integrable. The formula and all spatial derivatives converge on compact subsets of z>0, including the full evanescent spectrum. The total field is p+s_D; the plane is NOT relabeled upward when d_3<0. A grazing plane is retained separately. This representation does not assert a no-nodal-wall theorem.

(B) There exist f_n in C_c^infinity(V;C) such that the exact fields U_n=p+Phi*f_n converge to v in C^m(closure K) for EVERY fixed integer m>=0. Each scattered part is genuinely outgoing, with all its sources in the same fixed ball V; the coefficient of p is exactly one. Consequently

 J_n=integral_(boundary K)|U_n|^2 ->0,
 M_n=integral_K |U_n|^2 ->2pi^2/k^3>0.

Every such approximating sequence must satisfy ||f_n||_(L2(V))->infinity. In particular this is not a bounded-source compactness or an attained zero-wall construction.

(C) For EVERY fixed original-admissible D with closure(V) contained in D and closure(D) in {z<-h}, the COMPLETE old-wall residual b_n=U_n|_(boundary D) obeys

 ||b_n||_(H^(1/2)(boundary D))->infinity.

More quantitatively, for any fixed B<infinity, the infimum of ||p+Phi*f-v||_(L2(K)) over f in C_c^infinity(V) with ||(p+Phi*f)|_(boundary D)||_(H^(1/2))<=B is strictly positive (or the admissible set is empty). Thus the approximants in(B) cannot be actual sound-soft fields of this fixed D, nor can their WHOLE old-wall traces even remain bounded. No uniform constant over varying D is asserted.

Scope: (B) consists of active-source fields, NOT physical sound-soft obstacles or a same-data pair. (C) checks their missing actual boundary condition rather than erasing it. This rules out a proposed geometry-only quantitative no-wall estimate based on a half-space radiation condition, in the larger source class, while leaving the stated physical half-space no-wall conjecture unproved and unrefuted. It proves neither original full uniqueness nor a distinct original physical pair.
