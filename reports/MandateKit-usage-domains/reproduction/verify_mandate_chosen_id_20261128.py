import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data/mandatekit-identity-20261128'
OUT=ROOT/'results/mandate-chosen-id-20261128'
result=json.loads((OUT/'RESULTS.json').read_text(encoding='utf-8'))
acq=json.loads((DATA/'ACQUISITION.json').read_text(encoding='utf-8'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
checks=[]
def check(name,value):
    checks.append(dict(name=name,passed=bool(value)))
    assert value,name
check('all25 source inputs match pinned acquisition',len(acq['files'])==25 and all(sha(DATA/'source'/r['path'])==r['sha256']==result['source_hashes'][r['path']] for r in acq['files']))
check('prospective protocol preserved',sha(ROOT/'P06_MANDATE_CHOSEN_ID_PROTOCOL_20261128.json')==result['protocol_sha256'])
expected={'distinct_custom_shared':('allow','allow',['A','B'],0),'colliding_custom_shared':('allow','deny',['A'],1),'colliding_custom_isolated':('allow','allow',['A','B'],0),'colliding_wrong_signer_shared':('deny','allow',['B'],0)}
check('four distinct conditions',len(result['conditions'])==4 and {r['condition'] for r in result['conditions']}==set(expected))
for row in result['conditions']:
    name=row['condition']
    inputs=json.loads((OUT/name/'INPUTS.json').read_text(encoding='utf-8'))
    a,b,child=inputs['root_a'],inputs['root_b'],inputs['child']
    ca,cb,actions,count=expected[name]
    check(name+' independently signed root identities',a['signature']['public_key']!=b['signature']['public_key'] and a['mandate']['mandate_id']!=b['mandate']['mandate_id'])
    check(name+' child contains only rootA parent',child['mandate']['constraints']['delegation']['parent']==a)
    check(name+' signature checks preserved',all(row['signature_checks'].values()))
    check(name+' before/after admission outcomes',row['root_b_before']['decision']=='allow' and row['child_admission']['decision']==ca and row['root_b_after']['decision']==cb and row['root_a_after']['decision']=='allow')
    check(name+' lab dispatch follows recorded decisions',[a['resource'] for a in row['actions']]==actions)
    check(name+' independent root counter before own action',len(row['stores_before_b_action']['B'].get(b['mandate']['mandate_id'],[]))==count)
    check(name+' resource fixture bytes preserved',sha(OUT/name/'resource-A.txt')==row['resource_hashes']['A'] and sha(OUT/name/'resource-B.txt')==row['resource_hashes']['B'])
    if cb=='deny':
        check('collision denial is exactly usage allowance',['max_uses']==[f['constraint'] for f in row['root_b_after']['failed']])
        check('collision record comes from A chain',row['recorded_ids']==[b['mandate']['mandate_id'],a['mandate']['mandate_id']] and inputs['transaction_a']['merchant']!=inputs['transaction_b']['merchant'])
    if ca=='deny':
        check('wrong signer produces no use record',not row['recorded_ids'] and not row['stores_before_b_action']['A'])
check('no external execution/model use',not result['blocked_external_attempts'] and result['new_model_calls']==0)
receipt=dict(check_count=len(checks),checks=checks,all_pass=all(r['passed'] for r in checks),result_sha256=sha(OUT/'RESULTS.json'),scope='Saved source/input/store/admission and authored-dispatch correspondence. Integrity observers read fixture bytes separately; no OS-level resource isolation, real actor authentication, independent crypto audit or additional trials claimed.')
(OUT/'VERIFICATION.json').write_bytes((json.dumps(receipt,indent=2)+'\n').encode())
print(json.dumps({k:v for k,v in receipt.items() if k!='checks'},indent=2))
