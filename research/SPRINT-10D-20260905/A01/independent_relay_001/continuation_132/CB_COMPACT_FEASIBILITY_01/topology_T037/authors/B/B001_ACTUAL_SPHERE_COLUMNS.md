# B001 — exact actual sphere source and full-return shape columns

AUTHOR_RESEARCH; RH_MODE=RETHLAS_ONLY; HISTORY_AWARE, targeted full inputs. Independent author B, not a nonauthor auditor. Request: gpt-6-astra / ultra; backend UNKNOWN. Memory service NOT_INITIALIZED under current no-retry boundary; append-only local evidence used. No descendants or Goal actions.

## Statement and normalization

Fix the original unit plane p=exp(ik d.x), k>0. Center is the origin and polar axis d. Set x=kr, mu=cos(theta), and G=kF/(4pi). For a ball of radius r the complete actual exterior solution is

U(R,mu)=sum_{l>=0}(2l+1)i^l [j_l(kR)-j_l(x) h_l(kR)/h_l(x)]P_l(mu), R>r.

Only the scattered term is outgoing. Its complete FF4 coefficient is F_l=(4pi i/k)(2l+1)j_l(x)/h_l(x). The Wronskian j_l h_l'-j_l' h_l=i/x^2 yields the material-outward derivative

q_l=-(2l+1)i^(l+1)k/[x^2 h_l(x)].

These signs agree with the proposed J037 formulas. Since h_0=-i exp(ix)/x and h_1=-exp(ix)(x+i)/x^2, at a=n pi, b=(n+1)pi:

F_0(a)=F_0(b)=0,
F_1(a)-F_1(b)=12pi^2/[k(a+i)(b+i)] != 0.

Consequently ||F_a-F_b||_L2(S2) >= sqrt(4pi/3) * 12pi^2/[k sqrt((a^2+1)(b^2+1))]. This is a lower bound from one actual coefficient, not a full residual upper bound. The anchor is NOT a full-data root or certified near-root.

## Full source return into finite outputs

Write a dimensionless REAL radial speed g=sum_j g_j P_j; its physical displacement is g/k. At the base sphere this is a real normal speed. Set Q_l=q_l/k. If C_{js}^l is the exact Legendre product coefficient in P_j P_s, then

D G_l[g]=-(-i)^(l+1)/h_l(x) * sum_{j,s} g_j Q_s C_{js}^l.

For a finite degree-J g and any fixed output l, selection |j-s|<=l<=j+s and even j+s+l makes this sum finite with s<=J+l. It does not truncate the actual normal source Q, the shape field, or the other outputs. The full derivative has every degree and is the outgoing Dirichlet solution with trace -g Q.

Let B_l(x)=sum_{m=0}^l [(l+m)!/(m!(l-m)!)](i/(2x))^m, so h_l=(-i)^(l+1)exp(ix)B_l/x. At x in pi Z_{>0},

D G_l[P_j]=sum_s (2s+1)(-1)^(s+1) C_{js}^l/[B_l B_s].

In particular, the complete low-output columns, with NO hidden source truncation, are

D G_0[P_j]=(-1)^(j+1)/B_j,
D G_1[P_j]=3(-1)^j/[(2j+1)B_1] * [j/B_{j-1}+(j+1)/B_{j+1}],

with the j=0 first term interpreted as zero. For the actual pair the columns are these at a and their negatives at b. Every g_j is REAL. Complex full row rank alone would not establish the required real rank.

## Dependencies and scope

Elementary separation, spherical Bessel Wronskian and three-term recurrence; the finite Hankel polynomial is independently reproduced in T035 lead/M002, read fully. Actual exterior uniqueness and domain-of-definition remain as in the task. Rotational invariance and uniqueness imply all m!=0 coefficients vanish identically for this axisymmetric physical family; they are not discarded outputs. No prior verdict is a premise.

## First unproved arrow

The displayed columns do not yet supply a real finite inverse, a nonlinear correction radius, a uniform protected family for all N, or a quantified complete residual decrease. Those are the next costs. This file is the first actual source calculation, not a terminal result.

## Reproduction

Use j_0=sin(x)/x, y_0=-cos(x)/x, the corresponding l=1 formulas, the three-term recurrence, the Wronskian, and mu P_j=((j+1)P_{j+1}+jP_{j-1})/(2j+1). No floating solve or mode truncation is involved.
