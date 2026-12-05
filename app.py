def run(data):
    grants = data['grants']; requests = data['requests']
    allowed = set()
    for g in grants:
        tool=g['tool']; resources=g['resources']
        if not isinstance(tool,str) or not tool or not isinstance(resources,list) or any(not isinstance(r,str) or not r for r in resources):
            raise ValueError('invalid grant')
        allowed.update((tool,r) for r in resources)
    decisions=[]
    for request in requests:
        tool=request['tool']; resource=request['resource']
        if not isinstance(tool,str) or not tool or not isinstance(resource,str) or not resource:
            raise ValueError('invalid request')
        ok=(tool,resource) in allowed
        decisions.append({'tool':tool,'resource':resource,'allowed':ok,'reason':'exact grant' if ok else 'no exact grant'})
    return {'decisions':decisions,'allowed_count':sum(x['allowed'] for x in decisions),'denied_count':sum(not x['allowed'] for x in decisions)}


if __name__ == '__main__':
    import argparse, json
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', help='Path to input JSON')
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding='utf-8'))
    print(json.dumps(run(data), ensure_ascii=False, indent=2, allow_nan=False))
