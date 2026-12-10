# PREZ HTML

Dernière modification par **corridor** le 27 octobre 2026 à 01:29

# La Présentation HTML

La présentation HTML permet de rédiger la description d'un torrent en **HTML brut**, au lieu du BBCode standard ou de la présentation générée automatiquement. Elle offre un contrôle total sur la mise en page : colonnes, grilles, dégradés, badges, tableaux stylés, sections repliables, sommaire cliquable, liens externes, éléments inclinés ou superposés... tout ce qu'un éditeur BBCode ne permet pas.  

![](https://i.imgur.com/RnFSuuz.png)

  

## Qui peut l'utiliser ?

- **Team Interne** : tous les membres, quel que soit le grade
- **Team Résidente** : grades G0 et G3
- **Modérateurs** et au-dessus

Un accès nouvellement accordé peut mettre jusqu'à 30 minutes à apparaître.

## Comment y accéder ?

Sur la page d'upload, dans le bloc **Description**, trois onglets sont disponibles :

1.  **Standard (BBCode)** — l'éditeur BBCode classique
2.  **HTML brut** — l'éditeur HTML (visible uniquement si vous avez l'accès)
3.  **Généré automatiquement** — la présentation auto depuis TMDB / NFO

Cliquez sur l'onglet **HTML brut**, collez votre code HTML, puis cliquez sur **Aperçu**. L'aperçu passe par le même nettoyage que la publication : **ce que vous voyez est exactement ce qui sera conservé**. Si un style disparaît dans l'aperçu, c'est qu'il est refusé (voir plus bas).

La présentation est affichée dans un cadre isolé : le style du site ne s'y applique pas, et le vôtre n'en sort pas. Taille maximale : 500 000 caractères.

## Ce qui est autorisé

### Balises

|  |  |
|----|----|
| Usage | Balises |
| Blocs | div, p, section, article, header, footer, main, aside, nav, figure, figcaption, blockquote, pre, hr, br |
| Titres | h1 à h6 |
| Texte | span, strong, b, em, i, u, s, del, ins, mark, small, sub, sup, abbr, cite, q, kbd, samp, var, code, time |
| Listes | ul, ol, li, dl, dt, dd |
| Tableaux | table, thead, tbody, tfoot, tr, th, td, caption, colgroup, col |
| Images | img, picture, source |
| Liens | a |
| Repliables | details, summary |

Toute autre balise est supprimée.

### Attributs

- Partout : **style**, **id**, alt, title, lang, dir, hidden
- Liens : href
- Images : src, srcset, width, height, loading, decoding ; source : type, media
- Tableaux : border, cellpadding, cellspacing, colspan, rowspan, scope, align, valign, span
- Listes : type, start, reversed, value ; details : open ; time : datetime

### Liens externes

Les liens **https://**, **http://** et **mailto:** sont cliquables et s'ouvrent dans un nouvel onglet. Un site de confiance (TMDB, IMDb, Wikipédia, AlloCiné, Discogs, Steam...) s'ouvre directement ; tout autre site passe par l'avertissement de lien externe, comme dans une description standard.

Pour pointer vers une page de C411, écrivez l'adresse complète : **https://c411.org/...**. Une adresse relative (**/torrents/...**) est supprimée.

### Ancres internes (sommaire)

Donnez un **id** à une section et pointez dessus avec **href="#..."** :

```
Spécifications
...
...
```

- Un id : lettres, chiffres, tiret et underscore, 64 caractères maximum
- Le clic fait défiler la page jusqu'à la section, sous l'en-tête du site
- Une ancre qui vise l'intérieur d'un **details** fermé l'ouvre automatiquement (pratique pour un lien « voir le NFO »)

### Mise en page

- Flexbox et grilles : display, flex-\*, grid-\*, gap, align-\*, justify-\*
- Boîtes : width, height (et min/max), padding, margin, border (et ses côtés), border-radius, box-shadow, overflow, box-sizing
- Texte : color, font-size, font-weight, font-family, font-style, line-height, letter-spacing, text-align, text-transform, text-decoration, white-space, word-break, font-variant-numeric...
- Fonds : background-color, et **background** avec un dégradé (linear-, radial-, conic-gradient)
- Couleurs : hex, rgb(), hsl(), oklch(), color-mix()... ; calculs : calc(), min(), max(), clamp(), var()
- Superposition : **position: relative** et **position: absolute**, top/right/bottom/left, z-index
- Divers : opacity, cursor, visibility, list-style-type, columns, transition

### Transformations 2D

transform avec translate, scale, rotate, skew et matrix, ainsi que les propriétés translate, scale, rotate et transform-origin. Idéal pour un ruban en coin, une affiche inclinée ou un badge posé de travers :

```
REMUX
...
```

Limites : agrandissement 100× maximum, déplacement 10 000 px maximum, angle 3 600° maximum, skew jamais à moins de 5° de 90°. Unités : px, em, rem, ch, ex ou % (pas de vw, vh, vmin, vmax).

## Variables CSS du thème

Le site injecte ces variables, qui suivent le thème clair ou sombre de chaque membre. Utilisez-les pour que votre présentation reste lisible dans les deux thèmes. Donnez une valeur de secours pour que le fichier s'affiche aussi hors du site : **color: var(--c411-text-primary, \#f0fdf4)**.

