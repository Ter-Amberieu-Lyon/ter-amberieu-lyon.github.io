# Prochains trains

Page statique qui affiche les prochains trains directs entre deux gares, dans les deux sens, avec les retards, les suppressions et les voies. Par défaut : Ambérieu-en-Bugey et Lyon Part-Dieu.

## Changer de gares

Tout se règle dans `config.json`, sans toucher au code :

```json
{
  "depart": { "nom": "Ambérieu-en-Bugey", "uic": "87743716" },
  "arrivee": { "nom": "Lyon Part-Dieu", "uic": "87723197" },
  "heure_bascule": "12:00"
}
```

- `nom` : libellé affiché dans l'en-tête et dans les arrêts, à votre convenance.
- `uic` : code de la gare, 8 chiffres entre guillemets.
- `heure_bascule` : heure de Paris. Avant, la page s'ouvre sur le sens départ → arrivée ; à partir de cette heure, sur le sens inverse. `"24:00"` garde toujours le premier sens.

Une fois le fichier publié, GitHub Pages peut mettre quelques minutes à servir la nouvelle version.

## Trouver un code UIC

1. Ouvrez `assets/gares.json` et cherchez le nom de la gare (Ctrl+F, ou Cmd+F sur Mac). Le code est au début de la ligne : `"87743716":"Ambérieu-en-Bugey"`.
2. Vérifiez-le en ouvrant `https://api.trainnomade.fr/gare/CODE.json` (avec votre code à la place de `CODE`) : le champ `noms` doit contenir la gare et `passages` ses prochains trains.

Certaines gares ont plusieurs codes. Indiquez-les alors sous forme de liste, avec 4 codes au maximum pour les deux gares réunies :

```json
"depart": { "nom": "Paris Gare de Lyon", "uic": ["87686006", "87686030"] }
```

## À savoir

- Seuls les trains **directs** et **suivis en temps réel** sont affichés. La SNCF ne publie souvent un train que peu avant son départ (environ une heure avant son départ de la gare d'origine, d'après un relevé du 19 décembre 2026) : la liste peut donc être courte, et ne remplace pas la fiche horaire.
- La page lit d'abord les passages des 3 prochaines heures. Elle lit aussi `sncf.json` (environ 200 ko), qui contient les arrêts de tous les trains suivis : à l'ouverture, quand un nouveau train apparaît, et toutes les 2 minutes tant qu'une tuile est dépliée. Il sert aussi de secours pour les longs trajets comme Paris – Marseille.
- Les données sont relues chaque minute, seulement quand la page est visible.
- Un sens choisi à la main est conservé jusqu'à la réouverture de la page.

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
| `config.json` | gares et heure de bascule |
| `assets/gares.json` | noms des gares par code UIC, pour les arrêts intermédiaires. Si un nom manque, la page affiche le code : ajoutez une ligne au fichier |
| `assets/chargement.gif` | animation du premier chargement |
| `assets/apple-touch-icon.png`, `assets/favicon.png` | icône de l'écran d'accueil et icône d'onglet |
| `lancer.sh` | essai en local, inutile à GitHub Pages |

## Données

Données SNCF (ODbL), via [Train Nomade](https://trainnomade.fr/api/). `assets/gares.json` provient des jeux ouverts « Gares de voyageurs » et « Horaires SNCF » (GTFS) de la SNCF, sous licence ODbL, relevés le 19 décembre 2026.
