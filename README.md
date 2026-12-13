# Trajets : page web pour l'écran de la Tesla

Une page à ouvrir dans le navigateur de la voiture. À l'écran :

- **le nom de la rue** où tu roules, avec le numéro de route et la commune ;
- **une ligne radar** juste en dessous : « Radar dans 450 m », « Zone de radar dans 300 m » puis « Zone restante 1,2 km », ou pour un **radar de tronçon** « Tronçon : reste 2,5 km » avec ta vitesse moyenne ;
- au démarrage et à chaque changement de pays, le mode utilisé (zones de danger ou position exacte) s'affiche quelques secondes.

Tout le reste est dans les **réglages** (roue dentée) : vue 3D facultative, mode radar, son, base radars, trajets enregistrés.

Les radars fixes et les radars de tronçon sont enregistrés dans le dossier `radars/`, un fichier par pays, à côté de la page.
Une mise à jour automatique les rafraîchit chaque lundi. Tu peux aussi la lancer avec le bouton **Mettre à jour** de la page.

## Contenu du dossier

| Fichier | Rôle |
|---|---|
| `index.html` | la page elle-même |
| `radars/` | un fichier de radars par pays, plus `index.json` qui les liste |
| `scripts/update_radars.py` | le programme qui télécharge les radars |
| `.github/workflows/radars.yml` | la tâche GitHub qui lance ce programme et enregistre les fichiers |

## Installation pas à pas

### 1. Créer le dépôt

1. Connecte-toi sur [github.com](https://github.com). Crée un compte si besoin, c'est gratuit.
2. En haut à droite, clique sur **+** puis sur **New repository**.
3. Nom : `TeslaWebApp` (déjà créé chez toi : `mikl10/TeslaWebApp`). Choisis **Public**, car GitHub Pages n'est gratuit que pour les dépôts publics. Clique sur **Create repository**.

### 2. Envoyer les fichiers

1. Sur la page du dépôt, clique sur **uploading an existing file** (ou **Add file**, puis **Upload files**).
2. Glisse **tout le contenu** du dossier : `index.html`, `README.md`, et les dossiers `radars`, `scripts` et `.github`.
   - Le dossier `.github` est caché sur Mac et sur Windows. Sur Mac, appuie sur **Cmd + Maj + .** pour le voir. Sur Windows, va dans **Affichage**, puis **Éléments masqués**.
3. Clique sur **Commit changes**.

### 3. Publier la page

1. Dans le dépôt, va dans **Settings**, puis **Pages**.
2. Dans **Source**, choisis **Deploy from a branch**. Dans **Branch**, choisis **main** et **/ (root)**, puis clique sur **Save**.
3. Une ou deux minutes plus tard, l'adresse de ta page s'affiche : `https://mikl10.github.io/TeslaWebApp/`.

### 4. Télécharger les radars une première fois

1. Ouvre l'onglet **Actions** du dépôt. Si GitHub le demande, clique sur le bouton pour activer les workflows.
2. À gauche, clique sur **Mise à jour des radars**, puis sur **Run workflow**, puis de nouveau sur **Run workflow**.
3. Attends que la pastille devienne verte, en général 5 à 15 minutes. Le dossier `radars/` contient alors un fichier par pays.

Si la tâche échoue avec une erreur de permission, va dans **Settings**, puis **Actions**, puis **General**. Dans **Workflow permissions**, choisis **Read and write permissions** et clique sur **Save**. Relance ensuite la tâche.

### 5. Dans la Tesla

1. Ouvre le navigateur de la voiture et tape l'adresse de ta page.
2. Ajoute-la aux favoris.
3. Si le navigateur demande l'accès à la position, accepte. La ligne « Précision… » de la page indique si le GPS répond bien.

## Le bouton « Mettre à jour » (facultatif)

Sans réglage, le bouton ouvre la page GitHub où tu cliques sur **Run workflow**.

Pour lancer la mise à jour directement depuis la voiture, il faut un **jeton GitHub** limité à ce dépôt :

1. Sur GitHub, clique sur ta photo en haut à droite, puis sur **Settings**. Tout en bas, ouvre **Developer settings**, puis **Personal access tokens** et **Fine-grained tokens**. Clique sur **Generate new token**.
2. Donne-lui un nom, par exemple `Tesla radars`, et une durée, par exemple 1 an.
3. Dans **Repository access**, choisis **Only select repositories**, puis `TeslaWebApp`.
4. Dans **Permissions**, puis **Repository permissions**, règle **Actions** sur **Read and write**. Ne touche à rien d'autre.
5. Clique sur **Generate token** et copie le jeton.
6. Dans la page, appuie sur **Réglages**, colle le jeton, vérifie le nom du dépôt, puis appuie sur **Enregistrer**.

Le jeton reste dans le navigateur de la voiture. Avec lui, on ne peut que lancer les tâches de ce dépôt. Si tu le perds ou s'il expire, supprime-le sur GitHub et crée-en un autre.

Après un appui sur **Mettre à jour**, les nouveaux fichiers arrivent en 5 à 15 minutes, et la page les recharge toute seule.

## Les pays et la loi

| Pays | Position exacte | Zones de danger |
|---|---|---|
| Belgique, Espagne, Luxembourg | oui | oui |
| Italie, Portugal, Andorre, Monaco | oui (loi pas claire, à tes risques) | oui |
| France | non : la page passe toute seule en zones | oui |
| Allemagne, Suisse | non : alertes coupées et aucun fichier téléchargé | non |

Les radars viennent d'OpenStreetMap (© contributeurs OpenStreetMap, licence ODbL). Ce sont des radars fixes saisis par des bénévoles : la liste peut être incomplète, et les radars mobiles n'y sont pas. C'est une aide, pas une garantie.

## Limites connues

- Le GPS du navigateur Tesla dépend de la version du logiciel de la voiture. Vérifie qu'il répond avant de compter dessus.
- La page doit rester ouverte pendant le trajet.
- Les routes de la vue 3D sont chargées depuis OpenStreetMap au fil du trajet, il faut donc une connexion.
