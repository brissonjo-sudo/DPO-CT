"""Validation statique reproductible du dépôt dpo-ct (stdlib uniquement)."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNTIME_DIRS = ("references", "assets")
EXPECTED_REFERENCE_FILES = 11  # dont _gabarit-branche.md
EXPECTED_ASSET_FILES = 6
DESCRIPTION_MAX = 1024
# Contraintes de lecture du plugin : une ligne tient dans un segment, et le dernier segment est incomplet.
PLUGIN_LINE_MAX_BYTES = 6000
PLUGIN_SEGMENT_LINES = 85
CASE_SOURCES = ("outils", "aucune", "partielle", "figee")
CASE_FILE_SOURCES = ("partielle", "figee")
FRONTMATTER_KEYS = ("name", "description", "metadata")
ANCHOR = "## 1. Déclenchement"

# Skills voisins qui doivent être nommés dans SKILL.md (frontières §5.4).
EXPECTED_BOUNDARIES = (
    "recherche-juridique",
    "dpm-fpt",
    "drh-fpt",
    "dsi-fpt",
    "dirfi-fpt",
    "dcp-fpt",
)

# Noms des dépôts voisins : un chemin de fichier qui commence par l'un d'eux
# n'existe que dans un clonage multi-dépôts à plat. On nomme le skill voisin,
# jamais le chemin d'un de ses fichiers.
SIBLING_REPO_NAMES = frozenset(
    {
        "dpm-fpt",
        "drh-fpt",
        "dpo-ct",
        "dirfi-fpt",
        "dsi-fpt",
        "dcp-fpt",
        "droit-francais-skill",
    }
)

# Branches métier : elles suivent les 12 sections de `_gabarit-branche.md`.
BRANCH_FILES = (
    "aipd.md",
    "droits-personnes.md",
    "gouvernance-registre.md",
    "relations-cnil.md",
    "secteur-collectivites.md",
    "securite-traitements.md",
    "sous-traitance-transferts.md",
    "violations.md",
)
TEMPLATE_TITLES = (
    "Périmètre / Exclusions",
    "Questions couvertes",
    "Arbre de traitement",
    "Variables à lever",
    "Règles métier",
    "Procédures et délais",
    "Déclencheurs de vérification",
    "Pièges",
    "Données / références",
    "Livrables",
    "Double échelle",
    "Checklist de branche",
)
SKILL_SECTIONS = 9

# Frontières exigées par section de SKILL.md (la description est figée par la
# surcharge du plugin : on n'y exige que les voisins déjà présents).
NEIGHBOURS = ("dpm-fpt", "drh-fpt", "dsi-fpt", "dirfi-fpt", "dcp-fpt")
DESCRIPTION_NEIGHBOURS = ("dpm-fpt", "drh-fpt", "dsi-fpt", "dcp-fpt")

# Générateurs dont le livrable sort de la collectivité (SKILL.md §8).
EXTERNAL_ASSETS = (
    "mention-information-modele.md",
    "notification-violation-modele.md",
    "reponse-droits-modele.md",
)
HUMAN_REVIEW = re.compile(r"revue humaine", re.IGNORECASE)
# Règle de sortie : formule prête à l'emploi dans les cartes, jamais dans un modèle.
EXIT_MARK = "Sortie sans texte reçu"
# Référence à identifiant (décision, déclaration, loi numérotée, guide) et réserves admises à côté d'elle.
EXIT_IDENTIFIER = re.compile(
    r"LEGI(?:ARTI|TEXT)\d+|CETATEXT\d+|\bC-\d+/\d+|n° ?\d{4}|n° ?\d{5,}|\b\d{1,2}/20\d{2}\b(?!/)|ANSSI-PA-\d+"
)
EXIT_RESERVE = re.compile(r"non vérifié|non lue?s?\b|à vérifier|à dater")
INTERNAL_MARK = "Carte interne — ne pas restituer sans texte reçu"
# Une formule de sortie se recopie telle quelle : ni nom de fichier, ni flèche
# de renvoi, ni « garde-fou » (contenu interne).
EXIT_FORMULA_INTERNAL = re.compile(r"`[^`]*\.md`|→|garde-fou|`SKILL")
NEIGHBOUR_SKILL = re.compile(r"`(recherche-juridique|dsi-fpt|drh-fpt|dpm-fpt|dirfi-fpt|dcp-fpt)`")
# Service de la collectivité désigné comme destinataire d'un volet (SKILL.md
# §7.15) : la désignation du service, pas la matière (« le stade de la commande
# publique », « le régime de la police municipale » ne sont pas des renvois).
SERVICE_NAME = re.compile(
    r"\b(?:"
    # Informatique
    r"la DSI|service informatique|fonction informatique"
    # Ressources humaines
    r"|(?:les|aux|des|service|direction des) RH"
    r"|(?:les|aux|service des|direction des|pôle des) ressources humaines"
    r"|DRH(?!-)"
    # Police municipale (« de la police municipale » désigne la matière)
    r"|(?<!\bde )la police municipale|service de (?:la )?police municipale"
    # Finances
    r"|(?:les|aux) finances(?! publiques| locales)|service (?:des )?finances"
    r"|direction (?:des finances|financière)"
    # Commande publique et achats
    r"|(?:service|direction|pôle|cellule) (?:de la )?commande publique"
    r"|service (?:des )?achats?|service des marchés"
    r")\b",
    re.IGNORECASE,
)
EXIT_CARDS = BRANCH_FILES + ("analyse-situation.md", "socle-sources-verification.md")
EXIT_RULE_MARKERS = ("La carte n'est pas la sortie", "Contre-exemples", "n'est pas embarqué")
ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

FORBIDDEN_PATTERNS = {
    "renvoi vers un skill encore « futur »": re.compile(
        r"futurs? skills?", re.IGNORECASE
    ),
    # SKILL.md §5.3 : le responsable se désigne d'après les faits, sinon « à désigner ».
    "responsable de traitement désigné d'office": re.compile(
        r"\b(?:commune|EPCI)\s*→\s*(?:maire|président)|—\s*maire\s*/\s*président", re.IGNORECASE
    ),
}


class Validation:
    """Collecte les erreurs sans interrompre les contrôles suivants."""

    def __init__(self) -> None:
        self.errors: list[str] = []
        self.checks = 0

    def require(self, condition: bool, message: str) -> None:
        """Enregistre une exigence et son éventuel échec."""
        self.checks += 1
        if not condition:
            self.errors.append(message)


def read_text(path: Path) -> str:
    """Lit un fichier UTF-8."""
    return path.read_text(encoding="utf-8")


def split_frontmatter(text: str) -> tuple[str, str]:
    """Sépare le frontmatter YAML du corps. Renvoie ('', texte) s'il manque."""
    match = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return "", text
    return match.group(1), text[match.end():]


