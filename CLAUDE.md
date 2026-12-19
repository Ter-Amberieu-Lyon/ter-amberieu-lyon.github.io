# Prochains trains

Page statique (GitHub Pages) des prochains trains directs entre deux gares. Usage, configuration et rôle des fichiers : voir `README.md`, à tenir à jour à chaque changement visible.

## Conventions

- Tout est en français : interface, noms de variables et de fonctions, commentaires, README.
- Pas de dépendance ni d'étape de build : HTML, CSS et JavaScript tiennent dans `index.html`. Les scripts Python n'utilisent que la bibliothèque standard.
- Pensé d'abord pour l'iPhone, y compris ouvert depuis l'écran d'accueil : zones tactiles de 44 px, `env(safe-area-inset-*)`, champs de saisie à 16 px (sinon Safari zoome).
- Tout texte venant de l'API, des fichiers JSON ou du stockage passe par `txt()` avant `innerHTML`.

## Essayer

`./lancer.sh` (la page ne marche pas en `file://`). Il n'y a pas de tests dans le dépôt : vérifier dans un navigateur, par exemple avec Playwright et Chromium en 390 × 780, avec l'API réelle.

## API Train Nomade

Documentation : https://trainnomade.fr/api/

- `gare/{uic}.json` accepte 4 codes au plus et répond 404 au-delà : `chargerGare()` fait alors une requête par gare.
- `sncf.json` (environ 200 ko) n'est lu que si nécessaire : voir `completer()`.
- Les heures sont des secondes depuis minuit, heure de Paris, et peuvent dépasser 86 400.

## Pièges

- **Une gare peut avoir plusieurs codes UIC** : comparer avec `memeGare()`, jamais par le nom. `memeLigne()` ignore le sens, `memeSens()` en tient compte.
- **Changement de ligne pendant un chargement** : `activerLigne()` abandonne le chargement en cours. Dans `executer()`, tester `depasse()` après chaque `await` avant de modifier l'état.
- **`gare` vaut `null` tant que `accueil` est vrai** : `afficher()` s'arrête alors avant la liste.
- **Sens** : `"aller"` est le sens enregistré, `"retour"` l'inverse, non mémorisé. Le changement automatique à midi a été retiré volontairement.
- **Stockage du navigateur** (`trains.ligne` : ligne affichée si elle diffère de `config.json` ; `trains.mes-lignes` : lignes enregistrées, absente s'il n'y a que celle par défaut) : il peut être vide, bloqué ou corrompu. Passer par `memoire` et valider avec `ligneValide()`.
- **Mise à jour** : `verifierVersion()` compare `document.lastModified` à l'en-tête `Last-Modified` du serveur, car l'icône de l'écran d'accueil garde longtemps l'ancienne page.
- **`assets/lignes.json` est généré** par `maj-lignes.py` : ne pas le modifier à la main. Il est incomplet pour les Transilien, d'où le repli « Aucun train direct connu » dans `proposer()`.
- **Liste des gares** : environ 3 800 noms. Elle s'affiche par lots de 100, car tout afficher d'un coup prenait 700 ms.

## Choix de l'utilisateur à conserver

- La recherche de gare n'affiche rien avant 3 lettres, sauf pour les gares au nom plus court (Eu, Ay…).
- Après le choix du départ, ne pas ouvrir l'arrivée automatiquement.
- Chaque ligne de « Mes lignes » montre, de gauche à droite : poubelle, noms, inverser. Toucher les noms affiche les trajets : pas de bouton « voir », qui ferait doublon. Départ et arrivée sont l'un sous l'autre, sans « → » dans le texte : elle se retrouvait en début de ligne.
- Écran principal en deux parties : « Ma ligne » (gares, inversion, « Changer de ligne »), fixe comme un en-tête, puis « Prochains trains » (heure de vérification, rechargement, liste), qui défile.
- « Changer de ligne » est à droite du titre « Ma ligne », en taille normale sur une seule ligne : dans la carte, il devenait trop petit sur iPhone. Le rond bleu est tout à droite de la carte. « Ma ligne » s'aligne sur la carte, y compris sur grand écran.
- « Changer de ligne », « Voir les horaires » et « Retour » sont des pastilles (`.pastille`). Titres (`.titre`) et pastilles ont le même style sur toutes les pages.
- Pas de contour sur un bouton après un appui ou un clic : il n'apparaît qu'au clavier (classe `clavier`).
- La ligne par défaut peut être supprimée comme les autres ; la dernière ligne restante ne peut pas l'être.
- Couleurs au survol sur tous les boutons et champs, dans `@media (hover:hover)` seulement.
- Pas de bouton d'inversion entre Départ et Arrivée.
