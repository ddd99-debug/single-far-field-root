# Same-certificate interpolation efficiency note (author research)
For n Chebyshev roots in [-h,h], omega(z)=2^(1-n) h^n T_n(z/h).
On |z|=tau>h, put a=tau/h and choose w with z/h=(w+w^-1)/2, |w|>1.
Since a<= (|w|+|w|^-1)/2, |w|>=a+sqrt(a^2-1)=lambda.
Thus |T_n(z/h)| >= (lambda^n-lambda^-n)/2, whereas |T_n(x/h)|<=1 on the real interval.
The ordinary contour remainder therefore gives
  ||f-I_n f|| <= [2 tau/(tau-h)] M /(lambda^n-lambda^-n).
This improves the crude product lower bound; it uses the same one-complex-coordinate disk only.
Tensor telescoping then multiplies by 1+L, where L is the certified univariate Lebesgue bound; node errors multiply by L^2.
For tau=1/20,h=1/32,n=24, lambda>71/25 follows from 71/25+25/71<16/5.
Using L=16/5, M0=7000,M1=2100000 gives E0<1/400000 and E1<1/1500 (exact code below checks).
This permits 32 partitions per coordinate and 24 nodes/partition (3,538,944 nodes over six faces), rather than 64*16 (6,291,456).
The Lebesgue L=16/5 still needs the actual checker at n=24; no numerical theorem is asserted here. This is an efficiency option for later full-box certification, not a reason to discard current running evidence.
