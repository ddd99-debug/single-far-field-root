# NEL55-06. Almost exponential cost of true short excursions for the full finite expanding alternative

Under the assumptions of N442, with the actual single pure wave and the one-sheet finite expanding alternative, there exist $c,C>0$ such that for all sufficiently large $n$,
\[
 \boxed{\displaystyle
              p(n)\le C e^{-c n/\log^{124} n}.}                     \tag{1}
\]
In particular $\mathbb E_0\exp(c' U/\log^{124}(e+U))<\infty$ for small $c'>0$, where $U=\sup f$ on the ordinary disk trajectory. This gives every stretched-exponential exponent $a<1$ under the stated continuation alternative. The constants are not uniform. We do not assert a positive linear exponent or general CB uniqueness.

## Proof

Write $L(n)=n/\log^{124}n$ on a sufficiently late range. Choose a fixed $r$ with $0<r<1/8$ and $4r/\log\lambda<\Delta/2$. Use the single earlier stopping observation of N456 at level $rn$ with root log already at least $rn/2$, followed by the greedy short path of N442 §1. This time choose
\[
                  u=e^{-\kappa_K L(n)/2},
\]
where $K$ is a fixed integer to be chosen below and $\kappa_K$ comes from NEL55-05. Starting at the observation the inner-cut price on the whole path is $\le Cu$ and its total generation is below $\lfloor\Delta n\rfloor$. Thus if a hit of $n$ occurs outside the N446 and N456 exceptions and without a loss, at least one of the $d$ last outputs must reach $n-1$ on its own clock. Each last output $Y$ at the earlier stopping observation has $t(Y)\ge u$, hence
\[
                    B(Y)\le-\log(1-e^{-2u})\le\kappa_K L(n)
\]
for large $n$. Conditional marginal completion followed by NEL55-05 (1) therefore costs at most
\[
             C_K(p(n-2)+e^{-c_K L(n)})^{1-2^{-K}} .
\]
The successive tests of NEL55-05 are performed in the law of that completed marginal. They need not occur before the root's earlier $rn$ observation in the original experiment. In particular no claim of synchronization of the test levels between the new marginal and the original root is used. The support of the event requiring this marginal cost has probability at most $p(rn/2)$ by the stopping rule. The absolute exception (3) of NEL55-05 is internal to the estimate there. The N456 and N446 errors on the original motion have unconditional cost $\le C e^{-c_r L(n)}$, since $r$ is fixed. Combining gives
\[
             p(n)\le C p(rn/2)\,p(n-2)^{1-2^{-K}}
                                      +C e^{-c_1 L(n)}.            \tag{2}
\]
No union over the entire initial choice tree entered the conditional probability.

Now fix $K$ with $2^{-K}<r/4$. All constants in (2) remain fixed after this choice, however small the earliest level in NEL55-05 is. Since
\[
     \frac{L(rn/2)+(1-2^{-K})L(n-2)}{L(n)}
                    \longrightarrow r/2+1-2^{-K}>1,
\]
the quotient is bounded below by $1+\nu$ eventually for some $\nu>0$. Take $H>0$ with $C e^{-\nu H}\le1/2$. Take $n_0$ so large that $L$ is positive increasing above $rn_0/2$, the ratio bound holds from $n_0$ onward, $p(rn_0/2)\le e^{-H}$, $H/L(n_0)<c_1/2$, and $C e^{-c_1 L(n_0)/2}\le1/2$. The pressure probability tends to zero by N442. On $[rn_0/2,n_0]$ monotonicity gives $p(n)\le e^{-H L(n)/L(n_0)}$. The same bound propagates by (2) to successive intervals of length two. This proves (1). The moment conclusion follows by integrating the tail in the increasing variable $L$ for sufficiently large arguments.

## Scope and inputs

The earlier stopping labels and their later low pressure transfer in N446 and N456 use the actual growing sign of the unit plane and the opposite full sine with compact-source remainder, retaining the radial weight. The R998 mixed double walls do not supply those line and exterior estimates. Once the physical inputs are in place, the remaining calculation is a conditional probability estimate. It does not extend the conclusion to nonexpanding or multi-sheet configurations and does not remove the need for a contradiction or a physical construction in the original problem.