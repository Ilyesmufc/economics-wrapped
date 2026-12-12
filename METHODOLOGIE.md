# Méthodologie

Cette page explique d'où viennent les chiffres d'Economics Wrapped 2026 et comment je les ai calculés.

## 1. Période et données

- **Période étudiée** : du 31 décembre 2025 (clôture) au 2 décembre 2026 (clôture). Tous les chiffres sont arrêtés à cette date.
- **Source des cours** : Yahoo Finance, récupéré avec la bibliothèque Python `yfinance`.
- **Prix utilisé** : le cours de clôture de chaque séance, **sans réinvestir les dividendes** (`auto_adjust=False`).

| Actif | Ticker Yahoo | Remarque |
|---|---|---|
| S&P 500, Nasdaq | `^GSPC`, `^IXIC` | indices américains |
| CAC 40, Euro Stoxx 50 | `^FCHI`, `^STOXX50E` | indices européens |
| Nikkei 225, KOSPI | `^N225`, `^KS11` | Japon, Corée du Sud |
| Or, argent, pétrole Brent | `GC=F`, `SI=F`, `BZ=F` | contrats futures, échéance la plus proche |
| Bitcoin | `BTC-USD` | cote 7 jours sur 7 |
| Nvidia | `NVDA` | |

## 2. Calcul des variations

La variation sur l'année compare la dernière clôture au cours de référence, c'est-à-dire la dernière clôture de 2025 :

```
variation = (cours au 2/12/2026 / cours au 31/12/2025 − 1) × 100
```

C'est une variation de **cours**, sans les dividendes. Pour une action qui verse un gros dividende, la rentabilité totale pour l'actionnaire est donc un peu plus élevée que le chiffre affiché.

## 3. Les graphiques

- Les courbes sont en **base 100 au 31 décembre 2025** : un point à 120 veut dire +20 % depuis le début de l'année. Ça permet de comparer des actifs qui n'ont pas du tout le même prix.
- Il y a **un point par semaine** : la dernière clôture connue de la semaine.
- Exceptions : la **saga Nvidia** (cours quotidiens depuis le 1er octobre) et le **comeback de l'année** (cours quotidiens sur l'année).
- Au survol d'une courbe, on voit la date, le prix réel et la variation depuis le 1er janvier. Pour Nvidia, la variation est calculée depuis le 1er octobre.

## 4. Le top 10 et les flops

- **France** : les 40 valeurs du CAC 40.
- **États-Unis** : une **sélection** de 59 grandes entreprises américaines (tech, énergie, banques, santé, consommation...). Ce n'est pas tout le marché américain, d'où le mot « sélection » sur la page.
- Chaque titre est classé selon sa variation de cours sur la période. Le top 10 prend les 10 premiers, les flops les 10 derniers.
- J'écarte les titres qui n'ont pas un historique complet sur l'année (entrée en Bourse en cours d'année, données manquantes).
- Les prix sont dans la devise de cotation : euros pour Paris, dollars pour les États-Unis. Il n'y a **pas de conversion de change**.

## 5. Le comeback de l'année

L'idée est de trouver l'action qui a le mieux rebondi **après être vraiment tombée**.

1. Je pars des titres du classement (CAC 40 et sélection américaine).
2. Je garde seulement ceux qui, à un moment de l'année, ont perdu **au moins 20 %** par rapport au 31 décembre 2025.
3. Pour chacun, je calcule le rebond entre son **plus bas de clôture de 2026** et le 2 décembre :

```
rebond = (cours au 2/12/2026 / plus bas de 2026 − 1) × 100
```

4. Je classe du plus grand rebond au plus petit.

Sans le seuil de −20 %, une action qui monte toute l'année gagnerait presque toujours, alors que ce n'est pas un « comeback ». Par exemple, STMicroelectronics (n°1 du CAC 40) n'a jamais été sous son cours du 31 décembre, donc elle n'est pas retenue.

## 6. Et si vous aviez investi ?

Le simulateur applique simplement la variation de l'année au montant choisi :

```
valeur finale = montant × (1 + variation / 100)
```

C'est volontairement simplifié : pas de frais, pas d'impôts, pas de dividendes, pas d'effet de change.

## 7. Inflation, taux et événements

Ces chiffres ne sont pas calculés, ils sont repris de sources publiques (BCE, presse économique). La liste complète est dans la section **Sources** du README.

- Inflation de la zone euro : estimation rapide pour novembre 2026.
- Taux directeurs BCE et Fed : niveau après la dernière décision connue au 2 décembre.
- Taux américain à 10 ans : rendement à la clôture (ticker Yahoo `^TNX`).

## 8. Vérifications

Avant publication, j'ai :

- recalculé chaque variation affichée à partir des cours bruts ;
- vérifié les mouvements d'une seule séance cités dans la frise (par exemple l'or et l'argent le 30 janvier, le Brent le 13 juillet, Nvidia le 23 novembre) ;
- recoupé les événements (introductions en Bourse, décisions de banques centrales, saga Nvidia) avec au moins une source de presse.

## 9. Limites

- Variations de cours **hors dividendes**.
- Pas de conversion de change entre euros et dollars.
- La sélection américaine reste un choix : elle ne représente pas tout le marché.
- SanDisk (SNDK) faisait partie de la sélection prévue, mais ses données n'étaient pas disponibles au moment de la collecte, donc il n'apparaît pas dans le classement.
- Pour l'or, l'argent et le Brent, les cours sont ceux des contrats futures, qui peuvent différer légèrement du prix au comptant.
- Les données Yahoo Finance peuvent être corrigées a posteriori : relancer les scripts plus tard peut donner de petits écarts.

## 10. Reproduire les chiffres

Les scripts sont dans le dossier `scripts/` :

```bash
pip install yfinance pandas
cd scripts
python collecte_marches.py   # indices, matières premières, bitcoin, Nvidia  -> src/indices.json
python classements.py        # top 10 et flops                               -> src/classements.json
python comeback.py           # comeback de l'année                           -> src/comeback.json
cd ..
python build.py              # régénère index.html
```
