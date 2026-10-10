"""R1 exact old-radius application checks. No author checks/code are used."""
from fractions import Fraction as F
import json, pathlib, hashlib, datetime
OUT=pathlib.Path(__file__).resolve().parent
ROOT=OUT.parents[5]
PACKET=ROOT/'results/c018_topology/T038/review_packet002'
records=[]
def lt(name,left,right):
    rec={'name':name,'left':str(left),'right':str(right),'relation':'<','pass':left<right}
    records.append(rec); print(json.dumps(rec)); assert rec['pass'],name
def eq(name,left,right):
    rec={'name':name,'left':str(left),'right':str(right),'relation':'=','pass':left==right}
    records.append(rec);print(json.dumps(rec));assert rec['pass'],name

# Old author's constants in the coordinate order C2,R3,R4,Cstar.
eq('old bracket equals M coefficientwise',[16,64*7,256*7,1024*1000],[16,448,1792,1024000])
# C_B=9+3E[(36E+1)^2+72], coefficient order 1,E,E^2,E^3.
eq('old C_B polynomial matches',[9,3*(1+72),3*72,3*36**2],[9,219,216,3888])
eq('old C2 exponential addition',6*36,216)
eq('R4',2**3*48**4,42467328)
lt('new freeze radius threshold term exceeds old squared rank term',2816**2,(128*56)**2)
# 128L6-64D6 = 640K6+1216000 >0 for K6>0.
eq('L6/D6 distinction linear coefficient',128*10-64*10,640)
eq('L6/D6 distinction constant coefficient',128*10000-64*1000,1216000)
lt('ceil separation gap from A0>=100000 and pi>3',1,F(2*100000,3))

C6upper=F(12330,72)*3**6
lt('C6 bound',C6upper,125000)
K6upper=125000+2*(125000+9)**2
lt('K6 bound',K6upper,32*10**9)
L6upper=10*(32*10**9+1000)
lt('L6 bound',L6upper,4*10**11)
a_lower=497664*F(8,3)**108
lt('OLD a>10^50 without pi factor',10**50,a_lower)
Rupper=110000*F(157985,4)*3**36
lt('R bound',Rupper,10**27)
lt('1000 C36 threshold paid by R',1000*F(157985,4)*3**36,Rupper)
lt('Lambda36 reciprocal threshold paid',2*(235+F(157985,4)*3**36),10**50)
lt('Cauchy disk threshold paid',20000,10**50)
lt('W80 threshold paid using exp(108)/exp(80)=exp(28)',80,497664*F(8,3)**28)
a=10**50;sqrt_a=10**25;Lu=4*10**11
matrix=F(Lu,a)+F(56,sqrt_a)
lt('OLD matrix difference <1/64',matrix,F(1,64))
lt('Neumann inverse bound <8',F(4)/(1-4*matrix),8)
lt('OLD actual Newton center displacement <1',8*(F(132,a)+2*matrix),1)
lt('OLD finite row error <1',F(10**27+77*Lu,a)+F(5992,sqrt_a),1)
lt('OLD source anchor error <1',F(20000,a),1)

# Exact changed sign and nonlinear payments, with no pi divisors.
eq('changed linear cost at pi^2>9',-F(15,2)*9+1+F(77,8)+4,-F(423,8))
eq('quadratic payment factor',F(16,128*100),F(1,800))
cubic=F(2560000,497664)*F(3,8)**28
lt('OLD cubic cost <1e-8 without pi factor',cubic,F(1,10**8))
eq('OLD quartic payment',F(7680,8*1792),F(15,28))
eq('OLD full-current-wall payment',F(3072000,8*1024000),F(3,8))
budget=F(1,800)+F(1,10**8)+F(15,28)+F(3,8)
lt('complete OLD nonlinear budget <1',budget,1)
eq('weaker final bound',-F(423,8)+1,-F(415,8))
lt('weaker final bound still below -50',-F(415,8),-50)

# Geometry at a>=100000; use pi^2<10 and the old G1<=40,G2<=120.
g_a=F(100000);z=4/g_a;rmin=g_a-z;rmax=g_a+z
denom=rmax+F(10,4)*(40+120)+F(10,2)*40**2/rmin
lt('reach denominator <2a at baseline threshold',denom,2*g_a)
lt('reach numerator >a^2/2 at baseline threshold',g_a*g_a/2,rmin*rmin)
lt('gap pi-4/a>pi/2 using pi>3',z,F(3,2))
lt('exclusive witness condition 4/a<pi/4',z,F(3,4))
lt('J bound implies G1<40',32+F(8,316),40)
lt('J bound implies G2<120',96+F(24,316),120)
lt('quadratic reverse neighbors lambda<36',32+F(28,316)+F(6,100000),36)
lt('cubic reverse band lambda<80',72+F(30,316)+F(3,100000),80)
lt('quartic radial factor <6',1+F(16,316)+F(2,100000),6)

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
hashes=[]
for line in (PACKET/'CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines():
    h,p=line.split(None,1);actual=digest(PACKET/p.strip())
    hashes.append({'path':p.strip(),'sha256':actual,'matches':actual==h})
assert all(x['matches'] for x in hashes)
binding=json.loads((PACKET/'SOURCE_BINDING.json').read_text(encoding='utf-8'))
assert all(digest(PACKET/x['path'])==x['sha256'] and (PACKET/x['path']).stat().st_size==x['bytes'] for x in binding['files'])
oldbind=json.loads((PACKET/'old_instance_source/authors/A/DEPENDENCY_BINDING.json').read_text(encoding='utf-8'))
assert oldbind[0]['sha256']==digest(PACKET/'packet001/old/P2_COMPLETE_WALL.md')
assert oldbind[1]['sha256']==digest(PACKET/'packet001/old/P3_UNIFORM_ASYMPTOTIC.md')
oldsource=json.loads((PACKET/'old_instance_source/SOURCE_BINDING.json').read_text(encoding='utf-8'))
for x in oldsource['files']:
    name=x['original_repository_path'].split('/')[-1]
    p=PACKET/'old_instance_source/authors/A'/name
    assert digest(p)==x['sha256'] and p.stat().st_size==x['bytes']
result={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'arithmetic':'integer and Fraction only','kind':'independent old-radius application checks, not a PDE numerical certificate','checks':records,'all_passed':True,'packet_hashes':hashes,'source_binding_verified':True,'old_P2_P3_binding_verified':True,'old_instance_source_hashes_verified':True,'remote_commit_attestation_performed':False,'author_check_contents_read':False}
(OUT/'EXACT_RETURN.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'mathematical_checks':len(records),'all_passed':True,'packet_checksum_entries':len(hashes),'old_instance_and_dependency_binding':'MATCH'}))
