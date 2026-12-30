# Trajets et radars pour l'écran de la Tesla : guide de reprise

Entrée pour tout assistant (Claude, Grok, Codex, Gemini…) ou toute personne qui reprend le projet. L'installation et l'usage sont dans `README.md`.

## Règles de travail
- Répondre en **français**, court et concret. La personne qui demande n'est pas développeuse : donner les étapes exactes, dire ce qui a été testé et ce qui ne l'a pas été.
- **Montrer avant de modifier** quand le changement est visuel ou important, puis attendre l'accord.
- **Dépôt public** : aucune donnée personnelle ou d'entreprise, aucun nom de client, mot de passe, jeton ou adresse.
- `main` est publiée par GitHub Pages : ce qui est poussé est en ligne quelques minutes après. Lancer le test avant.

## Comment c'est fait
- `index.html` contient toute la page, sans étape de construction. Des commentaires `// --- …` séparent les parties : réglages, son, zones de danger, vue 3D, enregistrement, position, radars à venir, météo, simulation, mise à jour des radars.
- `radars/` : un fichier par pays, écrit par `scripts/update_radars.py` (Python standard) que lance `.github/workflows/radars.yml` chaque lundi. **Ne pas modifier ces fichiers à la main.** Toujours récupérer `main` avant de pousser, la tâche y ajoute ses propres versions.
- Services utilisés : OpenStreetMap (Overpass, Nominatim, OpenFreeMap), Open-Meteo, three.js. Aucune clé.
- Le jeton GitHub du bouton « Mettre à jour » reste dans le navigateur de la voiture : jamais dans le code.

## À ne pas casser
- **La loi par pays** : Allemagne et Suisse, aucune alerte ni aucun fichier (`BANNED`, et exclus du script) ; France, seulement des zones, jamais la position exacte (`EXACT_OK`). Le tableau complet est dans le README.
- Le navigateur de la voiture est lent et son GPS imprécis : garder l'affichage simple, et le secours quand la 3D n'est pas disponible.

## Tester
`node tests/verifier.js` (Node et Playwright). Il ouvre la page sans erreur et contrôle les règles par pays. Il ne remplace pas un essai dans la voiture. La simulation de trajet est dans la page.

`TeslaWebApp` n'a rien à voir avec l'app Tesla du dépôt privé `pea-cto`.