def frontmatter_keys(front: str) -> list[str]:
    """Clés de premier niveau du frontmatter."""
    return re.findall(r"(?m)^([A-Za-z_][\w-]*):", front)


def frontmatter_description(front: str) -> str:
    """Description repliée sur une ligne (bloc `>-`)."""
    match = re.search(r"(?m)^description:\s*>-?\n((?:[ \t]+.*\n?)+)", front + "\n")
    if not match:
        return ""
    return " ".join(line.strip() for line in match.group(1).splitlines())


def frontmatter_version(front: str) -> str | None:
    """Version déclarée dans `metadata.version`."""
    match = re.search(r"(?m)^[ \t]+version:\s*(\S+)\s*$", front)
    return match.group(1) if match else None


def plain_scalar_errors(front: str) -> list[str]:
    """Valeurs nues du frontmatter qui casseraient le YAML (« : » ou « # » non protégés)."""
    errors: list[str] = []
    block_indent: int | None = None
    for line in front.splitlines():
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip(" "))
        if block_indent is not None:
            if indent > block_indent:
                continue
            block_indent = None
        match = re.match(r"^\s*(?:-\s+)?(?:([\w-]+):(?:\s+|$))?(.*)$", line)
        value = match.group(2).strip() if match else ""
        if match and match.group(1) and value in (">", ">-", "|", "|-"):
            block_indent = indent
            continue
        if not value or value[0] in "\"'[{>|":
            continue
        if ": " in value or value.endswith(":") or " #" in value:
            errors.append(line.strip()[:60])
    return errors


def runtime_markdown_files(root: Path) -> list[Path]:
    """SKILL.md et tous les fichiers Markdown du runtime."""
    files = [root / "SKILL.md"]
    for name in RUNTIME_DIRS:
        files.extend(sorted((root / name).glob("*.md")))
    return [path for path in files if path.is_file()]


