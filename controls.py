from pathlib import Path
import gzip
import runpy

root = Path(__file__).resolve().parent
api = runpy.run_path(str(root / "certify.py"))
load, certify, replay = (api[k] for k in ("load", "certify", "replay"))
import tempfile

def reject(test, fn):
    try:
        fn()
    except ValueError as ex:
        print("rejected", test, str(ex))
        return
    raise AssertionError(test)

file = root / "policies/13.txt.gz"
a,b = load(file)
with tempfile.TemporaryDirectory() as scratch:
    tmp = Path(scratch)/"mutated.txt"
    raw = gzip.decompress(file.read_bytes()).decode('ascii')
    first, second = raw.split("policy ")[1:]
    for name, body in [
        ("one policy", "policy "+first),
        ("duplicated policy", "policy "+first+"policy "+first),
        ("swapped", "policy "+second+"policy "+first),
        ("repeated row", raw+second.splitlines()[1]+"\n"),
        ("wrong size", raw.replace("policy 13 ", "policy 14 ", 1)),
    ]:
        tmp.write_text(body)
        reject(name, lambda:certify(tmp))
    n, step, g, table = a
    for name, key, op, mask in [
        ("missing chunk", (0, n, 0, 0), "v", 0),
        ("inadmissible mask", (0,n,0,0), "f", 1),
        ("pair beyond list", next(k for k,(op,m) in table.items() if op in "ijd"), None, 2**n),
    ]:
        t = table.copy()
        t[key] = (op if op else t[key][0], mask)
        reject(name, lambda:replay(n,step,g,t))
    reject("unreachable row", lambda:replay(n,step,g,{**table,(100000,1,0,0):("b",0)}))
print("all negative checks passed")
