# An exact reciprocal-unitary pair with the minimal common distributional inputs

Fix k>0, d in S^2 and alpha=k/(2*pi). Put H=L^2(S^2,dS), with inner
product (h,v)=integral h*conjugate(v), linear in its first argument.
Let (Jh)(theta)=conjugate(h(-theta)), extended to distributions, and
let delta_d denote the Dirac distribution at d.

There exist two distinct operators F_1,F_2 on H with kernels K_1,K_2
and the following properties.

1. Each F_j is compact, normal and injective with dense range.
   Each K_j extends to an entire function on C^3 cross C^3 and obeys
   K_j(theta,eta)=K_j(-eta,-theta) for real unit vectors.
2. S_j=I+i*alpha*F_j is unitary and S_j^*=J*S_j*J. In particular
   F_j-F_j^*=i*alpha*F_j^*F_j=i*alpha*F_j*F_j^*.
3. The Hermitian real part Re F_j=(F_j+F_j^*)/2 is strictly negative:
   (Re F_j h,h)<0 for every nonzero h in H.
4. The prescribed d-columns agree and are nonzero:
   F_1 delta_d=F_2 delta_d=a!=0. Their (-d)-columns differ.
5. The common-input equality kernel on all distributions is exactly

       ker_(D'(S^2))(F_2-F_1)
           =span_C{delta_d, J*S_1*delta_d}
           =span_C{delta_d, delta_-d-i*alpha*Ja}.

   Consequently F_2-F_1 is injective on H: no nonzero L^2 incident
   density has the same response for both operators.

The construction is auxiliary. No F_j is asserted to be the scattering
operator of any sound-soft obstacle. It shows that the listed full
operator identities, kernel analyticity, injectivity, dense range and
negative real part do not force any additional common input beyond
the two distributional inputs required by reciprocity and unitarity.
The original physical uniqueness/counterexample problem is unresolved.
