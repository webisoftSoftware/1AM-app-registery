"""Version 1 of the 1AM CFT build catalog."""
import json
import re

CIRCUITS = ('register', 'sweep', 'transfer', 'transferWithMessage', 'clearMemos')
ADAPTERS = ('cft-v1', 'cft-deposit-v1', 'cft-deposit-v2')


def validate(raw):
    if len(raw) > 120_000:
        raise ValueError('Oversized CFT catalog')
    catalog = json.loads(raw.decode('utf-8'))
    if (set(catalog) != {'version', 'builds'} or type(catalog['version']) is not int
            or catalog['version'] != 1 or not isinstance(catalog['builds'], list)
            or len(catalog['builds']) > 128):
        raise ValueError('Invalid CFT catalog')
    variants, fingerprints = set(), set()
    for build in catalog['builds']:
        if (set(build) != {'adapter', 'variant', 'compiler', 'archiveSha256', 'circuits'}
                or build['adapter'] not in ADAPTERS
                or not re.fullmatch(r'cft-[a-z0-9-]{1,60}', build['variant'])
                or not re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+', build['compiler'])
                or not re.fullmatch('[0-9a-f]{64}', build['archiveSha256'])
                or set(build['circuits']) != set(CIRCUITS)):
            raise ValueError('Invalid CFT build')
        for pins in build['circuits'].values():
            if set(pins) != {'verifier', 'prover', 'zkir'} or not all(
                    re.fullmatch('[0-9a-f]{64}', h) for h in pins.values()):
                raise ValueError('Invalid circuit digests')
        fingerprint = tuple(build['circuits'][n]['verifier'] for n in CIRCUITS)
        if fingerprint in fingerprints or build['variant'] in variants:
            raise ValueError('Duplicate CFT build')
        variants.add(build['variant'])
        fingerprints.add(fingerprint)
    return catalog


if __name__ == '__main__':
    import sys
    from pathlib import Path
    validate(Path(sys.argv[1]).read_bytes())
