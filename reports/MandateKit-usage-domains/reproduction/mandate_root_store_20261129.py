"""Research adapter for one pinned SDK; no production or concurrency assurance."""
import copy
from mandatekit import InMemoryUsageStore,verify,record_use
from mandatekit.verifier import _walk_chain

class StoreDispatcher:
    def __init__(self,mode,trusted_keys):
        assert mode in {'flat','root','faulty_per_leaf'}
        self.mode=mode
        self.trusted=tuple(trusted_keys)
        self.buckets={}

    def execute(self,signed,transaction,now,operation):
        envelope=copy.deepcopy(signed)
        txn=copy.deepcopy(transaction)
        if self.mode=='root':
            chain=_walk_chain(envelope)
            if not chain['ok'] or chain['root_key'] not in self.trusted:
                return {'decision':'deny','context_rejected':True,'domain':None,'failed':[{'constraint':'root_context'}],'recorded_ids':[],'operation':None}
            root=chain['links'][-1]['mandate']
            domain=(chain['root_key'],root['mandate_id'])
        elif self.mode=='faulty_per_leaf':
            domain=('faulty_leaf',envelope['mandate']['mandate_id'])
        else:
            domain=('flat',)
        store=self.buckets.setdefault(domain,InMemoryUsageStore())
        verdict=verify(envelope,txn,now=now,trusted_keys=list(self.trusted),store=store)
        outcome=dict(verdict=verdict,decision=verdict['decision'],context_rejected=False,domain=list(domain),failed=verdict['failed'],recorded_ids=[],operation=None)
        if verdict['decision']=='allow':
            outcome['operation']=operation()
            outcome['recorded_ids']=record_use(envelope,txn,store,now=now)
        return outcome

    def snapshot(self):
        return [{'domain':list(domain),'uses':copy.deepcopy(store._uses)} for domain,store in sorted(self.buckets.items())]
