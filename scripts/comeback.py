"""Le comeback de l'année -> src/comeback.json

Règle : parmi les titres du classement qui ont perdu au moins 20 % par rapport
au 31/12/2025 à un moment de l'année, on garde ceux qui ont le plus remonté
entre leur plus bas de clôture de 2026 et le 2 décembre.
"""
import json
from pathlib import Path
from commun import telecharger, serie_annee

SEUIL_BAISSE = -0.20
NOMS = {"PLTR": "Palantir", "LLY": "Eli Lilly", "TMO": "Thermo Fisher", "PUB.PA": "Publicis"}

racine = Path(__file__).resolve().parent.parent
classements = json.loads((racine / "src" / "classements.json").read_text(encoding="utf-8"))
tickers = [r["t"] for lignes in classements.values() for r in lignes]
cours = telecharger(tickers)

candidats = []
for t in tickers:
    _, base, annee = serie_annee(cours[t])
    plus_bas = float(annee.min())
    candidats.append({
        "t": t,
        "drop": round((plus_bas / base - 1) * 100, 1),
        "reb": round((float(annee.iloc[-1]) / plus_bas - 1) * 100, 1),
        "lod": annee.idxmin().strftime("%Y-%m-%d"),
        "lo": round(plus_bas, 2),
        "last": round(float(annee.iloc[-1]), 2),
    })

retenus = sorted((c for c in candidats if c["drop"] <= SEUIL_BAISSE * 100), key=lambda c: -c["reb"])
for c in retenus[:5]:
    print(c["t"], f"baisse {c['drop']} %", f"rebond {c['reb']} %")

gagnant = retenus[0]
francais = next(c for c in retenus if c["t"].endswith(".PA"))
for c in [gagnant, *retenus[1:3], francais]:
    c["n"] = NOMS.get(c["t"], c["t"])

# courbe quotidienne du gagnant
date_base, base, annee = serie_annee(cours[gagnant["t"]])
sortie = {
    "w": gagnant, "pod": retenus[1:3], "fr": francais,
    "p": [round(base, 2)] + [round(float(v), 2) for v in annee],
    "d": [date_base.strftime("%d/%m/%y")] + [d.strftime("%d/%m/%y") for d in annee.index],
}
(racine / "src" / "comeback.json").write_text(json.dumps(sortie, ensure_ascii=False), encoding="utf-8")
