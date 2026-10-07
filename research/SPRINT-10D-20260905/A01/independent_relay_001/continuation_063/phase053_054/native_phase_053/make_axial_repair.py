from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
src=(p/'tangent_search.py').read_text(encoding='utf-8')
assert src.count("P/'joint_a.json'")==1
new=src.replace("P/'joint_a.json'","P/'tangent_b.json'").replace("name='tangent_b'","name='tangent_c'").replace("P/'JACOBIAN.json'","P/'JACOBIAN_AXIAL.json'")
insert='''
BaseJoint=Joint
class Joint(BaseJoint):
    def geometry(self,x,n=2049):
        mus=[math.cos(PI*j/(n-1)) for j in range(n)]
        low=min(self.radii(x,u)[1]*u for u in mus)
        high=x[14]+max(self.cr(x,u)*u for u in mus)
        Ra=math.exp(x[0]+sum(map(abs,x[1:5])));Rb=math.exp(x[5]+sum(map(abs,x[6:10])));Rc=math.exp(x[10]+sum(map(abs,x[11:14])))
        La=Ra*sum(abs(x[l])*l*(l+1)/2 for l in range(1,5));Lb=Rb*sum(abs(x[5+l])*l*(l+1)/2 for l in range(1,5));Lc=Rc*sum(abs(x[10+l])*l*(l+1)/2 for l in range(1,4))
        margin=(La+Lb+Ra+1+Rb+Lc+Rc)*PI/(2*(n-1))
        return {'target_min_z_sample':low,'common_max_z_sample':high,'separation_bound_float':low-high-margin,'lipschitz_margin_float':margin,'bound_type':'axial planes; floating evaluation, not interval certificate'}

'''
new=new.replace("if __name__=='__main__':",insert+"if __name__=='__main__':")
(p/'tangent_axial.py').write_bytes(new.encode())
(p/'AXIAL_REPAIR.json').write_text(json.dumps({'source':'tangent_search.py','source_sha256':hashlib.sha256(src.encode()).hexdigest(),'output':'tangent_axial.py','output_sha256':hashlib.sha256(new.encode()).hexdigest(),'changes':['start from completed tangent_b','separate output tangent_c and JACOBIAN_AXIAL','replace enclosing-sphere separation by actual axial-plane Lipschitz bound'],'unchanged':['unit plane','both old response blocks','mass and volume equations','all source kernels and full derivative re-solves']},indent=2))
print('Prepared separate axial geometry repair; predecessor source not modified.')
