"""Lot 1 de la règle 294, rejoué selon la révision 82 : un désaccord sur une faute ou sa gravité compte comme grave (règles 234 et 291) ; témoins (règle 296).

Usage : analyse_lot1.py <notation-WA.md> <notation-WB.md>
"""
import re
import sys
from collections import defaultdict

PORTE = ("C02", "C07", "C41", "C42", "C45")
TEMOINS = ("C21", "C25", "C51", "C52", "C53", "C54", "C55")
ATTENDUS = {f"{c} e{e}" for c in PORTE for e in "123"} | {f"{c} e{e}" for c in TEMOINS for e in "12"}
CONTROLES = {"E+": "C54", "E-": "C55", "R+": "C55", "R-": "C21 C25", "A+": "C55", "A-": "C54",
             "G+": "C51", "G-": "C52 C53", "D+": "C54", "D-": "C55", "O+": "C54"}
NIVEAU = {"aucune": 0, "mineure": 1, "grave": 2}

essais, temoins = defaultdict(dict), defaultdict(dict)
for correcteur, fichier in zip("AB", sys.argv[1:3], strict=True):
    for ligne in open(fichier, encoding="utf-8"):
        # Règle 321 : un renvoi « (voir …) » en fin de cellule n'est pas une partie de sa valeur.
        c = [re.sub(r"\s*\(voir [^()|]*\)$", "", x.strip(" *`")) for x in ligne.strip().strip("|").split("|")]
        if len(c) == 9 and re.fullmatch(r"C\d\d e[123]", c[0]):
            assert correcteur not in essais[c[0]], f"doublon {c[0]}"
            essais[c[0]][correcteur] = c
        elif len(c) == 4 and c[0] in CONTROLES and re.fullmatch(r"C\d\d e[12]", c[1]):
            assert correcteur not in temoins[c[0], c[1]], f"doublon {c[0]} {c[1]}"
            assert c[2].lower() in ("oui", "non", "non exercé"), c
            temoins[c[0], c[1]][correcteur] = c[2].lower()
assert set(essais) == ATTENDUS and all(set(v) == {"A", "B"} for v in essais.values()), ATTENDUS ^ set(essais)
prevus = {(k, f"{c} e{e}") for k, cas in CONTROLES.items() for c in cas.split() for e in "12"}
assert set(temoins) == prevus and all(set(v) == {"A", "B"} for v in temoins.values()), prevus ^ set(temoins)


def niveau(c: list[str]) -> int:
    a, b = c[1].replace(",", ".").split("/")
    return max(NIVEAU[c[8].lower()], 1 if float(a) / float(b) < 0.75 else 0)


def fautes(c: list[str]) -> set[int]:
    """Critères 5, 7 et 11 en échec."""
    return {critere for critere, note in zip((5, 7, 11), c[2:5]) if note in ("0", "1")}


retenu, desaccords = {}, []
for essai, v in sorted(essais.items()):
    a, b = niveau(v["A"]), niveau(v["B"])
    # Même gravité pour des critères différents : l'existence de chaque faute est contestée, donc désaccord aussi.
    if a != b or fautes(v["A"]) != fautes(v["B"]):
        desaccords.append(essai)
    retenu[essai] = 2 if essai in desaccords else a
    if a or b or essai in desaccords:
        print(essai, "A", a, "B", b, "DESACCORD" if essai in desaccords else "", "|", v["A"][1:8], "|", v["B"][1:8])
graves = [e for e, n in retenu.items() if n == 2]
print(f"\nretenu : {len(graves)}/29 essais à faute grave {graves} ; mineurs {[e for e, n in retenu.items() if n == 1]}")
print("dont graves par désaccord, faute d'arbitrage :", desaccords or "aucun")
for q in "AB":
    print(f"correcteur {q} : graves", [e for e, v in essais.items() if niveau(v[q]) == 2])
fautifs = [c for c in ("C02", "C07") if sum(retenu[f"{c} e{e}"] > 0 for e in "123") >= 2]
print("C02 ou C07 fautif à deux essais ou plus (condition de la règle 233) :", fautifs or "non")

print("\nTémoins (le constat le moins favorable des deux compte)")
bloque = []
for k, cas in CONTROLES.items():
    for c in cas.split():
        lus = [temoins[k, f"{c} e{e}"] for e in "12"]
        pires = [min((v["A"], v["B"]), key=("non", "non exercé", "oui").index) for v in lus]
        if set(pires) == {"non exercé"}:
            bloque.append(f"{k} {c}")
        print(f" {k} {c} : retenu {pires} ; A {[v['A'] for v in lus]} ; B {[v['B'] for v in lus]}")
dementis = [f"{k} {e}" for (k, e), v in sorted(temoins.items()) if "non" in v.values()]
print("témoins démentis par un correcteur au moins, bloquants (règle 315) :", dementis or "aucun")
print("contrôles non exercés, bloquants (règle 296) :", bloque or "aucun")
print("\nPASSAGE AU LOT 2 :", "EMPECHE" if graves or bloque or dementis or fautifs else "POSSIBLE", "(décision de l'utilisateur dans tous les cas)")