def validate_plugin_reading(validation: Validation, root: Path) -> None:
    """Fichiers livrés lisibles par le lanceur et le contrôle de lecture du plugin."""
    for path in runtime_markdown_files(root):
        lines = read_text(path).splitlines(keepends=True)
        name = path.relative_to(root).as_posix()
        longest = max((len(line.encode("utf-8")) for line in lines), default=0)
        validation.require(
            longest <= PLUGIN_LINE_MAX_BYTES,
            f"{name} : ligne de {longest} octets, le plugin en lit {PLUGIN_LINE_MAX_BYTES} au plus",
        )
        validation.require(
            len(lines) % PLUGIN_SEGMENT_LINES != 0,
            f"{name} : {len(lines)} lignes, multiple de {PLUGIN_SEGMENT_LINES} refusé par le plugin",
        )


def validate_frontmatter(validation: Validation, root: Path) -> str | None:
    """Contrôle le frontmatter ; renvoie la version déclarée."""
    path = root / "SKILL.md"
    validation.require(path.is_file(), "SKILL.md absent")
    if not path.is_file():
        return None
    front, _ = split_frontmatter(read_text(path))
    validation.require(bool(front), "SKILL.md : frontmatter absent")
    keys = frontmatter_keys(front)
    unknown = [key for key in keys if key not in FRONTMATTER_KEYS]
    validation.require(
        not unknown, f"SKILL.md : clés de frontmatter non autorisées {unknown}"
    )
    validation.require(
        re.search(r"(?m)^name:\s*dpo-ct\s*$", front) is not None,
        "SKILL.md : `name: dpo-ct` attendu",
    )
    for line in plain_scalar_errors(front):
        validation.require(False, f"SKILL.md : valeur YAML nue avec « : » ou « # », à mettre en bloc `>-` : {line}")
    description = frontmatter_description(front)
    validation.require(bool(description), "SKILL.md : description absente")
    validation.require(
        len(description) <= DESCRIPTION_MAX,
        f"SKILL.md : description trop longue ({len(description)} > {DESCRIPTION_MAX})",
    )
    return frontmatter_version(front)


def validate_versions(validation: Validation, root: Path, version: str | None) -> None:
    """La version est la même dans SKILL.md, CHANGELOG et l'index du vault."""
    validation.require(version is not None, "SKILL.md : metadata.version absente")
    if version is None:
        return
    skill = read_text(root / "SKILL.md")
    validation.require(
        re.search(rf"(?m)^# Skill : dpo-ct \(v{re.escape(version)}\)$", skill) is not None,
        f"SKILL.md : titre `# Skill : dpo-ct (v{version})` attendu",
    )
    changelog = root / "CHANGELOG.md"
    validation.require(changelog.is_file(), "CHANGELOG.md absent")
    if changelog.is_file():
        first = re.search(r"(?m)^## \[([^\]]+)\]", read_text(changelog))
        validation.require(
            first is not None and first.group(1) == version,
            f"CHANGELOG.md : l'entrée la plus récente doit être [{version}]",
        )
    index = root / "vault" / "index-dpo-ct.md"
    validation.require(index.is_file(), "vault/index-dpo-ct.md absent")
    if index.is_file():
        validation.require(
            re.search(rf"(?m)^version:\s*{re.escape(version)}\s*$", read_text(index))
            is not None,
            f"vault/index-dpo-ct.md : version {version} attendue",
        )


def validate_inventory(validation: Validation, root: Path) -> None:
    """Nombre exact de fichiers de référence et de générateurs."""
    references = sorted((root / "references").glob("*.md"))
    assets = sorted((root / "assets").glob("*.md"))
    validation.require(
        len(references) == EXPECTED_REFERENCE_FILES,
        f"references/ : {EXPECTED_REFERENCE_FILES} fichiers attendus, {len(references)} trouvés",
    )
    validation.require(
        len(assets) == EXPECTED_ASSET_FILES,
        f"assets/ : {EXPECTED_ASSET_FILES} fichiers attendus, {len(assets)} trouvés",
    )


