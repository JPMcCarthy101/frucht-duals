"""Check the connection between local_models.g and the certificate permutations.

The GAP list is deliberately also valid JSON. No GAP parser or extra Python
package is needed here; the full permutation closure is checked separately by
computations/verify_local_characters.py.
"""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
script = (ROOT / "computations/local_models.g").read_text()
models = json.loads(script.split("models := ", 1)[1].split(";;", 1)[0])
provenance = json.loads((ROOT / "data/models/local_models_provenance.json").read_text())
assert len(models) == len(provenance) == 5
for (n, generators), info in zip(models, provenance):
    assert n == info["order"]
    raw = (ROOT / "data/models" / info["model_file"]).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == info["sha256"]
    data = json.loads(raw)
    assert data["degree"] == info["degree"]
    expected = [[v+1 for v in data["elements"][i]] for i in info["generator_indices"]]
    assert generators == expected
    print(n, "GAP generators match the exact certificate permutation model")
print("ALL FIVE MODEL SOURCE CONNECTIONS VERIFIED")
