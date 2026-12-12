"""Indices, matières premières, bitcoin et Nvidia -> src/indices.json"""
import json
from pathlib import Path
from commun import telecharger, points_hebdo

ACTIFS = {
    "S&P 500": "^GSPC", "Nasdaq": "^IXIC", "CAC 40": "^FCHI", "Euro Stoxx 50": "^STOXX50E",
    "Nikkei 225": "^N225", "KOSPI": "^KS11",
    "Or": "GC=F", "Argent": "SI=F", "Pétrole Brent": "BZ=F",   # contrats futures (échéance la plus proche)
    "Bitcoin": "BTC-USD", "Nvidia": "NVDA",
}

cours = telecharger(list(ACTIFS.values()))
sortie = {}
for nom, ticker in ACTIFS.items():
    r = points_hebdo(cours[ticker])
    r["last"] = r["p"][-1]
    r["ax"] = ["31/12", r["d"][-1][:5]]   # libellés des extrémités de l'axe
    sortie[nom] = r

# Saga Nvidia : cours quotidien depuis le 1er octobre
nvda = cours["NVDA"].dropna()["2026-10-01":]
sortie["nvd"] = [[d.strftime("%Y-%m-%d"), round(float(v), 2)] for d, v in nvda.items()]

dest = Path(__file__).resolve().parent.parent / "src" / "indices.json"
dest.write_text(json.dumps(sortie, ensure_ascii=False), encoding="utf-8")
for nom in ACTIFS:
    print(f"{nom:15} {sortie[nom]['y']:+.1f} %")
