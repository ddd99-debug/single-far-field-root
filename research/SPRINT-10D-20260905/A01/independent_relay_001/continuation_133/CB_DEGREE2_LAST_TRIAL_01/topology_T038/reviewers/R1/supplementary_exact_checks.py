"""Additional R1 rational checks. No scans, floats, or external imports."""
from fractions import Fraction as F
import json, pathlib, datetime, hashlib
out=[]
def check(name,left,right):
    item={'check':name,'left':str(left),'right':str(right),'pass':left<right}
    out.append(item); print(json.dumps(item)); assert item['pass'],name
r=F(1,10000); v=1+37*r
check('actual w-segment N_w coefficient, conservative 37u',1+144*v+72*r,F(146))
check('actual w-segment D2_w coefficient, conservative 37u',4+(576+6*r)*v+288*r+3*r*r,F(583))
check('actual w-segment D1 deviation',2*37*r+(37*r)**2+v*r+72*r,F(15,1000))
check('actual w-segment D2 deviation',4*v*r+288*(2*37*r+(37*r)**2)*r+3*(v*v+1)*r*r+288*v*r*r+3*v*r**3+20736*r*r+216*r**3,F(1,1000))
check('actual w-segment F_w',146*r/F(99,100)+F(103,100)*583*r/F(99,100)**2+3*(v*v+72*r)/F(98,100)**2,F(10))
u=F(1,100000)
# At pi<=4, normalized denominator factors are bounded coefficientwise
# by (1+u)(1+5u)(1+3u+3u^2)(1+11u+31u^2).
check('source denominator |D0-1|/u at a>=100000',((1+u)*(1+5*u)*(1+3*u+3*u*u)*(1+11*u+31*u*u)-1)/u,F(24))
check('source numerator |N0/a^3-4i|/u',41+124*u+108*u*u,F(42))
check('source a^3 L0 error coefficient',15*4*(42+4*24),9000)
check('source real elimination error coefficient',9000+77*132,20000)
check('old reciprocal K6<32*10^9',125000+2*(125000+9)**2,32*10**9)
check('old matrix L<4*10^11',10*(32*10**9+1000),4*10**11)
check('new row error delta<1',(F(10**27)+77*4*10**11)/10**50+F(5992,10**25),1)
check('all-root old remainder real functional<4',F(77,8*3),4)
check('Brouwer center |a zN-zinf|<1',8*(F(1,128)+F(2,64)),1)
check('angular quadratic bound <=800 a for a>=1',F(15,2)*(2*(9+36)+4),800)
root=pathlib.Path(__file__).resolve().parents[5]
packet=root/'results/c018_topology/T038/review_packet001'
hashes=[]
for line in (packet/'CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines():
    h,p=line.split(None,1); p=p.strip()
    actual=hashlib.sha256((packet/p).read_bytes()).hexdigest()
    hashes.append({'path':p,'expected':h,'actual':actual,'match':h==actual})
assert all(x['match'] for x in hashes)
source=json.loads((packet/'SOURCE_BINDING.json').read_text(encoding='utf-8-sig'))
source_match=[]
for x in source['sources']:
    p=packet/x['packet']; raw=p.read_bytes()
    source_match.append({'packet':x['packet'],'sha256_match':hashlib.sha256(raw).hexdigest()==x['sha256'],'length_match':len(raw)==x['bytes']})
assert all(x['sha256_match'] and x['length_match'] for x in source_match)
result={'time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':out,'all_passed':True,'packet_checksums':hashes,'source_binding_packet_matches':source_match,'original_source_files_not_opened':True,'exact_check_files_hash_only':True}
pathlib.Path(__file__).with_name('SUPPLEMENTARY_EXACT_RETURN.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'exact_checks':len(out),'all_passed':True,'packet_hashes_verified':len(hashes),'source_bindings_verified':len(source_match)}))