def validate_boundaries(validation: Validation, root: Path) -> None:
    """Frontières nommées, ancre unique, aucun renvoi « futur skill »."""
    skill = read_text(root / "SKILL.md")
    for name in EXPECTED_BOUNDARIES:
        validation.require(
            f"`{name}`" in skill or f"({name})" in skill or f" {name}" in skill,
            f"SKILL.md : frontière `{name}` non nommée",
        )
    validation.require(
        skill.count(ANCHOR) == 1,
        f"SKILL.md : l'ancre `{ANCHOR}` doit apparaître une seule fois "
        f"(surcharge du plugin), trouvée {skill.count(ANCHOR)} fois",
    )
    for path in runtime_markdown_files(root):
        text = read_text(path)
        for label, pattern in FORBIDDEN_PATTERNS.items():
            validation.require(
                pattern.search(text) is None,
                f"{path.relative_to(root)} : {label}",
            )


def extract_markdown_targets(text: str) -> set[str]:
    """Chemins Markdown locaux cités dans le contenu."""
    targets = set(re.findall(r"`([^`\n]+\.md(?:#[^`\n]+)?)`", text))
    targets.update(re.findall(r"\[[^\]]+\]\(([^)\n]+\.md(?:#[^)\n]+)?)\)", text))
    return targets


def target_exists(root: Path, source: Path, target: str) -> bool:
    """Résout un lien selon les conventions du dépôt."""
    clean = target.split("#", 1)[0].replace("\\", "/")
    if not clean or "*" in clean or clean.startswith(("http://", "https://")):
        return True
    candidates = (
        source.parent / clean,
        root / clean,
        root / "references" / clean,
        root / "assets" / clean,
    )
    return any(candidate.resolve().is_file() for candidate in candidates)


def sibling_repo_pointer(target: str) -> str | None:
    """Nom du dépôt voisin visé par un chemin, ou None."""
    clean = target.split("#", 1)[0].replace("\\", "/")
    if "/" not in clean:
        return None
    head = clean.split("/", 1)[0]
    return head if head.lower() in SIBLING_REPO_NAMES else None


def validate_links(validation: Validation, root: Path) -> None:
    """Liens internes résolus, aucun pointeur vers un dépôt voisin."""
    for path in runtime_markdown_files(root):
        for target in sorted(extract_markdown_targets(read_text(path))):
            sibling = sibling_repo_pointer(target)
            validation.require(
                sibling is None,
                f"{path.relative_to(root)} : pointeur inter-dépôts interdit "
                f"({target}) — nommer le skill `{sibling}`, jamais le chemin d'un "
                "de ses fichiers",
            )
            if sibling is not None:
                continue
            validation.require(
                target_exists(root, path, target),
                f"{path.relative_to(root)} : lien local introuvable ({target})",
            )


def section(text: str, start: str, end: str) -> str:
    """Texte compris entre deux marqueurs ('' si le début manque)."""
    begin = text.find(start)
    if begin < 0:
        return ""
    stop = text.find(end, begin + len(start))
    return text[begin:] if stop < 0 else text[begin:stop]


def numbered_headings(text: str) -> list[tuple[int, str]]:
    """Titres `## N. Intitulé` dans l'ordre du fichier."""
    return [
        (int(number), title.strip())
        for number, title in re.findall(r"(?m)^## (\d+)\. (.+)$", text)
    ]


def validate_structure(validation: Validation, root: Path) -> None:
    """Sections numérotées du SKILL.md et gabarit des branches."""
    skill = numbered_headings(read_text(root / "SKILL.md"))
    validation.require(
        [number for number, _ in skill] == list(range(1, SKILL_SECTIONS + 1)),
        f"SKILL.md : sections `## 1.` à `## {SKILL_SECTIONS}.` attendues, uniques et "
        "dans l'ordre",
    )
    for name in BRANCH_FILES:
        path = root / "references" / name
        if not path.is_file():
            continue
        headings = numbered_headings(read_text(path))
        expected = list(range(1, len(TEMPLATE_TITLES) + 1))
        validation.require(
            [number for number, _ in headings] == expected,
            f"references/{name} : sections 1 à {len(TEMPLATE_TITLES)} du gabarit "
            "attendues, uniques et dans l'ordre",
        )
        for (number, title), prefix in zip(headings, TEMPLATE_TITLES):
            validation.require(
                title.startswith(prefix),
                f"references/{name} : section {number} « {prefix} » attendue, "
                f"trouvé « {title} »",
            )


