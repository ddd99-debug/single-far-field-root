# C098 A: actual K40 axis checkpoint

AUTHOR_RESEARCH; RH_MODE=RETHLAS_ONLY; requested gpt-6-astra/ultra,
fork none, backend execution identity UNKNOWN. No child/model/verifier calls.

The complete fixed source is used. Put t=kr, sigma=+1 or -1 and

    J_l=(2l+1)!! j_l(40)/40^l,
    H_l(t)=t^(l+1) h_l^(1)(t)/(2l-1)!!,
    W_l(t)=(40/t)(1600/t)^l/(2l-1)!!.

Then exactly

    F_sigma(t)=exp(sigma*i*t)
       -sum_(l>=0)(sigma*i)^l W_l(t) J_l H_l(t)/H_l(40).

All factors are explicitly computable without dividing a tiny coefficient by a
huge Hankel value. H_0=-i exp(it), H_1=-(t+i)exp(it), and
H_(l+1)=H_l-t^2 H_(l-1)/[(2l-1)(2l+1)]. J_l is its convergent alternating
power series. The exact positive Hankel modulus identity gives |H_l(40)|>=1.

For t in [a,b], a>0, the magnitude of the lth scattered term is at most

    M_l(a,b)=(40/a)(1600/a)^l/(2l-1)!!
                    exp[b+800/(2l+3)].

Its consecutive ratio is <=1600/[a(2l+1)]. Thus if the first omitted order L
satisfies q=1600/[a(2L+1)]<1, the entire omitted tail is <=M_L/(1-q).
This is a bound on all omitted modes, not a choice of a finite physical source.
Derivatives and refined bounds are being developed in DERIVATIONS.md.

## Actual preliminary values

240-decimal fixed-point arithmetic, modes0--700, raw diagnostic01.jsonl:

| t | F_+(t) | F_-(t) |
|---|---|---|
|39|0.001626302224+0.000311812496i|1.305581936-1.132123764i|
|30|-1.917509170+1.670321069i|-1.778444016+0.534312597i|
|20|2250485.248-4378434.013i|6.689718540-11.02158363i|
|10|-1.211243198e19+1.129946561e18i|1.125078952e11-3.060465942e11i|
|5|7.174802490e31-1.643393785e31i|-2.592010759e24+1.320991917e24i|

At t=40, the computed derivatives are

    F_+'=-0.00155272797654745-0.000217253519089911i,
    F_-'=-1.52440997418002+1.29753206049768i.

The normalized recurrence independently yields F_sigma''(40)=-F_sigma'(40)/20
from the radial PDE and identically zero angular trace there. Hence the outer
sphere passes the phase condition exactly, as it must. These values currently
have no implemented rounding enclosure: they are diagnostics only.

At t=5 individual terms reach about1e68; the smaller negative-axis sum is about
1e24. Forty-four digits cancel. Near zero the required order and precision grow,
so fixed truncation/precision must not be extrapolated. The first1800-mode
800-digit run in diagnostic02.jsonl is preserved but its t<=1 outputs are NOT
trusted because the analytical tail is too large. A larger bounded rerun is in
progress. This is a truncation failure, not evidence of an axis root.

## First open arrow

Exclude every wall-compatible zero on one whole ray (0,40), including the
oscillatory summed inner endpoint. No such complete exclusion has been proved.
Next: exact rounding intervals, compact-interval zero exclusion, and a genuinely
summed endpoint representation. Odd degenerate zeros remain within the problem.
