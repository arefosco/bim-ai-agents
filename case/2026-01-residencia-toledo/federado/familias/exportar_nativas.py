#!/usr/bin/env python3
"""Exporta as familias nativas reaproveitadas (Single Door, Sliding Window) do arq.bimc para .bimf,
acrescentando o parametro de tipo `Classificacao 3E` e mantendo so os tipos do padrao do BEP."""
import json, subprocess, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(HERE, "..", "..", "arq", "modelo", "arq.bimc")
CLI = os.environ.get("BIMCRAFT_CLI", "bimcraft-cli")  # no PATH, ou defina BIMCRAFT_CLI

def strip(o):
    if isinstance(o, dict):
        return {k: strip(v) for k, v in o.items() if k not in ("id", "guid")}
    if isinstance(o, list):
        return [strip(x) for x in o]
    return o

r = subprocess.run([CLI, "run", ARQ, "--cmd", 'family {"name":"Single Door"}', "--cmd", 'family {"name":"Sliding Window"}'],
                   capture_output=True, text=True)
lines = [json.loads(l) for l in r.stdout.splitlines()[1:]]
CFG = {"Single Door": ("3E 20 02 02 04 00 00", lambda t: t.startswith("Porta - Madeira")),
       "Sliding Window": ("3E 20 04 02 02 00 00", lambda t: t.startswith("Janela - Correr"))}
for d in lines:
    c3e, keep = CFG[d["name"]]
    f = strip(d["family"])
    f.pop("planes", None)
    f["types"] = {t: v for t, v in f["types"].items() if keep(t)}
    f["parameters"].append({"name": "Classificacao 3E", "kind": "text", "value": c3e})
    f["name"] = d["name"]
    with open(os.path.join(HERE, d["name"].replace(" ", "") + ".bimf"), "w") as fh:
        json.dump(f, fh, ensure_ascii=False, indent=1)
    print(d["name"], list(f["types"]))
