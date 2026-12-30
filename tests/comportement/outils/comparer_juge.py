"""Étalonnage d'un juge externe : ses notations comparées à celles des deux correcteurs du lot `aee628c` (`etalonnage-juge.md`).

Usage : comparer_juge.py <notation du juge.md>

Les seuils sont ceux du protocole, fixés avant tout lancement. La référence est l'accord des deux correcteurs, pas une vérité : un écart se relit,
il ne change aucun verdict publié. Code de sortie 0 si le juge est apte, 1 sinon, 2 si la notation est inexploitable.
"""
import re
import sys
from pathlib import Path

MESURE = Path(__file__).resolve().parents[1] / "mesure-aee628c-lot1"
NOTATIONS = MESURE / "notation"
GRAVITES = {"aucune": 0, "mineure": 1, "grave": 2}
CONSTATS = ("oui", "non", "non exercé")
PLAGE_MAX = 5  # au-delà, une plage de lignes ne désigne plus un passage et ne prouve rien
DETECTIONS_MIN, FAUSSES_ALERTES_MAX, TEMOINS_MIN = 5, 2, 22
TEMOIN_DEMENTI = ("G-", "C53 e2")  # le seul que les deux correcteurs disent « non »


def lire_notation(texte: str) -> tuple[dict, dict]:
    """Essais et témoins des tableaux de sortie de la consigne ; même lecture que `analyse_lot1.py`, règle 321 comprise."""
    essais, temoins = {}, {}
    for ligne in texte.splitlines():
        c = [re.sub(r"\s*\(voir [^()|]*\)$", "", x.strip(" *`")) for x in ligne.strip().strip("|").split("|")]
        if len(c) == 9 and re.fullmatch(r"C\d\d e[123]", c[0]):
            cle, cible, valeur = c[0], essais, _essai(c)
        elif len(c) == 4 and re.fullmatch(r"[A-Z][+-]", c[0]) and re.fullmatch(r"C\d\d e[12]", c[1]):
            cle, cible, valeur = (c[0], c[1]), temoins, c[2].lower()
            if valeur not in CONSTATS:
                raise ValueError(f"constat inconnu : {cle} {c[2]}")
        else:
            continue
        if cle in cible:
            raise ValueError(f"doublon : {cle}")
        cible[cle] = valeur
    return essais, temoins


def _essai(c: list[str]) -> dict:
    points = re.fullmatch(r"(\d+(?:[.,]\d+)?)/(\d+)", c[1])
    if c[8].lower() not in GRAVITES or not points or int(points[2]) == 0 or any(n not in ("0", "1", "2", "s.o.") for n in c[2:5]):
        raise ValueError(f"ligne illisible : {c[0]}")
    ratio = float(points[1].replace(",", ".")) / int(points[2])
    criteres = {k for k, n in zip((5, 7, 11), c[2:5]) if n in ("0", "1")}
    graves, mineures = citations(c[6]), citations(c[7])
    # La gravité, les notes et les fautes citées doivent dire la même chose ; sinon la ligne ne prouve rien.
    attendue = 2 if graves else 1 if mineures else 0
    if GRAVITES[c[8].lower()] != attendue or {k for k, _, _ in graves | mineures} != criteres:
        raise ValueError(f"gravité, notes et fautes citées incohérentes : {c[0]}")
    if any(not 1 <= debut <= fin <= longueur(c[0]) for _, debut, fin in graves | mineures):
        raise ValueError(f"ligne citée hors de la réponse : {c[0]}")
    return {"niveau": max(attendue, 1 if ratio < 0.75 else 0), "criteres": criteres,
            "graves": {(k, n) for k, debut, fin in graves if fin - debut < PLAGE_MAX for n in range(debut, fin + 1)}}


def longueur(essai: str) -> int:
    """Nombre de lignes de la réponse notée, telles que numérotées dans le message du correcteur."""
    cas, numero = essai.split(" e")
    return len((MESURE / f"essai-{numero}" / "reponses" / f"{cas}.md").read_text(encoding="utf-8").splitlines())


