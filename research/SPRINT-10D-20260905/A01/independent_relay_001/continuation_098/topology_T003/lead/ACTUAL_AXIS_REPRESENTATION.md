# Lead derivation: exact source-specific axis functions

This is a working derivation, not a submitted theorem. Set t=kr, K=40 and a_l=j_l(K)/h_l^(1)(K). The incident plane is fixed with coefficient one. The two actual restrictions are

    F_eps(t)=sum_(l>=0)(2l+1)(eps*i)^l [j_l(t)-a_l h_l^(1)(t)],
    eps=+1 or -1, 0<t<K.

All l remain. The negative-axis signed derivative is d/dz=-k*d/dt; positive-axis d/dz=k*d/dt. Thus a signed derivative product at adjacent orders changes by a real sign under this conversion, preserving the zero phase condition, while the actual graph-curvature sign must be changed explicitly.

## An exact entire-function representation of the summed axis response

Put c_lm=(l+m)!/[m!(l-m)!] and define

    H_eps(w)=sum_(l>=0) eps^l(2l+1)a_l
                         sum_(m=0)^l c_lm w^m.

The finite Hankel formula and (eps*i)^l*(-i)^(l+1)=-i*eps^l give exactly

    F_+(t)=exp(it)[1+(i/t)H_+(i/(2t))],
    F_-(t)=exp(-it)+(i/t)exp(it)H_-(i/(2t)).

This factors the common outgoing exponential before summing; it does not choose free coefficients. H_eps is entire. Indeed the absolute finite polynomial is at most (2l-1)!!(2|w|)^l exp(1/(2|w|)) for w!=0, by reversal of the finite polynomial; at w=0 it is1. The actual source coefficient obeys

    |a_l| <= K^(2l+1)/[(2l+1)!!(2l-1)!!]
               exp[K^2/(2(2l+3))].

Hence on a fixed compact disk |w|<=W, one may use the polynomial's positive-coefficient value at W>0 to bound the l term by a constant times

    (2l+1)K^(2l+1)(2W)^l/(2l+1)!!.

Its ratio tends0. Uniform convergence of entire polynomials gives all complex derivatives on compact disks. Interchanging l and m is legitimate there and yields complete Taylor coefficients

    [w^m]H_eps = sum_(l>=m) eps^l(2l+1)c_lm a_l.

At the known outer boundary the exact equalities are H_+(i/(2K))=iK and H_-(i/(2K))=iK exp(-2iK). They describe the original wall only. For real t the two-zero conditions become, respectively,

    H_+(i/(2t))=it,
    H_-(i/(2t))=it exp(-2it).

These are fixed entire-function intersections along one imaginary half-line, not adjustable phase equations. They may facilitate a summed endpoint analysis, but no nonintersection on the entire line has yet been established.

## Outer-wall derivative and source-dependent next term

The Wronskian gives

    Q(mu):=partial_t U(K,mu)
       =(-i/K^2) sum_(l>=0)(2l+1)i^l P_l(mu)/h_l^(1)(K).

At the full zero sphere, the spherical PDE gives U_tt=-2Q/K. Differentiating once more gives

    U_ttt=(6/K^2-1)Q-(1/K^2)Delta_S Q.

Thus F_eps''(K)=-2F_eps'(K)/K. If that axis derivative is nonzero, the simple-pole phase condition at the OUTER wall automatically holds. It is not evidence for an inner zero. The normalized quotient G_eps(t)=F_eps(t)/(t-K) extends analytically to K, with

    G_eps(K)=Q(eps*d),
    G_eps'(K)=-Q(eps*d)/K,
    G_eps''(K)=[(6/K^2-1)Q-Delta_S Q/K^2](eps*d)/3.

A local nonzero collar would require an actual lower bound for the specific Q(eps*d) and a derivative bound, not a generic regularity assertion. No such lower bound is asserted here yet.

## Center limitation

The entire-function representation moves t down to0 to |w| up to infinity. It does not remove that endpoint. Replacing individual a_l or Hankel factors by their large-l leading forms creates an oscillatory entire sum with severe cancellation. A termwise relative error estimate is insufficient to control the actual summed relative error. No center nonvanishing theorem is inferred from this representation or from a largest finite multipole.

The original fixed-source normalization and physical matching equivalence remain as in the T003 task. This derivation is preparation for an actual-source exclusion/construction, not the stage's terminal contribution.