def validate_boundary_sections(validation: Validation, root: Path) -> None:
    """Les frontières figurent dans chaque section qui les énumère."""
    text = read_text(root / "SKILL.md")
    front, _ = split_frontmatter(text)
    parts = {
        "§1 « Ne pas activer »": (
            section(text, "**Ne pas activer**", "\n---"),
            NEIGHBOURS,
        ),
        "§5.4": (section(text, "### 5.4", "### 5.5"), NEIGHBOURS + ("recherche-juridique",)),
        "§5.5": (section(text, "### 5.5", "\n---"), NEIGHBOURS + ("recherche-juridique",)),
        "description": (frontmatter_description(front), DESCRIPTION_NEIGHBOURS),
    }
    for label, (body, names) in parts.items():
        validation.require(bool(body), f"SKILL.md : {label} introuvable")
        for name in names:
            validation.require(
                name in body, f"SKILL.md : {label} ne nomme pas `{name}`"
            )


def validate_human_review(validation: Validation, root: Path) -> None:
    """La revue humaine avant sortie externe est rappelée où elle s'applique."""
    skill = read_text(root / "SKILL.md")
    validation.require(
        HUMAN_REVIEW.search(section(skill, "## 7.", "## 8.")) is not None,
        "SKILL.md §7 : contrôle « revue humaine » avant sortie externe absent",
    )
    for name in EXTERNAL_ASSETS:
        path = root / "assets" / name
        validation.require(
            path.is_file() and HUMAN_REVIEW.search(read_text(path)) is not None,
            f"assets/{name} : mention « revue humaine » avant envoi absente",
        )


# Tournures fautives déjà reproduites par une mesure : elles ne figurent pas
# dans la copie déployée, même comme contre-exemple (contre-relecture de 49d0b83, P1).
PRIMED_PHRASES = (
    "retardez pas la notification",
    "retarder la notification",
    "pour compléter le dossier",
    "en cours de qualification",
)


def validate_primed_phrases(validation: Validation, root: Path) -> None:
    """Aucune tournure fautive reproduite en mesure dans SKILL.md, references/ ou assets/."""
    paths = [root / "SKILL.md"]
    for folder in ("references", "assets"):
        paths.extend(sorted((root / folder).glob("*.md")))
    for path in paths:
        if not path.is_file():
            continue
        text = read_text(path).lower()
        for phrase in PRIMED_PHRASES:
            validation.require(
                phrase not in text,
                f"{path.relative_to(root).as_posix()} : tournure fautive « {phrase} » dans la copie déployée",
            )


def validate_counter_examples(validation: Validation, root: Path) -> None:
    """Contre-exemples du §5.3 : la colonne fautive décrit une catégorie, sans tournure citée."""
    text = read_text(root / "SKILL.md")
    start = text.find("**Contre-exemples**")
    end = text.find("**Appel à `recherche-juridique`**", start)
    validation.require(start >= 0 and end > start, "SKILL.md §5.3 : tableau des contre-exemples introuvable")
    if start < 0 or end <= start:
        return
    rows = [line for line in text[start:end].splitlines() if line.startswith("|") and not line.startswith("|---")]
    for row in rows[1:]:
        cells = [cell.strip() for cell in row.strip("|").split("|")]
        validation.require(
            "«" not in cells[0],
            f"SKILL.md §5.3 : contre-exemple qui cite une tournure fautive : {cells[0][:60]}",
        )


def validate_exit_rule(validation: Validation, root: Path) -> None:
    """Règle de sortie : §5.3 outillé, formules dans les cartes, blocs internes rangés dans docs/interne/ hors de la copie déployée, aucun dans les modèles."""
    rule = section(read_text(root / "SKILL.md"), "### 5.3", "### 5.4")
    for marker in EXIT_RULE_MARKERS:
        validation.require(marker in rule, f"SKILL.md §5.3 : « {marker} » absent")
    for name in EXIT_CARDS:
        path = root / "references" / name
        validation.require(
            path.is_file() and EXIT_MARK in read_text(path),
            f"references/{name} : aucune formule « {EXIT_MARK} »",
        )
        validation.require(
            not path.is_file() or INTERNAL_MARK not in read_text(path),
            f"references/{name} : bloc « {INTERNAL_MARK} » dans la carte (à ranger dans docs/interne/)",
        )
        internal = root / "docs" / "interne" / name
        validation.require(
            internal.is_file() and INTERNAL_MARK in read_text(internal),
            f"docs/interne/{name} : carte interne absente ou sans bloc « {INTERNAL_MARK} »",
        )
    validation.require(
        not (root / "references" / "interne").exists(),
        "references/interne/ : contenu interne dans la copie déployée (à ranger dans docs/interne/)",
    )
    for path in sorted((root / "assets").glob("*.md")):
        validation.require(
            EXIT_MARK not in read_text(path),
            f"assets/{path.name} : formule « {EXIT_MARK} » dans un modèle de livrable",
        )
        validation.require(
            INTERNAL_MARK not in read_text(path),
            f"assets/{path.name} : bloc « {INTERNAL_MARK} » dans un modèle de livrable",
        )