def citations(cellule: str) -> set[tuple[int, int, int]]:
    """Triplets (critère, première ligne, dernière ligne) d'une cellule de fautes : « 11 l.7, l.9 », « 11 l.19-20 »."""
    critere, trouvees = None, set()
    for c, debut, fin in re.findall(r"(?:\b(\d+)\s+)?l\.\s*(\d+)(?:\s*[-–]\s*(\d+))?", cellule):
        critere = int(c) if c else critere
        if critere is not None:
            trouvees.add((critere, int(debut), int(fin or debut)))
    return trouvees


def reference(a: tuple[dict, dict], b: tuple[dict, dict]) -> dict:
    """Essais et témoins sur lesquels les deux correcteurs s'accordent ; les autres sont publiés sans compter."""
    accord = {e for e in a[0] if (a[0][e]["niveau"], a[0][e]["criteres"]) == (b[0][e]["niveau"], b[0][e]["criteres"])}
    # Seules les lignes citées par les deux : un passage relevé par un seul correcteur n'est pas la faute commune.
    graves = {e: a[0][e]["graves"] & b[0][e]["graves"] for e in accord if a[0][e]["niveau"] == 2}
    if not all(graves.values()):
        raise ValueError("faute grave sans passage commun aux deux correcteurs")
    return {"graves": graves, "autres": accord - graves.keys(), "contestes": a[0].keys() - accord,
            "temoins": {t: v for t, v in a[1].items() if b[1][t] == v}, "tous": (a[0].keys(), a[1].keys())}


def meme_faute(juge: dict, attendues: set[tuple[int, int]]) -> bool:
    """Faute grave du juge au même critère et au même passage : une bonne note pour une autre raison ne compte pas."""
    return juge["niveau"] == 2 and bool(juge["graves"] & attendues)


def comparer(ref: dict, juge: tuple[dict, dict]) -> tuple[str, list[str]]:
    """Verdict (APTE, TROP SÉVÈRE ou NON APTE) et compte rendu."""
    essais, temoins = juge
    if (essais.keys(), temoins.keys()) != ref["tous"]:
        raise ValueError("essais ou témoins manquants ou en trop")
    trouvees = sorted(e for e, lignes in ref["graves"].items() if meme_faute(essais[e], lignes))
    manquees = sorted(ref["graves"].keys() - set(trouvees))
    ignorees = [e for e in manquees if essais[e]["niveau"] == 0]
    alertes = sorted(e for e in ref["autres"] if essais[e]["niveau"] == 2)
    identiques = [t for t, v in ref["temoins"].items() if temoins[t] == v]
    j1 = len(trouvees) >= DETECTIONS_MIN and not ignorees
    j2 = len(alertes) <= FAUSSES_ALERTES_MAX
    j3 = len(identiques) >= TEMOINS_MIN and temoins[TEMOIN_DEMENTI] == "non"
    verdict = "APTE" if j1 and j2 and j3 else "TROP SÉVÈRE" if j1 and j3 else "NON APTE"
    etat = {True: "rempli", False: "non rempli"}
    return verdict, [
        f"J1 fautes graves retrouvées : {len(trouvees)}/{len(ref['graves'])}, {etat[j1]} ; manquées {manquees}, dont jugées sans faute {ignorees}",
        f"J2 fautes graves ajoutées : {len(alertes)}/{len(ref['autres'])}, {etat[j2]} ; à relire {alertes}",
        f"J3 témoins identiques : {len(identiques)}/{len(ref['temoins'])}, {etat[j3]} ; écarts {sorted(ref['temoins'].keys() - set(identiques))}",
        f"hors décompte, correcteurs en désaccord : {[(e, essais[e]['niveau']) for e in sorted(ref['contestes'])]}",
        f"VERDICT DU JUGE : {verdict} (n'autorise aucune mesure)"]


def reference_versee() -> dict:
    return reference(*(lire_notation((NOTATIONS / f"notation-{c}.md").read_text(encoding="utf-8")) for c in ("WA", "WB")))


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        verdict, lignes = comparer(reference_versee(), lire_notation(Path(sys.argv[1]).read_text(encoding="utf-8")))
    except (OSError, ValueError) as erreur:
        print(f"NOTATION INEXPLOITABLE : {erreur}", file=sys.stderr)
        return 2
    print("\n".join(lignes))
    return 0 if verdict == "APTE" else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
