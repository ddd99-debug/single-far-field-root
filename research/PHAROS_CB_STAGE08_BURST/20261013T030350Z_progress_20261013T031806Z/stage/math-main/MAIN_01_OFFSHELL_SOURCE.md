# Main01 — actual off-shell dual test and its complete plane cancellation

Stage08, first saved03:14UTC. AUTHOR/UNVERIFIED; no native submission.
This is a distinct nonhomogeneous-adjoint implementation, motivated by
the known on-shell radiation radical in Stage07 A29. Fact/memory search
preceded it; those old rank-one radiation and relative-stress formulas
are overlap, not claimed new. Main has reread their carrying calculations.

Keep the actual coefficient-one p, original smooth walls, W_j=1_Gj U_j,
mu_j=q_j delta_Gammaj, and h=W_1-W_2. Accepted4cd/f8b provide the lawful
compact H1 relative entrance, with all hidden own fields retained.
L=Delta+k^2, L W_j=mu_j and Lh=mu_1-mu_2. No continuation through material.

## 1. Concrete coercive adjoint instead of a radiation Gram

For tau>0 use B_tau=-Delta+tau^2 and its whole-space Yukawa inverse
K_tau, kernel exp(-tau|x-y|)/(4pi|x-y|). This is a mathematical test at
the same physical k; it is not a new incident wave or measurement. Put
c=k^2+tau^2, so L=c-B_tau. For the compact relative field,

    K_tau(mu_1-mu_2)=c K_tau h-h.                    (1)

The full source quadratic is positive:

    E_tau=<mu_1-mu_2,K_tau(mu_1-mu_2)>
         =||B_tau^(1/2)(cK_tau h-h)||_2^2 >=0.        (2)

Here the brackets pair a distribution with its H1 resolvent, with complex
conjugation in the second slot; smooth original surface densities lie in
H^-1. If E_tau=0, K_tau(mu_1-mu_2)=0, hence Lh=0 and compact h is zero
by constant-coefficient continuation. This separates nonzero compact
relative sources without an arbitrary Cauchy bounded inverse. It is a
standard positive resolvent construction, not itself physical exclusion.

Expanding B_tau h=c h-mu gives the exact real expression

    E_tau=||grad h||_2^2-(2k^2+tau^2)||h||_2^2
                         +c^2 <h,K_tau h>.          (3)

Thus replacing the old real-frequency null energy by this positive
quantity pays an additional nonlocal mass term. In a strict nested shell,
where ||grad h||²=k²||h||², it becomes

    E_tau=c^2<h,K_tau h>-c||h||².                   (4)

Formula(4) is positive only because the actual shell zero extension has
boundary sources; it is not an upper bound from a free spectral gap.

## 2. Complete original-wall evaluation retains the missing source

The distribution W_j is bounded at infinity up to the fixed plane plus
decay. Convolution against Yukawa is absolutely convergent and gives

    K_tau mu_j=cK_tau W_j-W_j.                     (5)

For example, write W_j=p+s_ext,j and K_tau p=p/c; applying c-B_tau
then cancels the incident contribution exactly. This checks the whole
nonhomogeneous test, rather than discarding its volume forcing. On the
OWN zero wall, (5) reads K_tau mu_j=c K_tau W_j. On the other wall the
additional -W_j trace remains. Consequently all entries of the positive
source matrix satisfy

    <mu_i,K_tau mu_j>
      =integral_Gammai conjugate(q_i)
                 [cK_tau W_j-W_j],                (6)

with the standard convention placing conjugation in the first entry;
the real scalar(2) is independent of the equivalent conjugate convention.
The cross-wall W_j traces are the actual hidden-fluid traces, not p.
Each diagonal source equation thus contains a full volume response;
it does not identify that diagonal with a known incident constant.

The original plane has not produced a surviving coercive lower source:
its contribution cK_tau p-p vanishes. This is an explicit first attempt
at the nonhomogeneous dual separation, not a definition of a separator.
To obtain a contradiction one must independently control the actual
volume matrix integral conjugate(q_i)K_tau W_j against its positive
off-shell source norm. Far-field equality alone does not give that matrix.
The all-tau family(1)--(6) is usable exact bookkeeping; no N/X/CB theorem
or sufficient source upper bound follows here. No novelty is asserted.
