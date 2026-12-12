"""Fonctions partagées par les scripts de collecte."""
import yfinance as yf

DEBUT = "2025-12-20"   # quelques jours avant le 1er janvier, pour avoir la clôture du 31/12
FIN = "2026-12-03"     # exclu : dernière séance prise en compte = 2 décembre 2026


def telecharger(tickers):
    """Cours de clôture quotidiens (non ajustés des dividendes)."""
    return yf.download(tickers, start=DEBUT, end=FIN, auto_adjust=False, progress=False)["Close"]


def serie_annee(cours):
    """Sépare la clôture de référence (dernière séance de 2025) et les séances de 2026."""
    cours = cours.dropna()
    base = cours[cours.index < "2026-01-01"]
    annee = cours[cours.index >= "2026-01-01"]
    return base.index[-1], float(base.iloc[-1]), annee


def points_hebdo(cours):
    """Un point par semaine : la dernière clôture connue de la semaine, plus le point de départ."""
    date_base, base, annee = serie_annee(cours)
    semaines = annee.groupby(annee.index.to_period("W"))
    derniers = semaines.tail(1)
    prix = [base] + [float(v) for v in derniers]
    dates = [date_base] + list(derniers.index)
    return {
        "y": round((prix[-1] / base - 1) * 100, 1),            # variation sur l'année, en %
        "s": [round(p / base * 100, 1) for p in prix],         # base 100 au 31/12/2025
        "p": [round(p, 2) for p in prix],                      # prix réels (affichés au survol)
        "d": [d.strftime("%d/%m/%y") for d in dates],
    }
