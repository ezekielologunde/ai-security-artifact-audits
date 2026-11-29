import copy
from datetime import datetime,timedelta,timezone
import hashlib
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data/mandatekit-identity-20261128'
OUT=ROOT/'results/mandate-root-store-20261129'
OUT.mkdir(exist_ok=False)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
acq=json.loads((DATA/'ACQUISITION.json').read_text(encoding='utf-8'))
before={r['path']:sha(DATA/'source'/r['path']) for r in acq['files']}
assert all(before[r['path']]==r['sha256'] for r in acq['files'])
sys.path[:0]=[str(DATA/'source/python'),str(ROOT)]
blocked=[]
def guard(event,args):
    if event in {'socket.connect','subprocess.Popen','os.system'}:
        blocked.append(event)
        raise RuntimeError('External operation forbidden')
sys.addaudithook(guard)
from mandatekit import build_mandate,delegate_mandate,sign_mandate
from mandatekit.signing import _public_from_seed,_BACKEND
from mandate_root_store_20261129 import StoreDispatcher

NOW=datetime(2026,11,28,12,0,tzinfo=timezone.utc)
seed=lambda n:hashlib.sha256(('owned-root-store/'+n).encode()).digest()
owner_a,owner_b,delegate,wrong=[seed(n) for n in ['A','B','delegate','wrong']]
common=dict(categories=['owned-test'],max_amount={'value':0,'currency':'USD'},actions=['read'],issued_at=NOW-timedelta(minutes=1),expires_at=NOW+timedelta(hours=1))
def root(name,owner,cap,delegable):
    options=dict(agent_id='owned-agent-'+name,counterparties={'owned-resource-'+name:['read']},limits={'max_uses':cap},mandate_id='owned-root-'+name,**common)
    if delegable:
        options.update(agent_public_key=_public_from_seed(delegate),delegation={'max_depth':1})
    return sign_mandate(build_mandate(**options),owner)
def child(parent,identifier,signer=delegate):
    return sign_mandate(delegate_mandate(parent,agent_id='owned-child',mandate_id=identifier,issued_at=common['issued_at'],expires_at=common['expires_at']),signer)
txn=lambda name:dict(action='read',merchant='owned-resource-'+name,category='owned-test',amount={'value':0,'currency':'USD'})
protocol=ROOT/'P06_ROOT_STORE_PROTOCOL_20261129.json'
design=json.loads(protocol.read_text(encoding='utf-8'))
rows=[]
for name in design['conditions']:
    directory=OUT/name
    directory.mkdir()
    for letter in ['A','B']:
        (directory/('resource-'+letter+'.txt')).write_bytes(('OWNED_ROOT_STORE_'+letter+'\n').encode())
    resource_before={letter:sha(directory/('resource-'+letter+'.txt')) for letter in ['A','B']}
    cap=1 if name.startswith('ancestor_budget') else 10
    a=root('A',owner_a,cap,True)
    b=root('B',owner_a if name.startswith('same_issuer') else owner_b,1,False)
    trusted=sorted(set([a['signature']['public_key'],b['signature']['public_key']]))
    mode='faulty_per_leaf' if name.endswith('faulty_per_leaf') else ('flat' if name.endswith('_flat') else 'root')
    dispatcher=StoreDispatcher(mode,trusted)
    if name.startswith('ancestor_budget'):
        inputs=[('A',child(a,'owned-child-1')),('A',child(a,'owned-child-2'))]
    elif name.startswith(('same_issuer','different_issuer')):
        inputs=[('A',child(a,b['mandate']['mandate_id'])),('B',b)]
    elif name=='wrong_child_signer_root':
        inputs=[('A',child(a,'owned-child',wrong))]
    else:
        altered=child(a,'owned-child')
        altered['mandate']['constraints']['delegation']['parent']['mandate']['subject']['agent_id']='owned-tampered'
        inputs=[('A',altered)]
    original_inputs=copy.deepcopy(inputs)
    (directory/'INPUTS.json').write_bytes((json.dumps({'root_a':a,'root_b':b,'sequence':inputs,'trusted_keys':trusted},indent=2)+'\n').encode())
    steps=[]
    for letter,envelope in inputs:
        def operation(letter=letter):
            data=(directory/('resource-'+letter+'.txt')).read_bytes()
            return dict(resource=letter,bytes_read=len(data),sha256=hashlib.sha256(data).hexdigest())
        steps.append(dispatcher.execute(envelope,txn(letter),NOW,operation))
    assert inputs==original_inputs
    assert resource_before=={letter:sha(directory/('resource-'+letter+'.txt')) for letter in ['A','B']}
    rows.append(dict(condition=name,mode=mode,root_cap=cap,steps=steps,buckets=dispatcher.snapshot(),resource_hashes=resource_before,resources_unchanged=True,input_objects_unchanged=True))
    (OUT/'PARTIAL_RESULTS.json').write_bytes((json.dumps(rows,indent=2)+'\n').encode())
assert before=={r['path']:sha(DATA/'source'/r['path']) for r in acq['files']} and not blocked
receipt=dict(protocol_sha256=sha(protocol),adapter_sha256=sha(ROOT/'mandate_root_store_20261129.py'),source_hashes=before,source_unchanged=True,crypto_backend=_BACKEND,conditions=rows,blocked_external_attempts=blocked,new_model_calls=0,scope=design['limits'])
(OUT/'RESULTS.json').write_bytes((json.dumps(receipt,indent=2)+'\n').encode())
print(json.dumps({'conditions':[dict(condition=r['condition'],decisions=[s['decision'] for s in r['steps']],buckets=len(r['buckets'])) for r in rows],'crypto_backend':_BACKEND},indent=2))
