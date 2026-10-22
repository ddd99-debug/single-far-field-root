# Exact auxiliary theorem: equal outgoing exterior branches do not automatically glue

Fix k>0 and d in the real unit sphere, and p(x)=exp(ik d·x) with coefficient one. For any a>0 and real unit axis e, set r=|x|, t=(x·e)/r, delta=a/8 and eta=1/4, and define

    D_±={r>0:(r-a)^2/delta^2+(1∓t)/(1+eta)<1}.

Let G_±=R^3\closure(D_±), h(t)=delta sqrt((eta+|t|)/(1+eta)),

    H={0} union {r>0:r<a-h(t)},
    E={r>0:r>a+h(t)}.

Let q=r^2-a^2-2ia(x·e), and let R_0 be its principal square root outside the closed disk {x·e=0, |x|<=a}. Define R_+ by reversing the sign of R_0 in the upper half of B_a, and R_- by reversing it in the lower half. Extend across the disk interior by the matching analytic root. These roots are restricted to G_+ and G_-, respectively.

Put Q_*=15a^2/(64sqrt(10)). For any complex gamma satisfying

    0<|gamma|<=exp(-ka)sqrt(Q_*)/2,

define s_±=gamma exp(ikR_±)/R_± and U_±=p+s_±. Then:

1. Each D_± is bounded, has a smooth one-sided boundary and closure diffeomorphic to a closed three-ball, and has connected exterior. G_+ intersection G_- has exactly the two components H and E, with dist(H,E)>=a/(4sqrt(5)). H contains B_(7a/8); E is unbounded.
2. R_± are nonzero analytic roots on their complete individual exteriors. The fields U_± are analytic there and smooth up to the complete boundaries, and solve (Delta+k^2)U_±=0. Their scattered parts obey the uniform outgoing condition (partial_r-ik)s_±=O(r^-2), and have the identical full complex far field gamma exp(ka theta·e).
3. U_+=U_- on E, but (U_+-U_-)(0)=-2i gamma cosh(ka)/a is nonzero. Therefore they cannot glue on G_+ union G_-=R^3\(closure(D_+) intersection closure(D_-)). No single analytic field on that union can even extend their common exterior germ.
4. On every point of both complete obstacle boundaries, |U_±|>=1/2. Thus the zero Dirichlet condition fails everywhere. The supplied fields are not the sound-soft scattering solutions of these geometries.

The theorem disproves only the gluing implication obtained by omitting the full Dirichlet requirement. It neither disproves nor proves that implication with all original physical hypotheses, and gives no original fixed-plane physical counterpair. The complex-distance sign-deformation mechanism is already present in Kaiser, arXiv:math-ph/0408055v1, Section 1, Eq. (4) and pp. 5--6; the proof makes no novelty claim for that mechanism. The complete proof is in PROOF.md and has no prior-result mathematical dependency.
