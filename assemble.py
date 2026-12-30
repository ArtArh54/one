# Reuse the unchanged CPython, dependencies, model and demo from the public release.
import gzip
import hashlib
from pathlib import Path
old = Path('previous/Sfera.exe').read_bytes()
if hashlib.sha256(old).hexdigest() != '43d94308ff2ce905783cc16b33f7aaba39e7410cf0aa908fe2fd0dc69ba05cd6':
    raise ValueError('Unexpected base release')
with open('Sfera.exe', 'xb') as out:
    out.write(gzip.decompress(Path('launcher.gz').read_bytes()))
    out.write(memoryview(old)[10140160:394683921])
    out.write(Path('content.bin').read_bytes())
