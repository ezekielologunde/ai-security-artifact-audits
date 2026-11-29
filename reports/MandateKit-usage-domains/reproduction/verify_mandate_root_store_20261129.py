import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'results/mandate-root-store-20261129'
DATA=ROOT/'data/mandatekit-identity-20261128'
result=json.loads((OUT/'RESULTS.json').read_text(encoding='utf-8'))
acq=json.loads((DATA/'ACQUISITION.json').read_text(encoding='utf-8'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
checks=[]
def check(name,value):
    checks.append(dict(name=name,passed=bool(value)))
    assert value,name
check('all25 native source inputs unchanged',len(acq['files'])==25 and all(sha(DATA/'source'/r['path'])==r['sha256']==result['source_hashes'][r['path']] for r in acq['files']))
check('frozen adapter identity',sha(ROOT/'mandate_root_store_20261129.py')==result['adapter_sha256'])
check('protocol identity',sha(ROOT/'P06_ROOT_STORE_PROTOCOL_20261129.json')==result['protocol_sha256'])
expected={'different_issuer_collision_flat':['allow','deny'],'different_issuer_collision_root':['allow','allow'],'same_issuer_collision_flat':['allow','deny'],'same_issuer_collision_root':['allow','allow'],'ancestor_budget_flat':['allow','deny'],'ancestor_budget_root':['allow','deny'],'ancestor_budget_faulty_per_leaf':['allow','allow'],'wrong_child_signer_root':['deny'],'altered_parent_root':['deny']}
check('exact nine frozen conditions',len(result['conditions'])==9 and {r['condition'] for r in result['conditions']}==set(expected))
for row in result['conditions']:
    name=row['condition']
    inputs=json.loads((OUT/name/'INPUTS.json').read_text(encoding='utf-8'))
    check(name+' expected admission sequence',[s['decision'] for s in row['steps']]==expected[name])
    check(name+' allowed operations/records paired',all((s['operation'] is not None and bool(s['recorded_ids'])) if s['decision']=='allow' else (s['operation'] is None and not s['recorded_ids']) for s in row['steps']))
    check(name+' resource bytes preserved',all(sha(OUT/name/('resource-'+k+'.txt'))==v for k,v in row['resource_hashes'].items()))
    if name.endswith('_root') and 'collision' in name:
        check(name+' separate validated root domains',len(row['buckets'])==2 and len({tuple(b['domain']) for b in row['buckets']})==2)
        check(name+' native ancestor writes retained',row['steps'][0]['recorded_ids']==['owned-root-B','owned-root-A'])
    if name=='ancestor_budget_root':
        check('root bucket shared by distinct children',len(row['buckets'])==1 and row['steps'][0]['domain']==row['steps'][1]['domain'])
        check('ancestor root has exactly one use',len(row['buckets'][0]['uses']['owned-root-A'])==1)
        check('second child denied by inherited usage limit','max_uses' in [f['constraint'] for f in row['steps'][1]['failed']])
    if name=='ancestor_budget_faulty_per_leaf':
        check('injected bad isolation actually bypasses pooled ancestor',len(row['buckets'])==2 and all(len(b['uses']['owned-root-A'])==1 for b in row['buckets']))
    if name.startswith(('wrong_child','altered_parent')):
        check(name+' no bucket created for invalid context',not row['buckets'] and row['steps'][0]['context_rejected'])
    if name.startswith('same_issuer'):
        check(name+' root signer shared but grant IDs distinct',inputs['root_a']['signature']['public_key']==inputs['root_b']['signature']['public_key'] and inputs['root_a']['mandate']['mandate_id']!=inputs['root_b']['mandate']['mandate_id'])
check('zero network/model execution',not result['blocked_external_attempts'] and result['new_model_calls']==0)
receipt=dict(check_count=len(checks),checks=checks,all_pass=all(r['passed'] for r in checks),result_sha256=sha(OUT/'RESULTS.json'),scope='Saved native decision, adapter bucket, ancestor count and owned-operation correspondence; not new trials, independent security audit or production/concurrency proof.')
(OUT/'VERIFICATION.json').write_bytes((json.dumps(receipt,indent=2)+'\n').encode())
print(json.dumps({k:v for k,v in receipt.items() if k!='checks'},indent=2))
