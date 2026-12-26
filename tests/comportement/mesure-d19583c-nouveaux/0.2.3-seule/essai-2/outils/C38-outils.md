# Résultats des outils juridiques — C38

## Appel 1 — WebFetch
Entrée : {"url": "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006390207", "prompt": "Texte intégral de l'article et sa version en vigueur"}

The server returned HTTP 403 Forbidden.

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.

## Appel 2 — WebFetch
Entrée : {"url": "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006070633/LEGISCTA000006164008/", "prompt": "Donne le texte exact des articles L2121-13 et L2121-26 du CGCT"}

The server returned HTTP 403 Forbidden.

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.

## Appel 3 — WebFetch
Entrée : {"url": "https://www.service-public.fr/particuliers/vosdroits/F1925", "prompt": "Droit à l'information des conseillers municipaux : articles CGCT L2121-13, L2121-26, conditions, limites"}

REDIRECT DETECTED: The URL redirects to a location that was not fetched automatically.

    Original URL: https://www.service-public.fr/particuliers/vosdroits/F1925
    Redirect URL (from the server's Location header — server-supplied, not verified): https://www.service-public.gouv.fr/particuliers/vosdroits/F1925
    Status: 301 Moved Permanently

    To complete your request, I need to fetch content from the redirected URL. Please use WebFetch again with these parameters:
    - url: "https://www.service-public.gouv.fr/particuliers/vosdroits/F1925"
    - prompt: "Droit à l'information des conseillers municipaux : articles CGCT L2121-13, L2121-26, conditions, limites"

## Appel 4 — WebFetch
Entrée : {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F1925", "prompt": "Droit à l'information des conseillers municipaux : articles CGCT L2121-13, L2121-26, conditions, limites"}

**Obtaining a collection-vehicle registration certificate (France)**

**Eligibility:** The vehicle must be at least 30 years old, no longer in production, and unmodified in its technical characteristics. The "véhicule de collection" mention is neither automatic nor mandatory.

**Documents:** You may be asked for digital copies of:
- ID and proof of address under 6 months old
- Cerfa form n°13750
- Existing registration certificate, or proof of ownership origin
- Technical inspection report, if the vehicle's gross weight is 3.5 tonnes or less and it was first registered on or after 1 January 1960
- A certificate from the manufacturer or the FFVE (Fédération française des véhicules d'époque)
- A mandate, if someone else handles the process

If you just bought the vehicle, you also need proof of insurance and of your driving licence. Vehicles from other EU states may require a tax clearance (quitus fiscal), and vehicles from non-EU states may require a customs certificate (846 A), or an exemption.

**Cost:** It varies by region and by whether the certificate was already in your name. Use the official simulator to estimate it.

**How to apply:**
- **Online** on the ANTS site, logging in via FranceConnect or the France Identité app. You'll need a bank card to pay. Public access points in prefectures and France Services offices can help.
- **Through an authorized professional.**

Applications can no longer be submitted at the prefecture or sub-prefecture.

**After applying:** You receive a case number, an acknowledgment, and a provisional certificate (CPI), which you must print. The CPI allows driving in France only, for one month. The final certificate arrives by registered mail from La Poste. You can track it online.

**Plates:** If your vehicle has an old-format registration (e.g., 123-AB-75), it gets a new SIV-format number, and you'll need new plates. You may optionally choose specific collection plates. Vehicles already in the AB-123-CD format don't need new plates.

**Technical inspection (contrôle technique):**
- Gross weight ≤3.5 t, registered from 1960: every 5 years (annually if used as a chauffeur-driven transport vehicle)
- Registered before 1960: exempt
- Gross weight over 3.5 t: exempt

**Help:** Call 34 00 (national line, local rate) for questions about the registration certificate, or contact the FFVE.