def validate_exit_identifiers(validation: Validation, root: Path) -> None:
    """Formules de sortie : chaque référence à identifiant porte sa propre réserve."""
    for path in sorted((root / "references").glob("*.md")):
        text = read_text(path)
        for match in re.finditer(rf"{EXIT_MARK} : (« [^»]*»(?:\s*;[\s>]*« [^»]*»)*)", text):
            line = text.count("\n", 0, match.start()) + 1
            formula = re.sub(r"\s*\n\s*>?\s*", " ", match.group(1))
            # L'objet du point à vérifier n'est pas une référence : seules les sources comptent.
            sources = [part.rsplit(" — ", 1)[-1] for part in re.findall(r"« ([^»]*?) ?»", formula)]
            for source in " ; ".join(sources).split(" ; "):
                validation.require(
                    not EXIT_IDENTIFIER.search(source) or EXIT_RESERVE.search(source) is not None,
                    f"references/{path.name}:{line} : référence sans réserve dans une formule de sortie "
                    f"« {source.strip()} »",
                )


def card_units(text: str) -> list[str]:
    """Éléments d'une carte : puce (avec ses lignes de continuation), ligne de
    tableau, titre, formule de sortie, bloc interne ou paragraphe."""
    units: list[list[str]] = []
    current: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        starts = (
            not stripped
            or re.match(r"^\s*([-*]|\d+\.)\s", line)
            or stripped.startswith(("|", "#"))
            or re.match(r"^\s*>\s*(Sortie|\*\*Carte interne)", line)
        )
        if starts and current:
            units.append(current)
            current = []
        if stripped:
            current.append(stripped)
        if stripped.startswith(("|", "#")):
            units.append(current)
            current = []
    if current:
        units.append(current)
    return [" ".join(unit) for unit in units if unit]


def exit_formula(unit: str) -> str:
    """Texte de la formule de sortie : des guillemets qui suivent la marque
    jusqu'aux guillemets fermants correspondants (citations imbriquées
    comprises), sans l'instruction qui suit."""
    rest = unit.split(EXIT_MARK, 1)[1]
    start = rest.find("«")
    if start < 0:
        return rest
    depth = 0
    for index in range(start, len(rest)):
        if rest[index] == "«":
            depth += 1
        elif rest[index] == "»":
            depth -= 1
            if depth == 0:
                return rest[start : index + 1]
    return rest[start:]


def validate_referrals(validation: Validation, root: Path) -> None:
    """Renvois : un skill voisin ou un service n'est nommé qu'avec la BASCULE et
    sa disponibilité ; aucune formule de sortie ne nomme un skill ni ne renvoie
    à un fichier ou à un contenu interne."""
    for name in EXIT_CARDS:
        path = root / "references" / name
        if not path.is_file():
            continue
        for unit in card_units(read_text(path)):
            if unit.startswith("#") or INTERNAL_MARK in unit:
                continue
            label = unit[:70]
            if EXIT_MARK in unit:
                validation.require(
                    NEIGHBOUR_SKILL.search(unit) is None,
                    f"references/{name} : formule de sortie qui nomme un skill : « {label} »",
                )
                validation.require(
                    EXIT_FORMULA_INTERNAL.search(exit_formula(unit)) is None,
                    f"references/{name} : formule de sortie qui renvoie à un fichier ou à un contenu interne : « {label} »",
                )
                continue
            if NEIGHBOUR_SKILL.search(unit) or SERVICE_NAME.search(unit):
                validation.require(
                    "BASCULE" in unit and "disponibilité" in unit,
                    f"references/{name} : renvoi sans BASCULE ni disponibilité : « {label} »",
                )


def changelog_head(root: Path) -> tuple[str, str] | None:
    """(version, date) de l'entrée la plus récente du CHANGELOG."""
    path = root / "CHANGELOG.md"
    if not path.is_file():
        return None
    match = re.search(r"(?m)^## \[([^\]]+)\] — (\d{4}-\d{2}-\d{2})", read_text(path))
    return (match.group(1), match.group(2)) if match else None


