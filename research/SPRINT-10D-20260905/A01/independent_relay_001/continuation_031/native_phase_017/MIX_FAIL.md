# Preserved exploratory mixing-code failure

mix.py/mixlib.py/mix.json are retained. The parameter u=Re(zeta) was unintentionally overwritten by the local real plane coefficient variable named u. Thus the reported varying-u experiments did not vary the intended real mixing parameter and are rejected. The u=0 phase pair remains separately reproduced in probe and corrected mix2. No old finite output was used as an infinite-system verdict. mix2.py/mixlib2.py rename the plane coefficient temporaries and retain the final iteration error; nonconvergence is not treated as physical nonexistence.