|                       |                           |          |          |
|-----------------------|---------------------------|----------|----------|
| Variable              | Rôle                      | Sombre   | Clair    |
| --c411-bg-card        | Fond de la présentation   | \#0f172a | \#eeebe4 |
| --c411-bg-primary     | Fond le plus profond      | \#030d0a | \#d6d1c3 |
| --c411-bg-secondary   | Fond de panneau           | \#071a14 | \#e9e6dd |
| --c411-bg-tertiary    | Fond atténué              | \#0d2a22 | \#dfdacd |
| --c411-text-primary   | Texte principal           | \#f0fdf4 | \#0f172b |
| --c411-text-secondary | Texte secondaire          | \#bbf7d0 | \#314158 |
| --c411-text-muted     | Texte discret             | \#86efac | \#45556c |
| --c411-border         | Bordures                  | \#134e3a | \#d5d1c5 |
| --c411-accent         | Accent violet             | \#a855f7 | \#a855f7 |
| --c411-accent-start   | Début du dégradé d'accent | \#8b5cf6 | \#8b5cf6 |
| --c411-accent-end     | Fin du dégradé d'accent   | \#d946ef | \#d946ef |
| --c411-success        | Vert                      | \#34d399 | \#34d399 |
| --c411-warning        | Jaune                     | \#fbbf24 | \#fbbf24 |
| --c411-error          | Rouge                     | \#f87171 | \#f87171 |
| --c411-info           | Bleu                      | \#60a5fa | \#60a5fa |

**Attention :** sur un bloc dont vous fixez vous-même le fond sombre (un bandeau d'en-tête par exemple), fixez aussi la couleur du texte. Avec --c411-text-primary, le texte devient sombre en thème clair et disparaît sur votre fond.

## Ce qui est interdit

Le HTML est **nettoyé automatiquement** par le serveur. Ce qui est refusé est supprimé en silence : vérifiez toujours l'aperçu.

### Balises et attributs supprimés

- script, style, link, meta, base, iframe, object, embed, svg, math, canvas, video, audio
- Formulaires : form, input, button, select, textarea ; ainsi que dialog, template, noscript, marquee, map, area
- Attributs : **class**, data-\*, tous les événements (onclick, onload, onerror...), contenteditable, autofocus, ping

Tout le style s'écrit donc **dans l'attribut style** de chaque élément : pas de bloc style, pas de classes.

### Liens et images

- Liens javascript:, data: et adresses relatives : le lien est retiré, le texte reste
- Liens vers une adresse /api/ du site : ignorés au clic
- Images hors des hébergeurs autorisés (TMDB, imgbox, pixhost, zupimages, noelshack, casimages, imgur...) : remplacées par un lien texte vers l'image

### CSS refusé

- **url()**, partout : donc aucune image de fond, seulement des couleurs et des dégradés
- position: fixed et position: sticky
- filter, backdrop-filter, clip-path, mask, mix-blend-mode, pointer-events, appearance
- animation et @keyframes, will-change, content
- Transformations 3D : rotateX/Y/Z, translateZ, perspective, \*3d()
- Unités d'écran dans les transformations : vw, vh, vmin, vmax
- Fonctions hors liste : image-set(), attr(), env()... (seules les couleurs, calculs, dégradés, var(), repeat(), minmax(), fit-content(), cubic-bezier() et steps() passent)
- Antislash et commentaires CSS (**\\**, **/\***), même entre guillemets
- Parenthèses ou crochets non refermés, accolades : toute la déclaration saute

### Pièges fréquents

Ces propriétés courantes ne sont pas prises en charge et sont supprimées :

|  |  |
|----|----|
| Refusé | À utiliser à la place |
| list-style: none | list-style-type: none |
| font: 700 12px sans-serif | font-weight, font-size, font-family séparément |
| background-image, background-size, background-position | background: linear-gradient(...) |
| border-top-left-radius (et les autres coins) | border-radius: 12px 0 0 0 |
| inset: 0 | top, right, bottom, left |
| place-items, place-content | align-items + justify-items |
| text-shadow, aspect-ratio, object-fit, line-clamp, accent-color, text-underline-offset | non disponibles |
| -webkit-transform, -moz-transform | transform, sans préfixe |

## Exemple complet

Un exemple de présentation HTML est disponible ici [https://pastebin.com/1hNBPWq6](https://pastebin.com/1hNBPWq6). Il illustre un cas réel (Blade Runner 2049 en UHD Remux) et passe le nettoyage sans perdre un seul style :

- En-tête avec dégradé, badges, score TMDB et ruban « REMUX » en coin (position absolue + rotation)
- Boutons de liens externes vers TMDB, IMDb et Wikipédia
- Sommaire cliquable vers chaque section
- Affiche inclinée avec une pastille « 4K UHD » superposée
- Grille de spécifications techniques
- Tableau du contenu du torrent
- Captures d'écran dans un bloc repliable
- Notes de l'uploader, avec un lien qui ouvre le NFO replié
- Lien « Retour en haut »

Le fichier commence par un commentaire qui reprend les variables CSS et les pièges les plus fréquents.

[Guide de l'Uploader](upload-rules.md)
