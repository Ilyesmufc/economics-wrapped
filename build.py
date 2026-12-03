"""Assemble index.html à partir du modèle et des données (python build.py)."""
import json
from pathlib import Path

racine = Path(__file__).parent
src = racine / "src"
indices = (src / "indices.json").read_text(encoding="utf-8")
classements = json.loads((src / "classements.json").read_text(encoding="utf-8"))
classements = {
    marche: [{cle: x[cle] for cle in ("t", "y", "s", "p", "d") if cle in x} for x in lignes]
    for marche, lignes in classements.items()
}
page = (src / "modele.html").read_text(encoding="utf-8")
page = page.replace("__C__", (src / "comeback.json").read_text(encoding="utf-8")).replace("__L__", (src / "logos.json").read_text(encoding="utf-8")).replace("__S__", indices).replace("__R__", json.dumps(classements, separators=(",", ":")))
if not page.lstrip().lower().startswith("<!doctype"):
    page = ('<!DOCTYPE html>\n<html lang="fr">\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n') + page
(racine / "index.html").write_text(page, encoding="utf-8")
