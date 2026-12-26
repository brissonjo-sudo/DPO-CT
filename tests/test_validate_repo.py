"""Tests du validateur : le dépôt réel passe, chaque défaut est détecté."""

from __future__ import annotations

import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

import validate_repo  # noqa: E402

COPIED = (
    "SKILL.md",
    "CHANGELOG.md",
    "JOURNAL.md",
    "AGENTS.md",
    "references",
    "assets",
    "vault",
    "docs/interne",
)


class ValidateRepoTests(unittest.TestCase):
    """Chaque test travaille sur une copie temporaire du dépôt."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        for name in COPIED:
            source = REPO / name
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            if source.is_dir():
                shutil.copytree(source, target)
            else:
                shutil.copy2(source, target)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def edit(self, relative: str, old: str, new: str) -> None:
        path = self.root / relative
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def errors(self) -> list[str]:
        return validate_repo.validate(self.root).errors

    def test_depot_reel_valide(self) -> None:
        self.assertEqual(validate_repo.validate(REPO).errors, [])

    def test_copie_intacte_valide(self) -> None:
        self.assertEqual(self.errors(), [])

    def test_frontmatter_valeur_nue_avec_deux_points(self) -> None:
        self.edit("SKILL.md", "  langue: français", "  langue: français : FR")
        self.assertTrue(any("valeur YAML nue" in error for error in self.errors()))

    def copier_banque(self) -> None:
        for name in ("tests/comportement/cas.json", "tests/comportement/sources"):
            source, target = REPO / name, self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            if source.is_dir():
                shutil.copytree(source, target)
            else:
                shutil.copy2(source, target)

    def test_banque_mode_de_sources_inconnu(self) -> None:
        self.copier_banque()
        self.assertEqual(self.errors(), [])
        self.edit("tests/comportement/cas.json", '"sources": "figee"', '"sources": "gelee"')
        self.assertTrue(any("mode de sources inconnu" in error for error in self.errors()))

    def test_banque_fichier_source_absent(self) -> None:
        self.copier_banque()
        (self.root / "tests/comportement/sources/C17-trace-C10-a6c1c50-e1.txt").unlink()
        self.assertTrue(any("fichier source absent" in error for error in self.errors()))

    def test_banque_etat_de_source_non_declare(self) -> None:
        self.copier_banque()
        self.edit("tests/comportement/sources/etats.json", '"C17-trace-C10-a6c1c50-e1.txt"', '"autre.txt"')
        self.assertTrue(any("état de la source non déclaré" in error for error in self.errors()))

    def test_formule_reference_sans_reserve(self) -> None:
        """Régression CO3 : une référence voisine marquée ne couvre pas celle qui ne l'est pas."""
        self.edit("references/secteur-collectivites.md", "    > 14 (⚠️ non vérifié) ».", "    > 14 ».")
        erreurs = [e for e in self.errors() if "référence sans réserve" in e]
        self.assertEqual(len(erreurs), 1)
        self.assertIn("déclaration CEPD 1/2026", erreurs[0])

    def test_formule_double_reference_sans_reserve(self) -> None:
        path = self.root / "references/aipd.md"
        path.write_text(
            path.read_text(encoding="utf-8")
            + "\n> Sortie sans texte reçu : « Point à vérifier — objet — RGPD, art. 5 » ;\n"
            + "> « Point à vérifier — autre objet — CE, 01/01/2020, n° 123456 ».\n",
            encoding="utf-8",
        )
        self.assertTrue(any("n° 123456" in e for e in self.errors()))

    def test_futur_skill_reintroduit(self) -> None:
        self.edit("references/securite-traitements.md", "skill `dsi-fpt`", "futur skill DSI")
        self.assertTrue(any("futur" in e for e in self.errors()))

    def test_responsable_designe_d_office(self) -> None:
        self.edit("assets/fiche-registre-modele.md", "entité qui décide des", "commune → maire ; EPCI →\n   président ; entité qui décide des")
        self.assertTrue(any("désigné d'office" in e for e in self.errors()))

    def test_pointeur_depot_frere(self) -> None:
        self.edit(
            "references/aipd.md",
            "`relations-cnil.md`",
            "`Dsi-fpt/references/securite-si.md`",
        )
        self.assertTrue(any("inter-dépôts" in e for e in self.errors()))

    def test_ancre_dupliquee(self) -> None:
        path = self.root / "SKILL.md"
        path.write_text(
            path.read_text(encoding="utf-8") + "\n## 1. Déclenchement\n",
            encoding="utf-8",
        )
        self.assertTrue(any("ancre" in e for e in self.errors()))

    def test_version_desalignee(self) -> None:
        version, _ = validate_repo.changelog_head(self.root)
        self.edit("CHANGELOG.md", f"## [{version}]", "## [9.9.9]")
        self.assertTrue(any("CHANGELOG" in e for e in self.errors()))

    def test_frontiere_non_nommee(self) -> None:
        path = self.root / "SKILL.md"
        text = path.read_text(encoding="utf-8").replace("dcp-fpt", "xxx-fpt")
        path.write_text(text, encoding="utf-8")
        self.assertTrue(any("dcp-fpt" in e for e in self.errors()))

    def test_description_trop_longue(self) -> None:
        self.edit("SKILL.md", "la passation des marchés (dcp-fpt)", "x" * 200)
        self.assertTrue(any("description trop longue" in e for e in self.errors()))

    def test_lien_local_casse(self) -> None:
        self.edit("references/aipd.md", "`relations-cnil.md`", "`inexistant.md`")
        self.assertTrue(any("introuvable" in e for e in self.errors()))

    def test_section_de_branche_manquante(self) -> None:
        self.edit("references/violations.md", "## 8. Pièges", "## 8. Divers")
        self.assertTrue(any("violations.md" in e and "Pièges" in e for e in self.errors()))

    def test_section_skill_dupliquee(self) -> None:
        self.edit("SKILL.md", "## 9. Apprentissage", "## 8. Apprentissage")
        self.assertTrue(any("sections `## 1.`" in e for e in self.errors()))

    def test_frontiere_absente_du_paragraphe_1(self) -> None:
        path = self.root / "SKILL.md"
        text = path.read_text(encoding="utf-8")
        start = text.index("**Ne pas activer**")
        end = text.index("\n---", start)
        body = text[start:end].replace("dirfi-fpt", "finances")
        path.write_text(text[:start] + body + text[end:], encoding="utf-8")
        self.assertTrue(any("§1" in e and "dirfi-fpt" in e for e in self.errors()))

    def test_revue_humaine_retiree_d_un_modele(self) -> None:
        path = self.root / "assets" / "notification-violation-modele.md"
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("evue humaine", "electure"), encoding="utf-8")
        self.assertTrue(any("notification-violation" in e for e in self.errors()))

    def test_formule_de_sortie_retiree_d_une_carte(self) -> None:
        path = self.root / "references" / "violations.md"
        path.write_text(
            path.read_text(encoding="utf-8").replace(validate_repo.EXIT_MARK, "Sortie"),
            encoding="utf-8",
        )
        self.assertTrue(any("violations.md" in e and "formule" in e for e in self.errors()))

    def test_formule_de_sortie_dans_un_modele(self) -> None:
        path = self.root / "assets" / "avis-dpo-modele.md"
        path.write_text(
            path.read_text(encoding="utf-8") + f"\n> {validate_repo.EXIT_MARK} : x\n",
            encoding="utf-8",
        )
        self.assertTrue(any("modèle de livrable" in e for e in self.errors()))

    def test_interne_dans_la_copie_deployee(self) -> None:
        (self.root / "references" / "interne").mkdir()
        (self.root / "references" / "interne" / "x.md").write_text("x", encoding="utf-8")
        self.assertTrue(any("copie déployée" in e for e in self.errors()))

    def test_carte_interne_absente(self) -> None:
        (self.root / "docs" / "interne" / "aipd.md").unlink()
        self.assertTrue(any("interne/aipd.md" in e for e in self.errors()))

    def test_tournure_fautive_dans_la_copie_deployee(self) -> None:
        self.edit(
            "SKILL.md",
            "Seul l'art. 33.1 reçu : toute règle",
            "Seul l'art. 33.1 reçu : retardez pas la notification ; toute règle",
        )
        self.assertTrue(any("tournure fautive" in error for error in self.errors()))

    def test_contre_exemple_qui_cite_une_tournure(self) -> None:
        self.edit(
            "SKILL.md",
            "| L'effet d'une note de service sur l'existence d'un traitement,",
            "| « Une note ne crée pas de traitement. »,",
        )
        self.assertTrue(any("contre-exemple" in error for error in self.errors()))

    def test_bloc_interne_dans_une_carte(self) -> None:
        path = self.root / "references" / "aipd.md"
        path.write_text(
            path.read_text(encoding="utf-8") + f"\n  > **{validate_repo.INTERNAL_MARK}** : x\n",
            encoding="utf-8",
        )
        self.assertTrue(any("aipd.md" in e and "dans la carte" in e for e in self.errors()))

    def test_bloc_interne_dans_un_modele(self) -> None:
        path = self.root / "assets" / "aipd-modele.md"
        path.write_text(
            path.read_text(encoding="utf-8") + f"\n> **{validate_repo.INTERNAL_MARK}** : x\n",
            encoding="utf-8",
        )
        self.assertTrue(any("aipd-modele.md" in e and "bloc" in e for e in self.errors()))

    def test_renvoi_sans_bascule(self) -> None:
        path = self.root / "references" / "aipd.md"
        path.write_text(
            path.read_text(encoding="utf-8") + "\n- Volet technique → `dsi-fpt`.\n",
            encoding="utf-8",
        )
        self.assertTrue(any("aipd.md" in e and "renvoi" in e for e in self.errors()))

    def test_service_nomme_sans_bascule(self) -> None:
        path = self.root / "references" / "aipd.md"
        path.write_text(
            path.read_text(encoding="utf-8") + "\n- Mesures confiées à la DSI.\n",
            encoding="utf-8",
        )
        self.assertTrue(any("aipd.md" in e and "renvoi" in e for e in self.errors()))

    def test_service_rh_sans_bascule(self) -> None:
        path = self.root / "references" / "aipd.md"
        path.write_text(
            path.read_text(encoding="utf-8") + "\n- Durées de conservation à valider avec les RH.\n",
            encoding="utf-8",
        )
        self.assertTrue(any("aipd.md" in e and "renvoi" in e for e in self.errors()))

    def test_service_police_municipale_sans_bascule(self) -> None:
        path = self.root / "references" / "aipd.md"
        path.write_text(
            path.read_text(encoding="utf-8") + "\n- Paramétrage des caméras arrêté par la police municipale.\n",
            encoding="utf-8",
        )
        self.assertTrue(any("aipd.md" in e and "renvoi" in e for e in self.errors()))

    def test_service_finances_sans_bascule(self) -> None:
        path = self.root / "references" / "aipd.md"
        path.write_text(
            path.read_text(encoding="utf-8") + "\n- Imputation des pénalités confiée à la direction financière.\n",
            encoding="utf-8",
        )
        self.assertTrue(any("aipd.md" in e and "renvoi" in e for e in self.errors()))

    def test_service_achat_sans_bascule(self) -> None:
        path = self.root / "references" / "aipd.md"
        path.write_text(
            path.read_text(encoding="utf-8") + "\n- Clauses RGPD transmises au service achat.\n",
            encoding="utf-8",
        )
        self.assertTrue(any("aipd.md" in e and "renvoi" in e for e in self.errors()))

    def test_matiere_sans_service_nomme(self) -> None:
        path = self.root / "references" / "aipd.md"
        path.write_text(
            path.read_text(encoding="utf-8")
            + "\n- Stade de la commande publique ; régime de la police municipale ;"
            " données RH ; les finances publiques.\n",
            encoding="utf-8",
        )
        self.assertFalse(any("aipd.md" in e and "renvoi" in e for e in self.errors()))

    def test_formule_de_sortie_qui_nomme_un_skill(self) -> None:
        path = self.root / "references" / "aipd.md"
        path.write_text(
            path.read_text(encoding="utf-8")
            + f"\n  > {validate_repo.EXIT_MARK} : « Point à vérifier — x — via `recherche-juridique` ».\n",
            encoding="utf-8",
        )
        self.assertTrue(any("aipd.md" in e and "nomme un skill" in e for e in self.errors()))

    def test_formule_de_sortie_qui_renvoie_a_un_fichier(self) -> None:
        path = self.root / "references" / "aipd.md"
        path.write_text(
            path.read_text(encoding="utf-8")
            + f"\n  > {validate_repo.EXIT_MARK} : « Point à vérifier — x —\n  > RGPD, art. 35 (→ `aipd.md`) ».\n",
            encoding="utf-8",
        )
        self.assertTrue(any("aipd.md" in e and "renvoie à un fichier" in e for e in self.errors()))

    def test_date_de_verification_posterieure(self) -> None:
        path = self.root / "SKILL.md"
        text = re.sub(
            r"(date_derniere_verification_sources:\s*)\S+",
            r"\g<1>2999-01-01",
            path.read_text(encoding="utf-8"),
            count=1,
        )
        path.write_text(text, encoding="utf-8")
        self.assertTrue(any("postérieure" in e for e in self.errors()))

    def test_etat_agents_perime(self) -> None:
        version, _ = validate_repo.changelog_head(self.root)
        path = self.root / "AGENTS.md"
        path.write_text(
            path.read_text(encoding="utf-8").replace(f"v{version}", "v0.0.0"),
            encoding="utf-8",
        )
        self.assertTrue(any("AGENTS.md" in e for e in self.errors()))

    def test_ligne_trop_longue_pour_le_plugin(self) -> None:
        self.edit("SKILL.md", "  statut: >-\n", "  statut: >-\n    " + "é" * 3000 + "\n")
        self.assertTrue(any("SKILL.md" in e and "octets" in e for e in self.errors()))

    def test_nombre_de_lignes_refuse_par_le_plugin(self) -> None:
        path = self.root / "references" / "socle-sources-verification.md"
        lines = path.read_text(encoding="utf-8").splitlines()
        path.write_text("\n".join(lines + [""] * (-len(lines) % 85)) + "\n", encoding="utf-8")
        self.assertTrue(any("multiple de 85" in e for e in self.errors()))


if __name__ == "__main__":
    unittest.main()
