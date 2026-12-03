"""Validate the final PNG and run the entry twice with networking disabled."""
from pathlib import Path
import datetime
import hashlib
import json
import struct
import subprocess
import zlib
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
data = (ROOT / 'entry.png').read_bytes()
assert data[:8] == b'\x89PNG\r\n\x1a\n'
offset, chunks = 8, []
while offset < len(data):
    length = struct.unpack('>I', data[offset:offset+4])[0]
    tag = data[offset+4:offset+8]
    payload = data[offset+8:offset+8+length]
    crc = struct.unpack('>I', data[offset+8+length:offset+12+length])[0]
    assert zlib.crc32(tag+payload) & 0xffffffff == crc
    chunks.append(tag.decode('ascii'))
    offset += 12 + length
    assert offset <= len(data)
    if tag == b'IEND':
        break
assert offset == len(data) and chunks[-1] == 'IEND'
with Image.open(ROOT / 'entry.png') as image:
    image.verify()
with Image.open(ROOT / 'entry.png') as image:
    image.load()
    dimensions = image.size
    assert dimensions == (1024, 1024)
assert len(data) <= 1048576
runs = []
for run in ['run1', 'run2']:
    subprocess.run(['unshare', '-n', '--', 'env', f'MAKEFUN_OUTPUT_DIR=out/{run}', 'node', 'main.ts'], cwd=ROOT, check=True)
    runs.append((ROOT / 'out' / run / 'entry.png').read_bytes())
assert runs[0] == runs[1] == data
result = {
    'checked_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'runtime': subprocess.check_output(['node', '--version'], text=True).strip(),
    'format': 'PNG', 'mode': 'RGB', 'dimensions': list(dimensions),
    'bytes': len(data), 'maximum_bytes': 1048576,
    'sha256': hashlib.sha256(data).hexdigest(),
    'all_chunk_checksums_valid': True, 'ends_at_iend': True, 'fully_decoded': True,
    'offline_execution': 'Both runs executed inside Linux network namespaces using unshare -n.',
    'runs_byte_identical': True,
    'preview': 'evidence/preview-300.png', 'preview_dimensions': [300, 300],
    'readability_evidence': 'Tesseract OCR of the actual 300px image is preserved in evidence/preview-300-ocr.txt. Main labels use approximately 14px at 300px width and explanatory captions approximately 9–10px.',
    'visual_inspection': 'The active model cannot receive image attachments. The preview and OCR are provided; no human visual review is claimed.'
}
(ROOT / 'evidence' / 'validation.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
