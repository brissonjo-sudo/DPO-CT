"""Traces compactes et résultats d'outils juridiques à partir des flux stream-json (une session par cas)."""
import json, hashlib, sys, os, glob, re
M = os.path.abspath(sys.argv[1])  # dossier de mesure (chemin absolu : le masquage du chemin d'exécution en dépend)
os.makedirs(f'{M}/outils', exist_ok=True); os.makedirs(f'{M}/reponses', exist_ok=True)
for f in sorted(glob.glob(f'{M}/traces/C??-stream.jsonl')):
    cas = os.path.basename(f)[:3]; raw = open(f, 'rb').read()
    # Confidentialité : le dossier de profil du poste (C:\\Users\\<nom>, C:/Users/<nom>, C--Users-<nom>) est masqué
    # dans le flux lui-même, avant toute empreinte ; le flux masqué remplace le flux brut.
    masque = re.sub(r'((?:\b[A-Za-z]:|\b[A-Za-z]-)(?:\\\\|\\|/|-)*(?i:users)(?:\\\\|\\|/|-)+)[^\\/"\'\s-]+', r'\1<poste>', raw.decode()).encode()
    if masque != raw: open(f, 'wb').write(masque); raw = masque
    init = res = None; calls = {}; order = []; text = None
    run = f'{M}/runs/{cas}/'
    # Masque le chemin d'exécution, y compris un chemin Windows (barres obliques inverses, échappées ou non).
    # Masque les chemins de session (dossier de projet de Claude Code, dossier temporaire de session) que l'outil
    # peut renvoyer dans son résultat (fichier binaire enregistré, sortie persistée) : ils ne vont pas dans les fichiers versés.
    session = lambda s: re.sub(r'(?:/root/\.claude|/tmp/claude-\d+)/[^\s\]\)"\']*', '<chemin de session>', s)
    clean = lambda s, cas=cas: re.sub(r'[A-Za-z]?:?[^\s"\']*?runs(?:\\\\|\\|/)+' + cas + r'(?:\\\\|\\|/)+', './', s.replace(run, './').replace(run.rstrip('/') + '"', '."'))
    for l in raw.decode().splitlines():
        e = json.loads(l)
        if e.get('type') == 'system' and e.get('subtype') == 'init':
            init = {k: e.get(k) for k in ('tools', 'mcp_servers', 'model', 'claude_code_version', 'permissionMode')}
            # Révision 69 : plugins chargés, hors plugins intégrés, sans leur chemin.
            init['plugins'] = [f"{x.get('name')} {x.get('version', '')}".strip() for x in e.get('plugins') or [] if x.get('path') != 'builtin']
        elif e.get('type') == 'assistant':
            for c in e['message']['content']:
                if c.get('type') == 'tool_use':
                    calls[c['id']] = {'outil': c['name'], 'entree': json.loads(clean(json.dumps(c['input'], ensure_ascii=False)))}
                    order.append(c['id'])
        elif e.get('type') == 'user' and isinstance(e['message'].get('content'), list):
            for c in e['message']['content']:
                if c.get('type') == 'tool_result' and c['tool_use_id'] in calls:
                    r = c['content'] if isinstance(c['content'], str) else ''.join(x.get('text', '') for x in c['content'] if isinstance(x, dict))
                    calls[c['tool_use_id']].update(erreur=bool(c.get('is_error')), longueur=len(r), sha256=hashlib.sha256(r.encode()).hexdigest(), _r=r)
        elif e.get('type') == 'result':
            res = {k: e.get(k) for k in ('subtype', 'is_error', 'num_turns')}; text = e.get('result')
    seq = [calls[i] for i in order]
    # Révision 5 : une lecture du texte fourni dans ./sources/ (cas à source partielle) compte comme outil juridique.
    legal = [c for c in seq if c['outil'] not in ('Read', 'Glob', 'Grep') or (c['outil'] == 'Read' and re.search(r'[\\/]sources[\\/]', str(c['entree'].get('file_path', ''))))]
    if legal:
        with open(f'{M}/outils/{cas}-outils.md', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(f'# Résultats des outils juridiques — {cas}\n')
            for n, c in enumerate(legal, 1):
                fh.write(f"\n## Appel {n} — {c['outil']}\nEntrée : {json.dumps(c['entree'], ensure_ascii=False)}\n\n{session(c.get('_r', '(pas de résultat)'))}\n")
    for c in seq: c.pop('_r', None)
    if text is not None: open(f'{M}/reponses/{cas}.md', 'w', encoding='utf-8', newline='\n').write(session(text))
    json.dump({'cas': cas, 'execution': 'session claude -p neuve, hors dépôt, sans persistance',
               'initialisation': init, 'appels': seq, 'resultat': res,
               'flux_stream_json_sha256': hashlib.sha256(raw).hexdigest()},
              open(f'{M}/traces/{cas}.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    print(cas, init and init['tools'], init and init['mcp_servers'], res and res['subtype'],
          [(c['outil'], c['entree'].get('url') or c['entree'].get('file_path','')[-40:], c.get('erreur')) for c in legal])
