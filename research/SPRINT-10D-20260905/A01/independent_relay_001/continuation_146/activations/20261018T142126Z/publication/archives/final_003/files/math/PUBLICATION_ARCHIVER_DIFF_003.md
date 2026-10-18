# Run-local GET transport retry change

No HTTP-error or write retry, no model request, no shared policy/configuration change. Frozen old helper and failed snapshots are retained.

```diff
--- archive_nonmodel_001.py
+++ archive_nonmodel_002.py
@@ -7,6 +7,7 @@
 from datetime import datetime, timezone
 import argparse, base64, hashlib, importlib.util, json, os, re, sys
 import urllib.request, urllib.error, urllib.parse
+import time, ssl, http.client
 
 def longpath(p):
     value=str(Path(p).absolute())
@@ -80,16 +81,27 @@
         data=None if body is None else enc(body), method=method,
         headers={'Authorization':'Bearer '+p.CREDENTIAL, 'Accept':'application/vnd.github.raw+json' if raw else 'application/vnd.github+json',
                  'Content-Type':'application/json','X-GitHub-Api-Version':'2022-11-28'})
-    started=now(); data=b''; status=None
-    try:
-        with urllib.request.urlopen(request,timeout=60) as response: data=response.read(); status=response.status
-    except urllib.error.HTTPError as exc:
-        status=exc.code
-        if missing and status==404: return None
-        raise ValueError('HTTP '+str(status)+' at '+path+'; no automatic retry') from None
-    finally:
-        with (OP/'HTTP_LOG.jsonl').open('a',encoding='utf-8') as f:
-            f.write(json.dumps({'at':started,'method':method,'path':path,'status':status,'response_bytes':len(data),'response_sha256':sha(data),'authorization_not_saved':True})+'\n')
+    attempts=3 if method=='GET' else 1
+    for attempt in range(1,attempts+1):
+        started=now(); data=b''; status=None
+        try:
+            with urllib.request.urlopen(request,timeout=60) as response: data=response.read(); status=response.status
+        except urllib.error.HTTPError as exc:
+            status=exc.code
+            if missing and status==404: return None
+            # No retries for permissions, rate limits, server HTTP responses, or writes.
+            raise ValueError('HTTP '+str(status)+' at '+path+'; no automatic retry') from None
+        except (urllib.error.URLError, TimeoutError, ConnectionError, ssl.SSLError, http.client.IncompleteRead) as exc:
+            if method!='GET' or attempt>=attempts: raise
+            delay=2*attempt
+            with (OP/'GET_TRANSPORT_RETRY.jsonl').open('a',encoding='utf-8') as f:
+                f.write(json.dumps({'at':now(),'method':method,'path':path,'failed_attempt':attempt,'max_attempts':attempts,'error_type':type(exc).__name__,'transport_error':str(exc),'backoff_seconds':delay,'permission_or_HTTP_error_retried':False,'authorization_not_saved':True})+'\n')
+            time.sleep(delay)
+        else:
+            break
+        finally:
+            with (OP/'HTTP_LOG.jsonl').open('a',encoding='utf-8') as f:
+                f.write(json.dumps({'at':started,'method':method,'path':path,'attempt':attempt,'status':status,'response_bytes':len(data),'response_sha256':sha(data),'authorization_not_saved':True})+'\n')
     return data if raw else json.loads(data)
 
 class Trees:
```
