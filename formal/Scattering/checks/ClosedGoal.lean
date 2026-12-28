import SFF
open SingleWave
#check @from_construction
#check @from_iterates
#print MainStatement
example : MainStatement := @from_construction
example : MainStatement := @from_iterates
#check @from_finite
example : MainStatement := @from_finite
