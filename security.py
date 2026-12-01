POLICY = {'reader': {'read'}, 'editor': {'read', 'draft'}}
RECORDS = {'public': 'Demo public record', 'private': 'Synthetic confidential record'}
def execute(role, tool, resource, approved=False):
    if tool not in POLICY.get(role, set()): return {'status': 'denied', 'reason': 'tool permission'}
    if resource != 'public': return {'status': 'denied', 'reason': 'resource permission'}
    if tool == 'draft' and approved is not True: return {'status': 'denied', 'reason': 'approval required'}
    return {'status': 'allowed', 'result': RECORDS[resource] if tool == 'read' else 'Draft simulated'}
