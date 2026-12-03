"""Report usage recorded by Pi; never estimate missing provider usage."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('session', type=Path)
parser.add_argument('--out', type=Path)
args = parser.parse_args()
data = args.session.read_bytes()
rows = []
for line in data.splitlines():
    record = json.loads(line)
    message = record.get('message', {})
    if message.get('role') == 'assistant' and isinstance(message.get('usage'), dict):
        rows.append((record, message))
keys = ['input', 'output', 'cacheRead', 'cacheWrite', 'reasoning', 'totalTokens']
usage = {key: sum(message['usage'].get(key, 0) for _, message in rows) for key in keys}
result = {
    'calculated_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'source': args.session.name,
    'source_sha256': hashlib.sha256(data).hexdigest(),
    'through': rows[-1][0].get('timestamp') if rows else None,
    'model_requests_with_usage': len(rows),
    'provider_models': sorted({message.get('provider', '') + '/' + message.get('model', '') for _, message in rows}),
    'usage': usage,
    'categories': 'input = uncached input; cacheRead = cached input; output = output including any reasoning. cacheWrite is reported separately. Do not add reasoning to totalTokens again.',
    'scope': 'Actual native-log snapshot; responses not yet written to the log are excluded. Recalculate after the session ends for a final whole-session bill.'
}
text = json.dumps(result, indent=2) + '\n'
if args.out:
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text)
print(text, end='')
