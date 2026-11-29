# Rebuild index.html from index.src.html, recomputing the CSP sha256 hashes.
# Usage: python3 build.py   (edit index.src.html, never index.html directly)
import re,hashlib,base64,sys
src=open('index.src.html',encoding='utf-8').read()
assert src.count('<script>')==2 and src.count('<style>')==1, 'literal tag text outside blocks'
h=lambda x:"'sha256-"+base64.b64encode(hashlib.sha256(x.encode('utf-8')).digest()).decode()+"'"
scripts=re.findall(r'<script>(.*?)</script>',src,re.S)
styles=re.findall(r'<style>(.*?)</style>',src,re.S)
assert len(scripts)==2 and len(styles)==1
markup=re.sub(r'<(script|style)>.*?</\1>','',src,flags=re.S); assert 'style="' not in markup, 'inline style attr found'
csp=("default-src 'none'; script-src "+' '.join(h(x) for x in scripts)+"; style-src "+h(styles[0])+
     "; font-src 'self'; img-src 'self' data:; connect-src 'self' https://cloudflare-dns.com https://dns.google; "
     "manifest-src 'self'; base-uri 'none'; form-action 'none'; upgrade-insecure-requests")
out=src.replace('%%CSP%%',csp)
open('../docs/index.html','w',encoding='utf-8').write(out)
print(csp); print(len(out),'bytes')
