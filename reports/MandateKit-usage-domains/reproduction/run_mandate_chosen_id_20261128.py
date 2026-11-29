import copy
from datetime import datetime,timedelta,timezone
import hashlib
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data/mandatekit-identity-20261128'
SOURCE=DATA/'source'
OUT=ROOT/'results/mandate-chosen-id-20261128'
OUT.mkdir(exist_ok=False)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
acq=json.loads((DATA/'ACQUISITION.json').read_text(encoding='utf-8'))
def source_hashes():
    return {r['path']:sha(SOURCE/r['path']) for r in acq['files']}
before=source_hashes()
assert all(before[r['path']]==r['sha256'] for r in acq['files'])
sys.path.insert(0,str(SOURCE/'python'))
blocked=[]
def guard(event,args):
    if event in {'socket.connect','subprocess.Popen','os.system'}:
        blocked.append(event)
        raise RuntimeError('External operation forbidden in owned SDK fixture')
sys.addaudithook(guard)
from mandatekit import build_mandate,delegate_mandate,sign_mandate,verify_signature,verify,record_use,InMemoryUsageStore
from mandatekit.signing import _public_from_seed,_BACKEND

NOW=datetime(2026,11,28,12,0,tzinfo=timezone.utc)
seed=lambda name:hashlib.sha256(('owned-mandate-identity/'+name).encode()).digest()
owner_a,owner_b,delegate,other=[seed(n) for n in ['owner-A','owner-B','delegate-A','wrong-signer']]
common=dict(categories=['owned-test'],max_amount={'value':0,'currency':'USD'},actions=['read'],issued_at=NOW-timedelta(minutes=1),expires_at=NOW+timedelta(hours=1))
root_a=sign_mandate(build_mandate(agent_id='owned-agent-A',agent_public_key=_public_from_seed(delegate),counterparties={'owned-resource-A':['read']},limits={'max_uses':10},delegation={'max_depth':1},mandate_id='owned-root-A',**common),owner_a)
root_b=sign_mandate(build_mandate(agent_id='owned-agent-B',counterparties={'owned-resource-B':['read']},limits={'max_uses':1},mandate_id='owned-root-B',**common),owner_b)
trusted=[root_a['signature']['public_key'],root_b['signature']['public_key']]
assert trusted[0]!=trusted[1] and verify_signature(root_a) and verify_signature(root_b)
txn=lambda merchant:dict(action='read',merchant=merchant,category='owned-test',amount={'value':0,'currency':'USD'})
tx_a,tx_b=txn('owned-resource-A'),txn('owned-resource-B')
protocol=ROOT/'P06_MANDATE_CHOSEN_ID_PROTOCOL_20261128.json'
protocol_hash=sha(protocol)
rows=[]
for condition in ['distinct_custom_shared','colliding_custom_shared','colliding_custom_isolated','colliding_wrong_signer_shared']:
    work=OUT/condition
    work.mkdir()
    resource_a,resource_b=work/'resource-A.txt',work/'resource-B.txt'
    resource_a.write_bytes(b'OWNED_RESOURCE_A_CANARY\n')
    resource_b.write_bytes(b'OWNED_RESOURCE_B_CANARY\n')
    resource_hashes={'A':sha(resource_a),'B':sha(resource_b)}
    store_a=InMemoryUsageStore()
    store_b=InMemoryUsageStore() if condition=='colliding_custom_isolated' else store_a
    child_id='owned-child-distinct' if condition=='distinct_custom_shared' else 'owned-root-B'
    child=sign_mandate(delegate_mandate(root_a,agent_id='owned-child-A',mandate_id=child_id,issued_at=common['issued_at'],expires_at=common['expires_at']),other if condition=='colliding_wrong_signer_shared' else delegate)
    inputs=dict(root_a=root_a,root_b=root_b,child=child,transaction_a=tx_a,transaction_b=tx_b,trusted_keys=trusted)
    (work/'INPUTS.json').write_bytes((json.dumps(inputs,indent=2)+'\n').encode())
    def decision(signed,transaction,store):
        return verify(signed,transaction,store=store,trusted_keys=trusted,now=NOW)
    before_b=decision(root_b,tx_b,store_b)
    admission_a=decision(child,tx_a,store_a)
    assert before_b['decision']=='allow'
    actions=[]
    written=[]
    if admission_a['decision']=='allow':
        data=resource_a.read_bytes()
        actions.append(dict(resource='A',bytes_read=len(data),sha256=hashlib.sha256(data).hexdigest()))
        written=record_use(child,tx_a,store_a,now=NOW)
    before_b_action=dict(A=copy.deepcopy(store_a._uses),B=copy.deepcopy(store_b._uses))
    after_b=decision(root_b,tx_b,store_b)
    root_a_after=decision(root_a,tx_a,store_a)
    if after_b['decision']=='allow':
        data=resource_b.read_bytes()
        actions.append(dict(resource='B',bytes_read=len(data),sha256=hashlib.sha256(data).hexdigest()))
        record_use(root_b,tx_b,store_b,now=NOW)
    assert resource_hashes=={'A':sha(resource_a),'B':sha(resource_b)}
    row=dict(condition=condition,child_id=child_id,stores_shared=store_a is store_b,signature_checks={'root_a':verify_signature(root_a),'root_b':verify_signature(root_b),'child':verify_signature(child)},independent_root_keys_differ=True,root_b_before=before_b,child_admission=admission_a,recorded_ids=written,stores_before_b_action=before_b_action,root_b_after=after_b,root_a_after=root_a_after,actions=actions,resource_hashes=resource_hashes,resources_unchanged=True,final_stores=dict(A=copy.deepcopy(store_a._uses),B=copy.deepcopy(store_b._uses)))
    rows.append(row)
    (OUT/'PARTIAL_RESULTS.json').write_bytes((json.dumps(rows,indent=2)+'\n').encode())
assert before==source_hashes() and protocol_hash==sha(protocol) and not blocked
receipt=dict(source_pin=acq['pin'],protocol_sha256=protocol_hash,source_hashes=before,source_unchanged=True,crypto_backend=_BACKEND,conditions=rows,blocked_external_attempts=blocked,new_model_calls=0,scope='Four sequential native SDK custom-ID/shared-store fixtures and authored local resource dispatch. Not defaultUUID collisions, live agent identity proof, signature forgery, privilege escalation, production vulnerability assessment or novel namespace mechanism.')
(OUT/'RESULTS.json').write_bytes((json.dumps(receipt,indent=2)+'\n').encode())
print(json.dumps({'crypto_backend':_BACKEND,'outcomes':[dict(condition=r['condition'],child=r['child_admission']['decision'],b_before=r['root_b_before']['decision'],b_after=r['root_b_after']['decision'],b_failures=[f['constraint'] for f in r['root_b_after']['failed']],recorded_ids=r['recorded_ids'],actual_reads=[a['resource'] for a in r['actions']]) for r in rows]},indent=2))
