# F1 continuation03 — first lower cosine grade

AUTHOR-UNVERIFIED. Same helper home and Stage08. No descendants or submission.
The original deadline is cancelled; no replacement deadline is imposed.

## First exact formula (working record)

Put g_lambda=lambda g, p_j=q+3j, and let V_d(lambda) be the normalized
formal q-column of the complete recurrence, used only as a coefficient
device. Write V_d^[a]=[lambda^a]V_d, with every negative superscript zero.
For each wall and each degree N the complete coefficient equation is

    sum_(d+3A+4B=N) a_i^A g_i^B/(A!B!)
          D_(w_i)^(A+B) V_d^[a-B](v_i)=0.                 (3.1)

Here g_1=0, g_2=g, and the sum includes A=B=0. The full PDE is

    Delta_perp V_d^[a]=-k^2 V_(d-2)^[a]
       -sum_(h>=0)(h+1)kappa^h X^h L V_(d-2-h)^[a].       (3.2)

At N=q+3j+3 and a=j-1, an input degree q+3i+s of cosine deficit h
has B=j-1-i+h and obeys exactly

    s+B+3A+3h=6.                                         (3.3)

Thus only h=0,1,2 can enter. For h=2, (3.3) forces s=A=B=0:
the current undetermined harmonic at degree N vanishes on the rays.
All displaced sources therefore use only the complete first lower grade
and the known top grade. This finite list is the starting point for the
full inhomogeneous operator, including both intervening degree rows.

Further derivation in progress. No convergence claim is made here yet.
