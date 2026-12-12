"""Top 10 et flops du CAC 40 et d'une sélection américaine -> src/classements.json"""
import json
from pathlib import Path
from commun import telecharger, points_hebdo

CAC40 = ("AC.PA AI.PA AIR.PA MT.AS CS.PA BNP.PA EN.PA BVI.PA CAP.PA CA.PA ACA.PA BN.PA DSY.PA "
         "EDEN.PA ENGI.PA EL.PA ERF.PA RMS.PA KER.PA LR.PA OR.PA MC.PA ML.PA ORA.PA RI.PA PUB.PA "
         "RNO.PA SAF.PA SGO.PA SAN.PA SU.PA GLE.PA STLAP.PA STMPA.PA TEP.PA HO.PA TTE.PA URW.PA "
         "VIE.PA DG.PA").split()

# Sélection de grandes capitalisations américaines (ce n'est pas tout le S&P 500).
# SanDisk (SNDK) était prévu mais ses données n'étaient pas disponibles lors de la collecte du 3 décembre.
USA = ("AAPL MSFT NVDA GOOGL AMZN META TSLA AVGO BRK-B LLY JPM V MA UNH XOM CVX COP WMT COST PG "
       "JNJ HD ORCL NFLX AMD INTC MU QCOM TXN CRM ADBE IBM CSCO DELL PLTR CRWV BA CAT GE LMT "
       "RTX NOC KO PEP MCD NKE DIS BAC WFC GS MS C PFE MRK ABBV TMO UBER PYPL COIN").split()


def classer(tickers):
    cours = telecharger(tickers)
    lignes, exclus = [], []
    for t in tickers:
        c = cours[t].dropna() if t in cours else []
        # on écarte les titres sans historique complet (cotés en cours d'année, données manquantes...)
        if len(c) < 150 or not (c.index < "2026-01-01").any() or str(c.index[-1].date()) < "2026-11-30":
            exclus.append(t)
            continue
        r = points_hebdo(c)
        lignes.append({"t": t, **r})
    lignes.sort(key=lambda r: -r["y"])
    # prix et dates uniquement pour les titres affichés (10 premiers et 10 derniers)
    for r in lignes[10:-10]:
        del r["p"], r["d"]
    return lignes, exclus


sortie = {}
for marche, liste in (("cac", CAC40), ("us", USA)):
    sortie[marche], exclus = classer(liste)
    print(marche, len(sortie[marche]), "titres classés, exclus :", exclus)

dest = Path(__file__).resolve().parent.parent / "src" / "classements.json"
dest.write_text(json.dumps(sortie, separators=(",", ":")), encoding="utf-8")
