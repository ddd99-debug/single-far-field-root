"""Repair of run001 absolute-grid underresolution, same fixed mathematical scheme.
Run001 and its AssertionError remain immutable. No geometry/order change.
"""
import integrate_certificate_001 as cert
import traceback
cert.BITS=768
cert.DEN=1<<cert.BITS
cert.OUT=cert.ROOT/'lead'/'certificate002'
cert.OUT.mkdir(parents=True,exist_ok=True)
cert.PI=cert.pi_interval()
if __name__=='__main__':
 try: cert.main()
 except BaseException:
  (cert.OUT/'ERROR.txt').write_text(traceback.format_exc(),encoding='utf-8'); raise
