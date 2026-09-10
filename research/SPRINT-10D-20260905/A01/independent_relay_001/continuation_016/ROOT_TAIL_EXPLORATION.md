# Root exploratory tail calculation — not an accepted theorem

The following is a prospective asymptotic calculation, recorded while the
independent native actual-tail attack runs. It is not a premise of M95, and
does not decide either QTAIL. Constants and remainders below have not been
proved uniformly. Its purpose is to identify a cancellation that a naive
growth argument must confront.

Use the exact m=0 inverse notation in the final native PROOF: q_j=h_j(b)/h_j(a),
d_j=conjugate(q_(j+2))-conjugate(q_j), and plane forcing
G_j=(-i)^j [j_j(b)-conjugate(q_j)j_j(a)]/2. With R=b^2/a,
the usual fixed-radius large-degree leading terms suggest

    q_j ~ (a/b)^(j+1),
    d_j ~ -(1-a^2/b^2)(a/b)^(j+1),
    f_j=(G_j-G_(j+2))/d_j
       ~ -b/[2a(1-a^2/b^2)] (-i)^j R^j/(2j+1)!!,
    x_n ~ f_(n-2).

The last line requires a quantitative estimate for the actual infinite
inverse and is not justified just by its invertibility. These expressions
suggest an angular exponential scale R at the inner sphere, but that scale
alone cannot prove growth of the nonlinear imaginary source.

Indeed, at either wall u=conjugate(v) as amplitudes, whereas radial derivatives
were taken before restriction. The exact quadratic scalar source is

    g=2 Im(v u_r + u v_r)/(A rho).

Replacing both radial derivatives by the same real multiplier makes the
expression inside Im real and gives zero. Equivalently, an artificial
relation u_r=conjugate(v_r) would cancel this imaginary part identically.
The actual radial derivatives do not obey that relation merely because the
wall values are conjugate. Thus an asymptotic proof must retain the difference
between the two angular-sector radial operators and the incident contribution,
including subleading terms that survive this cancellation. Multiplying upper
bounds, reading off a factorial scale, or treating a finite large scalar trace
as nonrapid misses that issue.

No claim of nonzero leading coefficient, two-sided source asymptotic, or
unbounded-degree lower bound is made. A useful next exact input would be a
uniform asymptotic expansion of this surviving commutator/incident term with
a remainder smaller than its asserted leading coefficient. The native lane
is free to use a different method. The original fixed-plane endpoint stays
unresolved, independently of whether this particular affine-path tail fails.
