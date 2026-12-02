# Flaggle — local

Jeu de devinette de drapeaux, 100 % côté client.

> Le concept est tiré d'une idée originale de [Flaggle](https://www.flaggle.net/).
> Ce projet est une réimplémentation locale et indépendante.

## Démarrer

```bash
cd ~/Developer/perso/game/flaggle-game
python3 -m http.server 8000
```

Puis ouvrir **http://localhost:8000**

Pour arrêter : `Ctrl+C` dans le terminal.

> ⚠️ Ne pas ouvrir `index.html` en double-clic (`file://`) : le navigateur bloque
> `fetch` et la lecture des pixels du canvas. Il faut passer par le serveur ci-dessus.

### En une seule commande

```bash
cd ~/Developer/perso/game/flaggle-game && python3 -m http.server 8000
```

## Comment jouer

- Un pays est tiré au hasard à chaque partie.
- Tape un nom (autocomplétion sur les 250 drapeaux) puis **GUESS**.
- Le masque de comparaison s'affiche : **vert** = même couleur au même endroit,
  **gris** = non identique.
- Le dernier essai apparaît en haut ; la réponse se révèle tout en haut en cas
  de victoire ou après **GIVE UP**.
- **REJOUER** relance une partie.

## L'algorithme

Le résultat est un simple masque pixel par pixel sur les deux drapeaux (360 × 240) :

```text
guess[x, y] == answer[x, y]  ->  vert  #66b34d
sinon                        ->  gris  #1e1e1e
```

Aucun appel à `/run_flag_comparison`. Les images doivent être same-origin (ou en
CORS) pour que `getImageData` fonctionne — c'est le cas via le serveur local.

## Contenu

- `index.html` — le jeu
- `flags/` — les 250 drapeaux PNG
- `flags.json` — la liste code → nom
- `build-flags-json.py` — régénère `flags.json` depuis `flags/`
