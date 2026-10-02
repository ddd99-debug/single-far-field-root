# Conditional all-scale sign calculation for the proposed edge equation

This is an exact algebraic estimate conditional on the general-b edge identity being proved. It does not inherit acceptance from the unshifted identity or the historical C033 theorem.

Set b(psi)=-2/5+tau*cos(psi)*sin(psi), 0<tau<=1/20, N>=2, M=(N+1)(N+3), and lambda=(ka)^2>0. The general-b operator under test is

    L_N A=a0*A''-(N+1)*a0'*A'+[lambda*c0+V_N]*A,
    a0=b(1+2b), c0=1-b+2b^2,
    V_N=-M/8+b/4+(N+2)^2*b^2/2-5M*b^3-2M*b^4
          +(N^2-1)*(b')^2/2-(N+1)*(1+4b)*b''/2.

Let t=-b. Then 3/8<=t<=17/40, |b''|<=1/10, and |1+4b|<=7/10. The function 5t^3-2t^4 is increasing on this interval, as its derivative is t^2(15-8t)>0. Therefore

    -1/8+5t^3-2t^4 >=203/2048,
    t^2/2>=9/128, -t/4>=-17/160.

The (b')^2 term is nonnegative. Consequently

    V_N >=(203/2048)M+(9/128)(N+2)^2-17/160-7(N+1)/200
         =(347/2048)M-23/640-7(N+1)/200.

Writing n=N-2>=0, the last quantity is exactly

    (347/2048)n^2+(347/256-7/200)n+12/5+29/51200.

Thus V_N>12/5 for every N>=2, independently of k,a and the possible size of N. Also c0>1 and

    -3/32<=a0<=-51/800<0.

The smooth positive periodic weight mu=(-a0)^(-(N+2)) satisfies

    (mu*a0)'=-(N+1)*mu*a0'.

For any smooth complex periodic A, integrating the proposed equation against mu*conj(A) over the whole contact circle therefore gives

    Re integral mu*conj(A)*L_N A
       =integral (-mu*a0)|A'|^2
          +integral mu*(lambda*c0+V_N)|A|^2.

Both integrands are nonnegative, and the second is strictly positive wherever A is nonzero. Thus the proposed equation has no nonzero smooth periodic solution for any N>=2. No phase assumption, upper cutoff on N, small k*a hypothesis, shell spectral simplicity, or uniform inverse has entered this sign calculation.

If the general-b compatibility is established for every possible leading degree N=2 mod4 of the actual two-wall field, the sign calculation is a strict obstruction for the named finite reflected SC pair. Until then the first unsupported arrow is that exact compatibility identity; this file records only the independent sign calculation.
