import re, os, urllib.request, sys
BASE='https://cdn.jsdelivr.net/npm/@splinetool/runtime@2.0.37/build/'
seen=set(); queue=['runtime.js']; total=0
while queue:
    name=queue.pop(0)
    if name in seen: continue
    seen.add(name)
    try:
        req=urllib.request.Request(BASE+name, headers={'User-Agent':'curl/8'})
        data=urllib.request.urlopen(req, timeout=60).read()
    except Exception as e:
        print('FAILED', name, e); continue
    open(name,'wb').write(data)
    total+=len(data)
    for m in re.findall(rb'from\s*"\./([^"]+)"', data) + re.findall(rb'import\s*"\./([^"]+)"', data) + re.findall(rb'import\("\./([^"]+)"\)', data):
        n=m.decode()
        if n not in seen: queue.append(n)
print('files:', len(seen), 'total %.0f KB'%(total/1024))
for f in sorted(seen): print('  %-40s %6.0f KB'%(f, os.path.getsize(f)/1024))
