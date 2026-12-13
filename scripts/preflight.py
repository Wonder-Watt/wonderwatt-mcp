#!/usr/bin/env python3
"""Read-only MCP discovery; never calls tools or sends email. Run locally with Python 3."""
import json, urllib.request, urllib.error, argparse, sys
p=argparse.ArgumentParser(); p.add_argument('--url',default='https://app.wonderwatt.com/mcp'); p.add_argument('--protocol',default='2025-11-25'); a=p.parse_args()
session=None; protocol=None

def rpc(message):
    global session
    h={'Content-Type':'application/json','Accept':'application/json, text/event-stream','User-Agent':'WonderWatt-Preflight/1.0'}
    if session: h['Mcp-Session-Id']=session
    if protocol: h['MCP-Protocol-Version']=protocol
    req=urllib.request.Request(a.url,data=json.dumps({'jsonrpc':'2.0',**message}).encode(),headers=h,method='POST')
    with urllib.request.urlopen(req,timeout=45) as r:
        session=r.headers.get('Mcp-Session-Id') or session
        if r.status in (202,204): return None
        if 'text/event-stream' in r.headers.get('Content-Type',''):
            data=[]
            for line in r:
                line=line.decode().rstrip('\r\n')
                if line.startswith('data:'): data.append(line[5:].lstrip())
                elif not line and data:
                    obj=json.loads('\n'.join(data)); data=[]
                    if obj.get('id')==message.get('id') and ('result' in obj or 'error' in obj): return obj
            raise RuntimeError('No matching SSE response')
        return json.load(r)

def result(obj):
    if not obj or 'error' in obj: raise RuntimeError(str(obj))
    return obj['result']
try:
    init=result(rpc({'id':1,'method':'initialize','params':{'protocolVersion':a.protocol,'capabilities':{},'clientInfo':{'name':'wonderwatt-preflight','version':'1.0'}}}))
    protocol=init['protocolVersion']; print('Requested:',a.protocol,'Negotiated:',protocol)
    if protocol!=a.protocol: print('NOTICE: server negotiated a different version; test client compatibility.')
    rpc({'method':'notifications/initialized'})
    all_tools=[]; cursor=None; i=2
    while True:
        res=result(rpc({'id':i,'method':'tools/list','params':{'cursor':cursor} if cursor else {}})); all_tools.extend(res['tools']); cursor=res.get('nextCursor'); i+=1
        if not cursor: break
        if i>30: raise RuntimeError('Too many pages')
    expected={'estimate_uk_install_cost','estimate_uk_solar_battery_roi','send_uk_roi_report','compare_uk_solar_battery_tariffs'}
    actual={t['name'] for t in all_tools}; print('Missing:',sorted(expected-actual),'Unexpected:',sorted(actual-expected))
    for t in all_tools:
        print(json.dumps({k:t.get(k) for k in ('name','title','description','annotations','inputSchema','outputSchema')},indent=2))
        if not t.get('title') or not t.get('annotations'): print('REVIEW: missing title or annotations')
    if actual!=expected: sys.exit(2)
except Exception as e:
    print('Discovery failed:',e,file=sys.stderr); sys.exit(1)
