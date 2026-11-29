import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
manifest=json.loads((ROOT/'MANIFEST.json').read_text(encoding='utf-8'))
def verify_inputs():
    for name,record in manifest.items():
        data=(ROOT/name).read_bytes()
        assert len(data)==record['bytes'] and hashlib.sha256(data).hexdigest()==record['sha256'],name
verify_inputs()
assert not (ROOT/'results').exists(),'Use a fresh extraction'
(ROOT/'results').mkdir()
commands=[]
for script in ['run_mandate_chosen_id_20261128.py','verify_mandate_chosen_id_20261128.py','run_mandate_root_store_20261129.py','verify_mandate_root_store_20261129.py']:
    call=subprocess.run([sys.executable,'-I','-B',str(ROOT/script)],cwd=ROOT)
    commands.append(dict(script=script,exit_code=call.returncode))
    assert call.returncode==0,script
comparisons={}
for name,recorded in [('mandate-chosen-id-20261128','chosen'),('mandate-root-store-20261129','root')]:
    fresh=json.loads((ROOT/'results'/name/'RESULTS.json').read_text(encoding='utf-8'))
    old=json.loads((ROOT/'recorded'/recorded/'RESULTS.json').read_text(encoding='utf-8'))
    comparisons[recorded]=fresh['conditions']==old['conditions'] and fresh['source_hashes']==old['source_hashes']
    assert comparisons[recorded],recorded
verify_inputs()
receipt=dict(commands=commands,condition_groups_match=comparisons,all_packaged_inputs_unchanged=True,original_conditions=4,adapter_conditions=9,scope='Clean extraction replay on supplied runtime; no independent researcher/OS, production deployment, actor authentication or novel algorithm claim. Crypto backend is recorded by each driver; exact condition equality is required.')
(ROOT/'CLEAN_REPLAY.json').write_bytes((json.dumps(receipt,indent=2)+'\n').encode())
print(json.dumps(receipt,indent=2))