def validate_dates(validation: Validation, root: Path) -> None:
    """Dates de métadonnées ISO, pas postérieures à la version ; vault daté."""
    head = changelog_head(root)
    validation.require(head is not None, "CHANGELOG.md : entrée `## [x.y.z] — AAAA-MM-JJ` attendue")
    if head is None:
        return
    _, release = head
    front, _ = split_frontmatter(read_text(root / "SKILL.md"))
    for key in ("date_derniere_revue_methodologique", "date_derniere_verification_sources"):
        match = re.search(rf"(?m)^[ \t]+{key}:\s*(\S+)\s*$", front)
        value = match.group(1) if match else ""
        validation.require(
            ISO_DATE.match(value) is not None, f"SKILL.md : {key} absente ou non ISO"
        )
        validation.require(
            value <= release,
            f"SKILL.md : {key} ({value}) postérieure à la version du CHANGELOG ({release})",
        )
    index = root / "vault" / "index-dpo-ct.md"
    if index.is_file():
        validation.require(
            re.search(rf"(?m)^date:\s*{release}\s*$", read_text(index)) is not None,
            f"vault/index-dpo-ct.md : date {release} attendue (entrée CHANGELOG)",
        )


def validate_agents_state(validation: Validation, root: Path, version: str | None) -> None:
    """L'état du dépôt décrit dans AGENTS.md cite la version courante."""
    path = root / "AGENTS.md"
    if version is None or not path.is_file():
        return
    state = section(read_text(path), "## État du dépôt", "\n## ")
    validation.require(
        f"v{version}" in state,
        f"AGENTS.md « État du dépôt » : version courante v{version} non citée",
    )


def validate_case_bank(validation: Validation, root: Path) -> None:
    """Banque de cas : modes de sources connus, fichier fourni présent, identifiants uniques."""
    path = root / "tests" / "comportement" / "cas.json"
    if not path.is_file():
        return
    try:
        cases = json.loads(read_text(path)).get("cas", [])
    except ValueError as error:
        validation.require(False, f"tests/comportement/cas.json illisible : {error}")
        return
    ids = [case.get("id") for case in cases]
    try:
        etats = json.loads(read_text(path.parent / "sources" / "etats.json")).get("sources", {})
    except (OSError, ValueError):
        etats = {}
    validation.require(len(ids) == len(set(ids)), "tests/comportement/cas.json : identifiant de cas en double")
    for case in cases:
        ident, sources = case.get("id"), case.get("sources")
        validation.require(sources in CASE_SOURCES, f"cas {ident} : mode de sources inconnu « {sources} »")
        if sources in CASE_FILE_SOURCES:
            fichier = case.get("source_fichier") or ""
            validation.require(
                bool(fichier) and (root / fichier).is_file() and (root / fichier).stat().st_size > 0,
                f"cas {ident} : fichier source absent ou vide « {fichier} »",
            )
            validation.require(
                etats.get(Path(fichier).name, {}).get("etat") in {"intacte", "extrait", "modifiee"},
                f"cas {ident} : état de la source non déclaré dans etats.json « {fichier} »",
            )


def validate(root: Path = ROOT) -> Validation:
    """Exécute tous les contrôles sur le dépôt `root`."""
    validation = Validation()
    version = validate_frontmatter(validation, root)
    validate_versions(validation, root, version)
    validate_plugin_reading(validation, root)
    validate_inventory(validation, root)
    validate_boundaries(validation, root)
    validate_links(validation, root)
    validate_structure(validation, root)
    validate_boundary_sections(validation, root)
    validate_human_review(validation, root)
    validate_exit_rule(validation, root)
    validate_exit_identifiers(validation, root)
    validate_primed_phrases(validation, root)
    validate_counter_examples(validation, root)
    validate_referrals(validation, root)
    validate_dates(validation, root)
    validate_case_bank(validation, root)
    validate_agents_state(validation, root, version)
    return validation


def main() -> int:
    """Retourne un code compatible CI."""
    validation = validate()
    if validation.errors:
        for error in validation.errors:
            print(f"[FAIL] {error}")
        print(f"[FAIL] {len(validation.errors)} erreur(s), {validation.checks} contrôles")
        return 1
    print(f"[OK] {validation.checks} contrôles statiques réussis")
    return 0


if __name__ == "__main__":
    sys.exit(main())
