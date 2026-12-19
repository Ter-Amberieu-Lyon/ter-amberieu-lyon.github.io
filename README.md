# Prochains trains

Page statique qui affiche les prochains trains directs entre deux gares, dans les deux sens, avec les retards, les suppressions et les voies. Par défaut : Ambérieu-en-Bugey et Lyon Part-Dieu.

## Changer de ligne

Touchez « Changer de ligne », en haut à droite, choisissez le départ puis l'arrivée, et enregistrez. Les gares apparaissent à partir de 3 lettres tapées. Rien ne change tant que la ligne n'est pas enregistrée. Sur l'écran principal, toucher les gares ou le rond bleu inverse le sens.

- **Arrivée** : la liste se limite aux gares reliées au départ par un train direct. Si votre recherche n'y trouve rien, les autres gares sont proposées, signalées comme sans train direct connu.
- **Mes lignes** : le départ est au-dessus, l'arrivée en dessous. Touchez les noms pour afficher les trajets. À gauche, la poubelle supprime la ligne ; à droite, les deux flèches inversent son sens. Toutes les lignes peuvent être supprimées, y compris celle par défaut, sauf s'il n'en reste qu'une.
- **Sens** : la page s'ouvre toujours dans le sens enregistré, celui affiché dans « Mes lignes ». Une ligne n'est enregistrée qu'une fois, dans le dernier sens choisi.

Les lignes sont enregistrées dans le navigateur : elles ne valent que pour cet appareil. Sur iPhone, Safari et l'icône de l'écran d'accueil ont chacun les leurs.

## Changer la ligne par défaut

La ligne affichée quand rien n'est enregistré dans le navigateur se règle dans `config.json` :

```json
{
  "depart": { "nom": "Ambérieu-en-Bugey", "uic": "87743716" },
  "arrivee": { "nom": "Lyon Part-Dieu", "uic": "87723197" }
}
```

- `nom` : libellé affiché dans l'en-tête et dans les arrêts, à votre convenance.
- `uic` : code de la gare, 8 chiffres entre guillemets.

Une fois le fichier publié, GitHub Pages peut mettre quelques minutes à servir la nouvelle version. La page vérifie à l'ouverture, et à chaque retour dessus, si une version plus récente de `index.html` est en ligne, et se recharge alors d'elle-même.

## Mettre à jour les liaisons

`assets/lignes.json` a été généré le 19 décembre 2026, d'après des horaires SNCF allant jusqu'au 31 mai 2027. Pour le refaire, par exemple à un changement d'horaires :

```sh
./maj-lignes.py
```

Les Transilien ne figurent pas dans ces horaires : le script les prend parmi les trains suivis le jour même. Lancez-le plutôt en fin de journée, en semaine.

## Trouver un code UIC

1. Ouvrez `assets/gares.json` et cherchez le nom de la gare (Ctrl+F, ou Cmd+F sur Mac). Le code est au début de la ligne : `"87743716":"Ambérieu-en-Bugey"`.
2. Vérifiez-le en ouvrant `https://api.trainnomade.fr/gare/CODE.json` (avec votre code à la place de `CODE`) : le champ `noms` doit contenir la gare et `passages` ses prochains trains.

Certaines gares ont plusieurs codes. Indiquez-les alors sous forme de liste, avec 4 codes au maximum par gare :

```json
"depart": { "nom": "Paris Gare de Lyon", "uic": ["87686006", "87686030"] }
```

## À savoir

- Seuls les trains **directs** et **suivis en temps réel** sont affichés. La SNCF ne publie souvent un train que peu avant son départ (environ une heure avant son départ de la gare d'origine, d'après un relevé du 19 décembre 2026) : la liste peut donc être courte, et ne remplace pas la fiche horaire.
- La page lit d'abord les passages des 3 prochaines heures. Elle lit aussi `sncf.json` (environ 200 ko), qui contient les arrêts de tous les trains suivis : à l'ouverture, quand un nouveau train apparaît, et toutes les 2 minutes tant qu'une tuile est dépliée. Il sert aussi de secours pour les longs trajets comme Paris – Marseille.
- Une liaison proposée existe dans les horaires, mais pas forcément aujourd'hui : la page peut n'annoncer aucun train.
- Les stations de RER exploitées par la RATP et une partie des gares suisses manquent à la liste.
- Les données sont relues chaque minute, seulement quand la page est visible.
- Un sens inversé depuis l'écran principal est conservé jusqu'à la réouverture de la page.

## Ajouter à l'écran d'accueil (iPhone)

Dans Safari, ouvrez la page, touchez Partager, puis « Sur l'écran d'accueil ». Si l'option « Ouvrir comme app web » est proposée, laissez-la activée. Après un changement d'icône, supprimez l'ancien raccourci et ajoutez-le de nouveau.

## Moteurs de recherche

La balise `robots` de `index.html` demande de ne pas indexer la page. N'ajoutez pas de `robots.txt` qui la bloquerait : les moteurs ne pourraient plus lire cette consigne.

## Essayer en local

Dans le dossier du site (Python 3 est nécessaire) :

```sh
./lancer.sh
```

Le site s'ouvre dans le navigateur ; Ctrl+C l'arrête. Pour l'essayer aussi sur un téléphone connecté au même Wi-Fi, lancez `./lancer.sh --wifi` et ouvrez l'adresse affichée.

Ouvrir `index.html` par double-clic ne suffit pas : le navigateur refuse alors de lire `config.json`. Sur GitHub Pages, rien de tout cela n'est nécessaire.

## Fichiers

| Fichier | Rôle |
|---|---|
| `index.html` | la page (HTML, CSS, JavaScript) |
| `config.json` | ligne par défaut |
| `assets/gares.json` | noms des gares par code UIC, pour le choix des gares et les arrêts intermédiaires. Si un nom manque, la page affiche le code : ajoutez une ligne au fichier |
| `assets/lignes.json` | gares reliées par un train direct, pour limiter le choix de l'arrivée. Sans ce fichier, toutes les gares sont proposées |
| `assets/chargement.gif` | animation du premier chargement |
| `assets/apple-touch-icon.png`, `assets/favicon.png` | icône de l'écran d'accueil et icône d'onglet |
| `lancer.sh` | essai en local, inutile à GitHub Pages |
| `maj-lignes.py` | régénère `assets/lignes.json`, inutile à GitHub Pages |
| `CLAUDE.md` | consignes pour modifier le projet avec Claude Code, inutile à GitHub Pages |

## Données

Données SNCF (ODbL), via [Train Nomade](https://trainnomade.fr/api/). `assets/gares.json` provient des jeux ouverts « Gares de voyageurs » et « Horaires SNCF » (GTFS) de la SNCF, sous licence ODbL, relevés le 19 décembre 2026 ; `assets/lignes.json`, des mêmes horaires et de Train Nomade.
