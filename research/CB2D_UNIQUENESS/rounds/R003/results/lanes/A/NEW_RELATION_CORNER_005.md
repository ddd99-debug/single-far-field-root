# R003/A new relations from the negative corner input

For the ACTUAL unwrapped source path from u to v=t+nL,

    A=integral_u^v J((gamma(v)-gamma(s))(conj(gamma(u))-conj(gamma(s))))q(s)ds,

and B uses conj(q). At nonisolated actual contacts with lambda=du/dt<0,

    0=q(t)-lambda q(u)+integral_u^v J'(r_s)
      [tau(t)(conj(gamma(u))-conj(gamma(s)))
       +lambda conj(tau(u))(gamma(t)-gamma(s))]q(s)ds,

with its full second-phase companion. The complete kernel derivatives satisfy

    A_vu=-(k^2/4)tau(v)conj(tau(u))A,
    C_v=-(B A_v-A B_v)/4, C_u=-(B_u A-A_u B)/4.

Both action derivatives vanish at A=B=0. Reflection swaps the ordered pair and reverses the actual path; it supplies no same-point positive norm.

There is a global conditional obstruction: a closed negative circuit with positive source winding m and negative opposite-source winding -n has product winding m+n>0. Its continuous actual R changes by 2pi i(m+n), contradicting source uniqueness of R at a returned point with H or H# nonzero.

For an actually GIVEN negative corner arc, write arg(gamma(t)-a0)=2pi t/L+b(t) with bounded periodic b. Then

    Delta t-Delta u <= L/(2pi)[osc(Im R)+2 osc(b)].

The actual source equations bound R whenever max(|H|,|H#|) stays positive. Infinite source variation instead forces Im R to positive infinity and both H,H# to zero at every cluster pair. This isolates the exceptional endpoint set but does not remove it or construct a global circuit.
