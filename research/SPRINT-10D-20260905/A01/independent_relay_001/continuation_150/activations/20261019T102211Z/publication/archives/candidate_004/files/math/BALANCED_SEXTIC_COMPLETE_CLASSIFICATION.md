# Complete balanced-direction classification using the fixed sextic

AUTHOR_RESEARCH. This is new exact algebra beyond the single coordinator calibration. It uses that supplied root enclosure and curvature calculation without rerunning or duplicating them. It does not identify arbitrary polynomial roots with the physical branch.

## Statement

For the original quartic, a balanced tangential direction t_2^2=t_3^2=1/2, and any real S=(r,s_2,s_3) with r>0 and |s_j|<r, every point Y=S+h(e_1+i t) with Re h>0 and P=P_a=P_s=0 is, up to the exact signed coordinate symmetries and complex conjugation described below, the algebraic point already enclosed in coordinator certificate001. In particular P_aa and P_b are nonzero, P_as=0, and the corrected strict-fold inequality holds. No universal assertion for unbalanced directions is made.

## 1. Exhaustive reduction to the sextic

The balanced-direction reduction proves S·l=0. Signed permutations of the two tangential coordinates preserve P and take the fixed direction for this calculation to t=(1,-1)/sqrt(2). These are coordinate identifications for the proof, not changes to the original target direction. Write Y=(x,-y,y). Then Re x=r+Re h>0, so x is nonzero. Define v by y=-i v x/sqrt(2). The null-leaf relation gives

u=Re h=Re(vx)>0, r=Re((1-v)x)>0.

The exact alignment equation is

f'(x)-i sqrt(2)f'(y)=2x[(2+v^3)x^2+1-v]=0.

The factor v^3+2 cannot vanish: the remaining equation would give v=1, incompatible with v^3=-2. Hence

x^2=g(v)=(v-1)/(v^3+2).

Direct substitution in P gives

2(v^3+2)^2 [f(x)+2f(y)-1]=-p(v),
p(v)=3v^6-3v^4+14v^3-6v^2+10.

Thus every physical aligned point is included among these sextic roots and their two square roots. The reduction loses none because x and v^3+2 were separately shown nonzero. Also v=1 is not a sextic root.

## 2. The real roots are completely excluded

The exact polynomial evaluations are

p(-19/25)=-8307982/244140625<0,
p(-3/4)=1243/4096>0,
p(-193/100)=426783617747/10^12>0,
p(-48/25)=-412102358/244140625<0.

For w>0 the derivative of p(-w) is 6w Q(w), where Q(w)=3w^4-2w^2-7w-2. The function Q(w)/w^2=3w^2-2-7/w-2/w^2 is strictly increasing, with derivative 6w+7/w^2+4/w^3>0 and limits -infinity and +infinity. Thus Q has exactly one positive zero. The function p(-w) strictly decreases and then strictly increases. Since the two displayed disjoint brackets both change sign, these are exactly its two positive-axis zeros, both simple; hence p has exactly two negative real roots. This root count uses no unproved sign-variation rule or sampled plot.

There is no nonnegative real root. For v>=0, putting z=v^2 gives

3v^6-3v^4=3z^3-3z^2>=-4/9,
14v^3-6v^2>=-8/49,
p(v)>=10-4/9-8/49=4142/441>0.

Each bound follows by differentiating the displayed real polynomial on the nonnegative axis; its unique interior minimum is respectively z=2/3 or v=2/7. Thus there are exactly two real roots, both negative, and both already bracketed. If v is real, g(v) is real. For x with Re x>0, x^2 real forces x real and positive. But v<0 then gives Re(vx)<0, contrary to u>0. No real root is physical.

## 3. Enclose the other pair by Vieta, without a search

The supplied coordinator certificate proves by rational Rouche bounds that precisely one root v_* lies in

|v_*-(8186650263+8227773198 i)/10^10|<10^-8,

and gives the corresponding square root x_* in

|x_*-(6965866855+3348639031 i)/10^10|<10^-6.

