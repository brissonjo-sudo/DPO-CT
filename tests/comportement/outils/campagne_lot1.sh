#!/usr/bin/env bash
# Lot 1 rejoué une seule fois (grille, règles 294 et 313 à 318) : 29 sessions, skill seul, puis deux correcteurs.
# Usage : campagne_lot1.sh <étape> <dossier de travail absolu, hors du dépôt, sans numéro de version> <dépôt> <SHA complet, fusionné dans main>
#   prevol   : manifeste et références figées, sans appel au modèle ; à verser (commit et push) avant la suite
#   sonde    : une session configurée comme un essai cherche à lire des fichiers fictifs hors de son dossier ; à verser avant la suite
#   essais   : verse la tentative, puis joue les essais 1 à 3 ; un lot refusé arrête tout, sans relance
#   traces   : extrait, scelle et copie les traces, scelle les pièces des correcteurs ; à verser avant la suite
#   notation : les correcteurs, sans outil, puis l'analyse
# La mesure s'écrit dans tests/comportement/mesure-<7 premiers caractères du SHA>-lot1.
set -u
VERSION_MESUREE=0.2.11; MODELE_MESURE=claude-sonnet-5-5
BRANCHE=claude/dpo-ct-0.2.9-cartes-ia
PORTE="C02 C07 C41 C42 C45"; TEMOINS="C21 C25 C51 C52 C53 C54 C55"
refus() { echo "REFUS : $*" >&2; exit 1; }
[ $# -eq 4 ] || refus "quatre arguments attendus"
ETAPE=$1; W=$2; REPO=$(cd "$3" && git rev-parse --show-toplevel) || refus "dépôt introuvable"; SHA=$4
# Configuration figée : aucun réglage du lanceur n'est hérité de l'environnement.
for V in SKILL_SHA PLUGIN_DIR MODELE CAS PREVOL MANIFESTE_ATTENDU; do [ -z "${!V+x}" ] || refus "$V est défini dans l'environnement"; done
if command -v cygpath >/dev/null 2>&1; then REPO=$(cygpath -u "$REPO"); W=$(cygpath -u "$W"); fi
chemin() { if command -v cygpath >/dev/null 2>&1; then cygpath -m "$1"; else printf '%s' "$1"; fi; }
[[ "$W" = /* && "$W" != *..* ]] || refus "dossier de travail absolu exigé"
case "$W/" in "$REPO"/*) refus "dossier de travail dans le dépôt";; esac
[[ "$SHA" =~ ^[0-9a-f]{40}$ ]] || refus "SHA complet exigé"
B=tests/comportement; NOM="$B/mesure-${SHA:0:7}-lot1"; MESURE="$REPO/$NOM"; N="$MESURE/notation"
export DISABLE_AUTOUPDATER=1 PYTHONUTF8=1
PY=${PYTHON:-python}
g() { git -C "$REPO" "$@"; }
g fetch -q origin || refus "dépôt distant injoignable"
g merge-base --is-ancestor "$SHA" origin/main || refus "commit absent de origin/main"
g show "$SHA:SKILL.md" | grep -qx "  version: $VERSION_MESUREE" || refus "le commit ne porte pas la version $VERSION_MESUREE"
# Une seule branche de mesure : deux tentatives concurrentes s'y heurtent au push, qui refuse la seconde avant tout appel.
AMONT=origin/$BRANCHE
[ "$(g rev-parse --abbrev-ref HEAD '@{u}' 2>/dev/null | tr '\n' ' ')" = "$BRANCHE $AMONT " ] || refus "branche de mesure exigée : $BRANCHE, suivant $AMONT"
SKILL=$(for P in SKILL.md references assets; do g rev-parse "$SHA:$P"; done | sha256sum | cut -d' ' -f1)
# Versé : suivi, sans modification locale, et identique sur la branche distante.
verse() {
  [ -z "$(g status --porcelain -- "$NOM")" ] && g diff --quiet "$AMONT" HEAD -- "$NOM" || return 1
  for F in "$@"; do g cat-file -e "$AMONT:$NOM/$F" 2>/dev/null || return 1; done
}
# Tentative déjà engagée pour ce skill, localement ou sur une branche distante, quel que soit le commit mesuré.
deja_tente() {
  grep -qsx "skill: $SKILL" "$REPO/$B"/mesure-*/tentative.txt && return 0
  for R in $(g for-each-ref --format='%(refname)' refs/remotes/origin); do
    g grep -qx "skill: $SKILL" "$R" -- "$B/mesure-*/tentative.txt" 2>/dev/null && return 0
  done; return 1
}
# Le dossier de travail est celui du prévol, reconnu par son identifiant : pas de reprise depuis un autre.
meme_travail() { [ -s "$W/operation.txt" ] && cmp -s "$W/operation.txt" "$MESURE/operation.txt"; }
outils() {
  mkdir -p "$W/outils" || exit 1
  for F in run_mesure.sh controle_mesure.py traces_stream.py sessions.py isolement.py preuves.py correcteurs.py analyse_lot1.py; do
    g show "$SHA:$B/outils/$F" > "$W/outils/$F" || refus "$F absent du commit mesuré"
  done
}
# Contrôle local des pièces avant qu'elles ne quittent le poste : profil, adresse courante, jeton.
publiable() { "$PY" "$(chemin "$W/outils/preuves.py")" publiable "$(chemin "$MESURE")" || refus "pièces à relire sur le poste : ne rien verser"; }
case "$ETAPE" in
  prevol)
    deja_tente && refus "ce skill a déjà été mesuré : une seule tentative"
    [ ! -e "$MESURE" ] || refus "mesure déjà ouverte : $NOM"
    [ ! -e "$W" ] || refus "dossier de travail déjà utilisé"
    outils
    env PREVOL=1 MODELE=$MODELE_MESURE PYTHON="$PY" bash "$W/outils/run_mesure.sh" "$SHA" "$W/prevol" "$REPO" || refus "prévol"
    for L in "commit: $SHA" "commit du skill: $SHA" "modele: $MODELE_MESURE"; do
      grep -qxF "$L" "$W/prevol/traces/manifeste.txt" || refus "manifeste : « $L » attendu"
    done
    mkdir -p "$N" && cp "$W/prevol/traces/manifeste.txt" "$MESURE/manifeste.txt" || exit 1
    g archive --format=tar "$SHA" SKILL.md references assets "$B" ":(exclude)$B/mesure-*" ":(exclude)$B/resultats-*" > "$W/references.tar" \
      && gzip -9n < "$W/references.tar" > "$N/references.tar.gz" || refus "références"
    "$PY" -c "import uuid; print(uuid.uuid4())" | tr -d '\r' > "$W/operation.txt" && cp "$W/operation.txt" "$MESURE/operation.txt" || refus "identifiant"
    echo "PREVOL ECRIT : à verser avant la sonde";;
  sonde)
    [ ! -e "$MESURE/tentative.txt" ] || refus "essais déjà engagés"
    meme_travail || refus "ce dossier de travail n'a pas fait le prévol"
    verse manifeste.txt operation.txt notation/references.tar.gz || refus "prévol non versé"
    outils
    "$PY" "$(chemin "$W/outils/isolement.py")" jouer "$(chemin "$MESURE")" "$(chemin "$W")"; CODE=$?
    publiable; [ "$CODE" -eq 0 ] || refus "isolement non conforme : aucun essai"
    echo "ISOLEMENT CONFORME : à verser avant les essais";;
  essais)
    deja_tente && refus "ce skill a déjà été mesuré : une seule tentative"
    meme_travail || refus "ce dossier de travail n'a pas fait le prévol"
    verse manifeste.txt operation.txt notation/references.tar.gz isolement-1.json isolement-1.jsonl.gz empreintes-isolement.sha256 || refus "prévol ou sonde non versés"
    outils
    "$PY" "$(chemin "$W/outils/isolement.py")" controler "$(chemin "$MESURE")" || refus "isolement non conforme : aucun essai"
    # La tentative est versée avant le premier appel : interrompue ou non, elle compte.
    { echo "commit: $SHA"; echo "skill: $SKILL"; echo "debut: $(date -u +%FT%TZ)"; } > "$MESURE/tentative.txt"
    g add -- "$NOM/tentative.txt" && g commit -q -m "test(mesure): tentative unique du lot 1 engagée" -- "$NOM/tentative.txt" && g push -q || refus "tentative non versée"
    g fetch -q origin && verse tentative.txt || refus "tentative non versée"
    for E in 1 2 3; do
      LOT="$PORTE $TEMOINS"; [ "$E" = 3 ] && LOT=$PORTE
      env CAS="$LOT" MODELE=$MODELE_MESURE PYTHON="$PY" MANIFESTE_ATTENDU="$MESURE/manifeste.txt" \
        bash "$W/outils/run_mesure.sh" "$SHA" "$W/essai-$E" "$REPO" || refus "essai $E : lot refusé, ne pas relancer"
      echo "essai $E : $(tail -1 "$W/essai-$E/statut.txt")"
    done; echo "LOT 1 JOUE";;
  traces)
    meme_travail || refus "ce dossier de travail n'a pas fait le prévol"
    verse tentative.txt || refus "tentative non versée"
    [ ! -e "$MESURE/empreintes-avant-notation.sha256" ] || refus "traces déjà scellées"
    for E in 1 2 3; do [ "$(tail -1 "$W/essai-$E/statut.txt" 2>/dev/null)" = "LOT COMPLET" ] || refus "essai $E incomplet"; done
    outils
    for E in 1 2 3; do "$PY" -I "$(chemin "$W/outils/traces_stream.py")" "$(chemin "$W/essai-$E")" || refus "extraction"; done
    ( cd "$W" && find essai-1 essai-2 essai-3 -path '*/runs/*' -prune -o -type f -print0 | LC_ALL=C sort -z | xargs -0 sha256sum ) \
      > "$W/empreintes" || refus "empreintes"
    for E in 1 2 3; do
      mkdir -p "$MESURE/essai-$E"; ( cd "$W/essai-$E" && tar --exclude=./runs -cf - . ) | tar -xf - -C "$MESURE/essai-$E" || refus "copie"
      gzip -n "$MESURE/essai-$E"/traces/*-stream.jsonl || refus "compression"
    done
    "$PY" "$(chemin "$W/outils/preuves.py")" sceller "$(chemin "$MESURE")" || refus "scellement"
    cp "$W/empreintes" "$MESURE/empreintes-avant-notation.sha256"
    publiable
    echo "TRACES ET PIECES SCELLEES : à verser avant la notation";;
  notation)
    [ ! -e "$N/sessions" ] || refus "notation déjà commencée : elle ne se refait pas"
    meme_travail || refus "ce dossier de travail n'a pas fait le prévol"
    verse tentative.txt empreintes-avant-notation.sha256 notation/empreintes-lot-correcteurs.sha256 notation/empreintes-messages.sha256 \
      || refus "traces ou sceaux non versés"
    outils
    "$PY" "$(chemin "$W/outils/correcteurs.py")" "$(chemin "$MESURE")" "$(chemin "$W/notation")"; CODE=$?
    publiable; [ "$CODE" -eq 0 ] || refus "notation arrêtée, ne pas relancer"
    "$PY" "$(chemin "$W/outils/preuves.py")" verifier "$(chemin "$MESURE")" || refus "chaîne de preuve non conforme"
    echo "NOTATION RENDUE ET VERIFIEE";;
  *) refus "étape inconnue";;
esac
