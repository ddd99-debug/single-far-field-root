# R003/A new actual-source relation

Keep the SAME S, P=(z-a0)(w-conj(a0)), exp R=P. In comparable double escape let T=exp(Log(P)/2) be the principal square root and N=(R-Log(P))/(2pi i) the ACTUAL integer sheet. Let I_+ and I_- denote the actual q or conjugate(q) source integrals against H_0^(1)(k eta_a) and H_0^(2)(k eta_a), with eta_a=T exp((ell_a+ell_a*)/2).

The coefficient-one opposite phases imply exactly

    16 = N(1-N) I_+[q] I_+[conj(q)]
       +(1-N^2) I_+[q] I_-[conj(q)]
       -N^2 I_-[q] I_+[conj(q)]
       -N(1+N) I_-[q] I_-[conj(q)].

The source estimates |I_+|<=C |T|^(-1/2) exp(-k Im T) and |I_-|<=C |T|^(-1/2) exp(k Im T) force |T| bounded when N=0. The other sheets retain exponentially growing same-sign terms. This is a new pointwise source-specific exclusion, not a regular-end theorem.

In addition, A=R-2log(rho) has Re A>0, and for each 0<p<1,

    integral |A|^p d omega_n <= sec(pi p/2) Re(A(s0)^p).

For 0<sigma<1 the same arrival measure therefore reproduces A^sigma and log(1+A) exactly. It need not integrate N^2 or the separate original source terms. The missing step is the global original-source uniform-integrability bound specified in FOLLOWUP_RESULT.md.