Those complete source programs and their exact JSON outputs have now been read. They are used as exact computations with their displayed analytic proofs, not as an inherited native verdict. Their other geometry claims are not needed for this classification. Real coefficients supply the conjugate root. Degree six, the two simple real roots, and the absence of other real roots leave exactly one further nonreal conjugate pair, counted with multiplicity. Write its upper root v=p+i q, q>0.

Let the real roots be r_1 in (-19/25,-3/4) and r_2 in (-193/100,-48/25). Since the sum of all roots is zero and their product is 10/3,

p=-(r_1+r_2)/2-Re v_*,
p^2+q^2=(10/3)/(r_1 r_2 |v_*|^2).

The exact program balanced_residual_vieta_check.js applies only these two identities and the fixed enclosures. It does not scan for roots or execute either coordinator certificate. Its complete rational output proves

5163349637/10^10 <= p <= 5263349837/10^10,
q^2>1,
Re g(p+i q)<0, Im g(p+i q)<0.

The last signs are checked without square roots. Their numerators, after multiplication by the positive |v^3+2|^2, are exactly

R=p^4-p^3+2p-2+3p q^2-q^4,
q I=q[-2p^3+3p^2+2-(2p+1)q^2].

If p_L,p_H,q_L^2,q_H^2 are the rational bounds in the JSON, the explicit upper bounds used are

R <= p_H^4-p_L^3+2p_H-2+3p_H q_H^2-(q_L^2)^2<0,
I <= -2p_L^3+3p_H^2+2-(2p_L+1)q_L^2<0.

All quantities here have positive interval endpoints, which justifies the endpoint choices. The exact negative rational values are retained in BALANCED_RESIDUAL_VIETA_CHECK.json. The denominator is separately nonzero because 3p_H^2-q_L^2<0 makes Im(v^3+2)=q(3p^2-q^2) strictly negative. These are finitely specified strict interval checks, not finite sampling as a proof.

Choose the square root x=X+iY of g(v) with X>0. The negative imaginary part of g gives Y<0, and its negative real part gives |Y|>X. Therefore

Re(vx)=pX+q|Y|>(p+q)X>X,

since p>0 and q>1. This forces r=Re((1-v)x)=X-Re(vx)<0. The other square root has negative real part and also changes the sign of u=Re(vx), so it cannot be physical either. Conjugation preserves these real inequalities and excludes the lower member of this remaining pair as well.

## 4. The only surviving pair has strict corrected curvature

The preceding exhaustive count leaves only v_* and its conjugate. Since Re x>0, the square root is the supplied x_* or its conjugate; the negative choices are impossible. For this point P_as=0 by balanced symmetry at q=0. The separately supplied exact coordinator certificate002 proves P_b,P_aa,P_ss nonzero and

|1-(2 Re h) P_ss/P_b| > 310059399/250000000 > 1.

This is exactly the strict test with J=P_ss-P_as^2/P_aa=P_ss. Complex conjugation of (v_*,x_*) corresponds, for a fixed signed balanced t, to conjugation followed by tangential sign reversal of the original point. The quartic and Hessian components transform covariantly, so P_b and P_ss are conjugated, Re h is unchanged, and the absolute-value inequality is unchanged. Signed coordinate symmetries likewise preserve it. Thus it covers every surviving physical candidate, not only the initially supplied representative.

The supplied certificate does not supply a physical field or Q-zero label. Those come separately from accepted R when the classification is applied to an actual endpoint. Accepted F can then be invoked because its geometric strict inequality has now been established at every possible aligned endpoint for this balanced direction.

## Dependencies, reproduction and limitations

Dependencies: the full proof in NONSTRICT_FOLD_BALANCED_DIRECTION_REDUCTION.md; the exact polynomial identities above; the complete supplied root/Rouche and curvature certificate programs and outputs; the new exact Vieta program/output. Reproduction of the new calculation is node results/c150/balanced_residual_vieta_check.js. The coordinator programs were read, not rerun. Source hashes and the new raw log are retained separately.

This is an exhaustive balanced-direction algebraic classification, with physical inequalities checked. It creates neither a same-data example nor a root-zero label by itself. Its full-field consequence requires the actual same-data premise and the independently accepted source theorems. Unbalanced directions and the retained Xi continuation remain open.
