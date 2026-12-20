"""Read only explicitly named, hash-pinned OMHC Markdown sources. No network."""
import hashlib
from pathlib import Path
import sys
import argparse

PINS={
    "master": [
        "OMHC_COMPLETE_INTEGRATED_MASTER.md",
        6105617,
        "35fb945a0e4104a400c8de7fbc5723496557a30fd9bbe42d869c79e170984b5c"
    ],
    "native": [
        "OMHC_LLM_NATIVE_BOOTSTRAP.md",
        29133,
        "8ad2ad896dd7e623a2b474de89ecdfc706319221acc36ccd930815048f8e64bf"
    ],
    "max": [
        "OMHC_MAX_FRONTIER_RUNTIME_BOOTSTRAP_v2_2_0_C7.md",
        53724,
        "08544c2face6bb9e9115083861710facb8bf89f97aa65e37fd447d1e1076f199"
    ],
    "atlas": [
        "OMHC_Metaatlas_V31_C7_Reconciled_2026-10-29.md",
        287730,
        "b94d2bd6b5566f6d361d06dfa2153e5cef4b8f160ce3a953ad87f13f3e071a6f"
    ]
}

def verified(folder, key):
    name, size, digest = PINS[key]
    folder=folder.resolve(strict=True)
    file=folder/name
    if file.is_symlink() or file.resolve(strict=True).parent != folder or not file.is_file():
        raise ValueError('Expected one regular local file in the supplied directory')
    with file.open('rb') as f:
        data=f.read(size+1)
    if len(data)!=size or hashlib.sha256(data).hexdigest()!=digest:
        raise ValueError('Byte mismatch for '+key)
    return data.decode('utf-8-sig').splitlines()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder',type=Path)
    cmd=parser.add_subparsers(dest='operation',required=True)
    cmd.add_parser('verify')
    for op in ('read','find'):
        p=cmd.add_parser(op)
        p.add_argument('key',choices=PINS)
        if op=='read':
            p.add_argument('start',type=int)
            p.add_argument('end',type=int)
        else:
            p.add_argument('phrase')
    a=parser.parse_args()
    if a.operation=='verify':
        fail=False
        for k in PINS:
            try: print(k, 'MATCH', len(verified(a.folder,k)), 'lines')
            except FileNotFoundError:
                print(k, 'MISSING')
                if k in ('master','native'):fail=True
            except (OSError,ValueError):
                print(k, 'MISMATCH OR UNREADABLE')
                fail=True
        return 2 if fail else 0
    lines=verified(a.folder,a.key)
    if a.operation=='find':
        if not a.phrase.strip():parser.error('Use a specific phrase')
        found=[n for n,s in enumerate(lines) if a.phrase.casefold() in s.casefold()]
        print(len(found), 'matching lines. First 20 listed with 180-character previews.')
        for n in found[:20]:print(n+1,lines[n][:180])
    else:
        if not (1<=a.start<=a.end<=len(lines)) or a.end-a.start>=160:
            parser.error('Use a valid one-based inclusive range of up to 160 lines')
        block='\n'.join(str(n+1)+' '+lines[n] for n in range(a.start-1,a.end))
        if len(block)>60000:parser.error('Range too long. Use fewer lines or read the approved file directly.')
        print(block)
    return 0

if __name__=='__main__':
    if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
    try: sys.exit(main())
    except (OSError,ValueError) as e:
        print(type(e).__name__+': expected source missing, unreadable or different',file=sys.stderr)
        sys.exit(2)
