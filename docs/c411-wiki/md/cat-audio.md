# Audio

Dernière modification par **aizzn** le 23 novembre 2026 à 22:03

Difficulté : Avancé

Temps de lecture : 10 minutes

# Catégorie Audio

Les règles ci-dessous ont pour finalité de garantir une bibliothèque exploitable et cohérente, en encadrant les **formats acceptés** (lossless, lossy et formats spéciaux comme les ISO audio), les **sources autorisées** (CD, SACD, DVD-A, Blu-ray Audio, WEB légitime, vinyle), ainsi que des seuils minimaux de qualité pour les encodages compressés.Elles précisent également le traitement des **doublons**, les exigences spécifiques aux **CD-Rips** (cue/log/covers et références), et les standards de **métadonnées** indispensables à une indexation propre (tags, canaux, multicanal, multi-tracks). Enfin, une liste d’interdictions vient exclure les contenus incomplets, dégradés ou résultant de transcodages trompeurs, afin de préserver la qualité générale de la catégorie.

# I. Règles Générales

Ce chapitre fixe ce qu'on peut uploader, dans quels formats, depuis quelles sources et à quelle qualité minimale. Les chapitres suivants détaillent chaque livrable : les fichiers du torrent, la présentation, le NFO et le titre.

> Le catalogue audio de C411 vise la **qualité** et la **propreté** : des fichiers fidèles à leur source, correctement tagués, nommés de façon homogène et contrôlables rapidement. Une release qui respecte ces règles à la lettre mais trahit leur esprit (upscale, transcodage, fichiers bâclés) est refusée.

## 1. Contenu autorisé

### A. Contenu global

| Type | Définition |
|----|----|
| Album | Album d'un artiste ou d'un groupe, tel que publié. Les albums de remixes et les mixtapes entrent dans ce type. |
| EP / Mini-album | Sortie courte, plus longue qu'un single. Voir « Single, EP, mini-album : comment classer » ci-dessous. |
| Single / Maxi-single | Un titre et ses versions. Accepté seulement si la durée totale atteint **20 minutes**. Voir « Single, EP, mini-album : comment classer » ci-dessous. |
| Compilation | Sélection de titres déjà parus : Best-Of, compilation d'un artiste ou multi-artistes. Les releases VA vont dans ce type, sauf les bandes originales. |
| Live | Enregistrement public officiel (album live, concert). Si un album live contient quelques titres studio en bonus, il reste un Live. |
| Bande originale | Musique d'un film, d'une série ou d'un jeu vidéo. |
| Box-Set | Coffret commercial multi-disques (anciennement « Coffret »). Un seul format et une seule qualité pour l'ensemble. |
| Discographie | Œuvre complète d'un artiste ayant cessé son activité. Voir la page « Le titre de la release », section « Discographies ». |
| Podcast / Radio | Émission ou podcast, épisode, saison ou intégrale. |
| Pack de samples | Banque de samples commerciale, diffusée telle quelle. |

### B. Cas particulier

| Type | Critères |
|----|----|
| Single | 1 à 3 pistes, chacune de moins de 10 minutes. |
| Maxi-single | Un titre principal et ses remixes ou versions (2 à 6 pistes). |
| EP | 4 à 6 pistes et 30 minutes au plus, ou 1 à 3 pistes dont une d'au moins 10 minutes, 30 minutes au plus. |
| Mini-album | 5 à 8 pistes, de 20 à 35 minutes, quand la sortie est présentée ainsi. |
| Album | 7 pistes ou plus, ou plus de 30 minutes. |

**La désignation officielle prime** : si l'artiste ou le label présente la sortie comme un EP (pochette, store, MusicBrainz), c'est un EP, quels que soient les seuils.

***Règle des 20 minutes***

Un **single** ou un **maxi-single** n'est accepté que si sa durée totale atteint **20 minutes**. Les **EP** et **mini-albums** sont acceptés quelle que soit leur durée. Pour regrouper plusieurs singles, postez la compilation officielle si elle existe.

### C. Discographies

Une discographie contient **l'intégralité des albums studio** de l'artiste. Les Best-Of, hommages et compilations sont facultatifs. Les bitrates peuvent varier entre albums, à condition de l'indiquer dans la présentation et le NFO. L'artiste doit avoir cessé son activité.

## 2. Formats

| Lossless (sans perte) | Lossy (avec perte) |
|----|----|
| FLAC, ALAC, WAV, WV (WavPack), AIFF<br>DSD natif : DSF, DFF | MP3, AAC (M4A), Opus, Vorbis (OGG), WMA |

- **Un seul format par release** : on ne mélange pas FLAC et MP3 dans un même torrent (sauf packs de samples vendus ainsi).

- **FLAC est le format de référence** pour le lossless : préférez-le à WAV et AIFF, qui gèrent mal les tags.

- **ISO** : autorisé **uniquement** pour les sources SACD, Blu-ray Audio et DVD-Audio. Jamais pour un CD ou un vinyle.

- **Fichier unique** (une piste pour tout l'album) : autorisé seulement avec un .cue. Un DJ mix peut être livré en une seule piste, le .cue est alors recommandé.

## 3. Sources acceptées

### A. Sources classique

| Source | Provenance |
|----|----|
| CD | Rip d'un CD physique (« CD-Rip »). |
| Vinyle | Rip d'un disque vinyle. **N'est plus classé en WEB.** |
| WEB | Achat ou téléchargement depuis un store ou un service de streaming, en qualité native. |
| SACD | Rip d'un Super Audio CD. |
| DVD-Audio | Rip d'un DVD-Audio. |
| Blu-ray Audio | Rip d'un Blu-ray Audio. |
| CD DTS | Rip d'un CD DTS. |

### B. Sources WEB

Une release WEB doit être **le fichier natif fourni par le service**, sans réencodage.

- **Lossless reconnu** : Qobuz, Tidal, Bandcamp (fichiers FLAC de l'artiste), Apple Music (ALAC), Amazon Music (HD / Ultra HD), Deezer (offre lossless), stores hi-res (HDtracks, 7digital, Presto…), et tout service vendant ou diffusant un fichier lossless natif.

- **Lossy reconnu** : stores vendant du MP3 320 ou de l'AAC 256 (iTunes, Amazon MP3…), et les flux lossy natifs aux bitrates minimums ci-dessous.

- **MQA refusé** : un fichier MQA n'est pas un vrai lossless (une partie du signal est compressée avec perte). Il ne peut pas être présenté comme FLAC hi-res.

### C. Sources interdites

- Captures de flux à la volée, YouTube, SoundCloud, hébergeurs vidéo.

- Comptes gratuits des services de streaming (qualité insuffisante).

- Enregistrements non officiels : bootlegs, enregistrements au micro, captures vidéo.

## 4. Bitrates

### A. Autorisé

| Format | Minimum |
|----|----|
| MP3 | **320 kbps CBR**. En dessous de 320 kbps : **VBR uniquement**, avec un bitrate moyen d'au moins **128 kbps** |
| AAC | 256 kbps |
| Opus | 128 kbps |
| Vorbis (OGG) | 192 kbps |
| WMA | 256 kbps |
| Podcast / Radio | 128 kbps, CBR ou VBR |
| Lossless | Pas de minimum, profondeur (16 / 24 bits) et fréquence indiquées |

Ces minimums sont des planchers. Un fichier lossy n'est jamais réencodé pour atteindre un bitrate : on poste ce que la source fournit.

### B. Interdit

- MP3 en CBR sous 320 kbps

- Tout transcodage

  - lossy vers lossy (MP3 vers AAC…)

  - lossy vers lossless (MP3 vers FLAC)

## 5. Canaux audio

| Configuration | Conditions |
|----|----|
| Stéréo (2.0) | Toujours autorisé. |
| Multicanal (4.0, 5.1…) | Uniquement si la source est DVD-Audio, CD DTS, SACD ou Blu-ray Audio. |
| Multipistes (instruments séparés) | Si l'édition commerciale est vendue ainsi. |

Les upmixes artificiels (stéréo convertie en 5.1) sont interdits.

## 6. Faux lossless et faux hi-res

***Tout les éléments ci dessous sont refusé*** :

- **Faux lossless** : un FLAC issu d'un MP3 ou d'un AAC (coupure nette du spectre vers 16 à 20 kHz).

- **Faux hi-res** : un 24 bits ou un 96 kHz obtenu par conversion d'un 16 bits / 44,1 kHz (spectre vide au-delà de 22 kHz).

- **Faux DSD** : un DSD converti depuis un fichier PCM 16 bits / 44,1 kHz.

Pour toute release **hi-res** (24 bits, ou fréquence supérieure à 48 kHz, ou DSD), un **spectrogramme est recommandé** (voir la page « Les fichiers du torrent », section « Spectrogramme »).

## 7. Doublon

**Est un doublon :**

- Une release de même édition, même format et même qualité qu'une release existante

- Une release de qualité inférieure **dans le même format** alors qu'une meilleure existe pour la même édition (ex. un MP3 VBR 192 alors qu'un MP3 320 existe)

- Un **WAV ou AIFF** posté alors qu'un FLAC de la même édition et de la même qualité existe déjà.

**N'est pas un doublon :**

- Un album isolé déjà présent dans une discographie ou un Box-Set.

- Deux FLAC de profondeur ou de fréquence différentes (16 / 44,1 et 24 / 96).

- Une **édition différente** : remaster, deluxe, MFSL, pressage différent.

- Un **rip vinyle** face à une version CD ou WEB (le master et le rendu diffèrent).

- un **FLAC** posté alors qu'un WAV ou AIFF de la même édition existe : le WAV ou l'AIFF déjà en ligne est conservé.

> Vérifiez toujours l'existant avant d'uploader. Un doublon est refusé, même de bonne foi.  
> Seul un doublon destiné à remplacer une release défectueuse est accepté, à condition que l'uploader fournisse les preuves permettant à la TP de comparer les deux versions et de valider, ou non, la supplantation.

# II. L'organisation des fichiers torrents

Ce chapitre décrit ce que contient le torrent : l'organisation des dossiers, les pochettes, les tags, et les fichiers propres à chaque source.

## 1. Arborescence et nommage des fichiers

| Élément | Règle |
|----|----|
| Dossier racine | Un seul dossier par release, sans dossiers imbriqués inutiles. Son nom est libre. Nomenclature **conseillée** : Artiste - Année - Album ou Artiste - Album (Année). |
| Pistes | Le nom commence par le **numéro de piste sur 2 chiffres**, suivi du **titre**. Forme recommandée : 01 - Titre.flac.<br>Interdit : track01.flac, 01.flac, noms sans titre. |
| Multi-disques | Un sous-dossier par disque (CD1/, CD2/…) **ou** un préfixe de disque (1-01 - Titre.flac). Ne pas mélanger les deux. |
| Fichiers parasites | **Interdits** : .DS_Store, Thumbs.db, desktop.ini, raccourcis (.url, .lnk), exécutables, publicités ou fichiers promo d'un autre site. |
| Archives | RAR, ZIP, 7z **interdits**, sauf pack de samples vendu ainsi. |

Exemple d'arborescence :

    Artiste - Année - Album/
    ├── cover.jpg
    ├── Artwork/ (recommandé)
    │ ├── back.jpg
    │ └── booklet-01.jpg
    ├── CD1/
    │ ├── cover.jpg (copie recommandée)
    │ ├── 01 - Titre.flac
    │ └── 02 - Titre.flac
    └── CD2/
    └── ...

## 2. Pochettes

Une **pochette avant est obligatoire pour toute release**. Pour un CD-Rip, la **pochette arrière** est aussi obligatoire.

| Élément | Règle |
|----|----|
| Nom | Avant : cover, front ou folder |
| Format | **JPG ou PNG**. |
| Taille | **Minimum 500×500** : *Pochette embarquée* : 1400×1400 maximum pour le lossless et 1000×1000 pour le lossy ; *Pochette image* : pas de maximum |
| Emplacement | La pochette avant est **à la racine** de la release. En multi-disques, une copie dans chaque dossier de disque est recommandée. |

> Recommandé : dossier Artwork/
>
> Les images secondaires (arrière, disque, livret, inlet, obi, scans haute définition) sont regroupées dans un sous-dossier Artwork/. La pochette avant reste à la racine : les lecteurs et les logiciels de bibliothèque (foobar2000, Plex, Jellyfin, Lidarr) ne lisent qu'une image par dossier.

## 3. Tags des fichiers

Chaque piste doit contenir **au minimum** les tags suivants :

| Tag | Remarque |
|----|----|
| Artiste | Artiste de la piste. |
| Album | Titre de l'album. |
| Titre | Titre de la piste. |
| Numéro de piste | Cohérent avec le nom du fichier. |
| Année | Année de l'édition postée. |
| Genre | Le même que la balise de genre choisie à l'upload (voir la page « La présentation »). |
| Pochette embarquée | Image de la pochette avant intégrée au fichier. |
| Artiste de l'album | Various Artists pour les compilations : sans lui, les lecteurs éclatent l'album en dizaines d'artistes. |
| Numéro et nombre de disques | **Obligatoires pour les multi-CD**. |

À renseigner **uniquement s'ils existent** : EAN / UPC, ISRC. Beaucoup d'auto productions n'en ont pas : n'en inventez jamais.

**Recommandé (non bloquant)**

- Nombre total de pistes, label, numéro de catalogue.

- **ReplayGain** (album et piste).

- Mesure de **Dynamic Range** (log DR) dans le torrent ou la présentation.

**Exceptions**

- **WAV** : le format gère mal les tags, ils sont recommandés mais non exigés. Préférez FLAC.

- **Packs de samples** : pas de tags exigés, le contenu est livré tel que vendu.

## 4. Spectrogramme

**Recommandé** pour les releases **hi-res** : 24 bits, fréquence supérieure à 48 kHz, ou DSD.

- Il est publié **dans la présentation** (image hébergée), pas seulement dans le torrent.

- Il porte sur **au moins deux pistes** de l'album, en entier (pas un extrait de quelques secondes).

- Une copie dans le torrent est facultative. Si vous en mettez une, rangez-la dans un dossier Spectrograms/, pas dans Artwork/.

Outil conseillé : Spek (gratuit). Voir la page « L'essentiel », section « Outils recommandés ».

## 5. CDRip : fichiers obligatoires

| Fichier | Rôle | Statut |
|----|----|----|
| cover | Pochette avant | Obligatoire |
| back / rear | Pochette arrière | Obligatoire |
| .log et .toc | Log + toc dans le cas d'un rip avec Whipper (Linux) ; Log d'un ripper sécurisé : EAC (Windows) / XLD (Mac) | Obligatoire |
| .cue | Table des pistes du disque | Obligatoire |
| Scans additionnels | Disque, livret, inlet | Recommandé |
| .m3u | Playlist | Facultatif |

**Rippers acceptés**  
**EAC** (Exact Audio Copy), **XLD** et **whipper**. Un CD-Rip sans .log valide est refusé, même si l'audio est parfait. Le .log ne doit pas être modifié.

## 6. Vinyle : rip

Pour un rip vinyle **fait par vous**, le matériel est indiqué dans le NFO ou la présentation : platine, cellule, préampli, carte son ou convertisseur, logiciel et traitements appliqués (déclic, normalisation…). Pour un rip récupéré ailleurs, indiquez ce qui est connu, à défaut, « matériel inconnu ». La TP se réserve le droit de refuser un rip vinyle qui manquerait d'informations sur les moyens d'enregistrement.

## 7. Release multi-supports (CD + DVD)

- Pas d'ISO : on sépare les supports dans le torrent, **FLAC pour les CD** (CD1/…), **MKV pour le DVD** (DVD/). Un MP4 d'origine est accepté pour la partie DVD.

- Poster les CD sans le DVD est toléré si le DVD est introuvable : signalez-le dans la présentation. Cherchez d'abord l'édition exacte sur MusicBrainz et Discogs.

## 8. Releases Scene : NFO d'origine

**Cette disposition concerne uniquement les releases Scene.** Le NFO Scene d'origine reste dans le torrent **sans être renommé ni modifié** : toute modification serait un detag. Le NFO conforme au site (voir la page « Le NFO ») est fourni à part, dans le champ NFO de l'upload.

## 9. Packs de samples

- Multi-formats autorisé si le pack est vendu ainsi.

- Aucune modification du contenu original, hormis la décompression si nécessaire.

# III. La présentation

La présentation est la page visible sur le site. Elle permet à un membre de savoir exactement ce qu'il télécharge.

## 1. Contenu obligatoire

- **Pochette avant**

- **Artiste, album, année**, et l'année d'origine pour une réédition.

- **Genre** : **le genre choisi dans la balise doit figurer dans la présentation**.

- **Type** (album, EP, live…) et **source** (CD, Vinyle, WEB - Plateforme…).

- **Nom de la release**, tel que posté.

- **Tracklist** : numéro, titre et durée de chaque piste, puis le nombre de pistes et la durée totale.

- **Informations techniques** : format (codec), qualité (lossless ou lossy), bitrate, profondeur, fréquence, canaux.

- **Nombre de fichiers** et **poids total**.

- **Lien de référence** (voir ci-dessous).

- **Code-barre** (UPC / EAN) et numéro de catalogue, **uniquement s'ils existent**. Beaucoup d'autoproductions n'en ont pas : n'en inventez jamais.

Le **spectrogramme** est recommandé pour une release hi-res (voir la page « Les fichiers du torrent », section « Spectrogramme »).

## 2. Lien de référence

| Cas | Lien attendu |
|----|----|
| Release WEB | La page du store ou du service d'où vient le fichier : Qobuz, Bandcamp, Tidal, Apple Music, Deezer… |
| Sortie physique (CD, vinyle…) | MusicBrainz ou Discogs : **la release exacte**, avec le bon pressage. |
| Podcast | La page de l'émission sur sa plateforme (Apple Podcasts, Podcast Addict, site de la radio…). |

**Attention :**

- Jamais de « master release » Discogs (qui regroupe toutes les éditions) : le lien pointe l'édition précise postée.

- Pour une release 24 bits, le lien de référence doit **obligatoirement indiquer le format annoncé** (profondeur et fréquence).

## 3. CD-Rip : éléments supplémentaires

- La **référence catalogue** : code-barres (UPC / EAN) et/ou numéro de catalogue de l'éditeur. Si le disque n'en porte aucun, indiquez-le.

- Un lien MusicBrainz et/ou Discogs vers **le pressage exact**.

## 4. Vinyle

Le matériel utilisé (voir la page « Les fichiers du torrent », section « Vinyle : rip »), dans la présentation et/ou le NFO.

## 5. Musique classique : dates multiples

Si une réédition regroupe des enregistrements de dates différentes, vérifiez d'abord les tags des fichiers. À défaut d'une date d'édition, retenez **l'année de l'enregistrement le plus récent** et indiquez **toutes les dates** dans la présentation.

## 6. Discographies

Indiquez la liste des albums inclus et, si les qualités varient, la qualité de chaque album

# IV. Le NFO

Le NFO accompagne l'upload et décrit les caractéristiques techniques de la release.

### 1. Contenu obligatoire

- **Artiste, album, année**.

- **Source** (CD, Vinyle, WEB - Plateforme…), **codec**, **qualité** (lossless ou lossy), **bitrate moyen et mode** (CBR ou VBR), **profondeur**, **fréquence**, **canaux**.

- **Tracklist** avec les durées, le **nombre de pistes** et la **durée totale**.

- **Nombre de fichiers** et **poids total**.

- **Présence des tags et de la pochette embarquée** : le NFO indique si les pistes sont taguées (Vorbis pour FLAC, ID3 pour MP3…) et si la pochette est embarquée.

- Discographie à qualités variables : la qualité de chaque album.

- Rip vinyle : le matériel, obligatoire si absent de la présentation.

- CD-Rip : code-barres (UPC / EAN) et/ou numéro de catalogue, **uniquement s'ils existent**. Si le disque n'en porte aucun, indiquez-le.

**Recommandé (non bloquant)**

- Taille de la pochette (largeur × hauteur), pour faciliter le contrôle du minimum.

- Présence de tags REPLAY_GAIN

- Mesure de Dynamic Range

### 2. Générateurs

**Ziknfo** et **Gen.C411** signalent déjà la présence des tags et de la pochette, ce sont les générateurs recommandés. Avec un autre outil, complétez le NFO à la main.

### 3. Release Scene

Le NFO fourni à l'upload est un NFO **conforme au site**. Le NFO Scene d'origine reste dans le torrent, sans être renommé ni modifié (voir la page « Les fichiers du torrent », section « Releases Scene : NFO d'origine »).

# V. Le titre de la release

Un nommage homogène permet d'identifier une release d'un coup d'œil, de repérer les doublons et d'être reconnu par les outils d'automatisation (Lidarr, etc.).

##### A. Principes

| Principe | Règle |
|----|----|
| Séparateur | Le **point** est le seul séparateur. Pas d'espace, pas de tiret (sauf dans CD-Rip, Vinyle-Rip et le tag final). |
| Caractères | **Acceptés** dès lors qu'ils correspondent au titre de l'album ou au nom de l'artiste : accents, alphabets non latins, symboles. Ex. Björk, Sigur.Rós.(). |
| Tag d'origine | Conservé en cas de repost. Introuvable : -NOTAG. Tag personnel interdit sans création originale de votre part. |
| Genre, type | **Jamais dans le titre** : ni ROCK, ni OST, ni EP. Ce sont des balises. |

##### B. Schéma général

    Artiste.Album.(Edition).Année.Source.Codec.[Qualité]-TAG

Les éléments (Edition) et Source n'apparaissent que lorsqu'ils s'appliquent (voir « Éditions spéciales » et « Mention de la source » ci-dessous). Un **point** sépare le codec du crochet.

    The.Weeknd.After.Hours.2020.FLAC.[16bit.44.1kHz]-NOTAG

    Nirvana.Nevermind.(MFSL.1996).1991.FLAC.[16bit.44.1kHz]-JTR

    Pink.Floyd.The.Dark.Side.of.the.Moon.1973.CD-Rip.FLAC.[16bit.44.1kHz]-NOTAG

##### C. Qualité entre crochets

| Type | Notation | Exemples |
|----|----|----|
| Lossless PCM | Profondeur + fréquence | \[16bit.44.1kHz\], \[24bit.96kHz\] |
| Lossy | **Toujours en kbps**, bitrate moyen pour le VBR | \[320kbps\], \[256kbps\], \[245kbps\] |
| DSD | Taux DSD | DSF.\[DSD64\], DFF.\[DSD128\], SACD.ISO.\[DSD64\] |

##### D. Mention de la source

La source n'apparaît dans le titre que dans trois cas, placée **juste avant le codec** :

| Cas           | Mention                             |
|---------------|-------------------------------------|
| Rip de CD     | CD-Rip                              |
| Rip de vinyle | Vinyle-Rip (rip maison ou récupéré) |
| Conteneur ISO | SACD, Bluray ou DVD-A devant ISO    |

Pour toutes les autres sources (WEB, SACD / Blu-ray / DVD-A extraits en FLAC, CD DTS), la source figure seulement dans la présentation et le NFO.

    Pink.Floyd.The.Dark.Side.of.the.Moon.1973.CD-Rip.FLAC.[16bit.44.1kHz]-NOTAG

    Daft.Punk.Random.Access.Memories.2013.Vinyle-Rip.FLAC.[24bit.96kHz]-NOTAG

    Propaganda.A.Secret.Wish.2025.Bluray.ISO.[24bit.48kHz]-NOTAG

##### E. Éditions spéciales

L'édition se place **avant l'année d'origine**, entre parenthèses, avec l'année de l'édition. L'écriture après l'année d'origine reste acceptée et les mentions peuvent se cumuler.

| Édition | Notation |
|----|----|
| Remaster | **(Remaster.AnnéeEdition)** |
| Deluxe / anniversaire | **(Deluxe.Edition.AnnéeEdition)** |
| Réédition | **(Reedition.AnnéeEdition)** |
| Mobile Fidelity (Original Master Recording) | **(MSFL.AnnéeEdition)** (l'ancien OMR n'est plus utilisé) |
| Mentions cumulées | **(Remaster.Deluxe.25th.Anniversary.AnnéeEdition)** |
| Version non censurée / censurée | **(Explicit.Edition) / (Clean.Edition)** |

    Ibrahim.Maalouf.Diasporas.(Remaster.2017).2007.FLAC.[24bit.44.1kHz]-NOTAG

    Nirvana.Nevermind.(MFSL.1996).1991.FLAC.[16bit.44.1kHz]-JTR

Les deux écritures désignent la même édition : changer l'ordre ne crée pas une nouvelle release. Une édition n'est mentionnée que si elle existe **officiellement**.

##### F. Compilations et artistes multiples

Plusieurs artistes principaux (compilation, bande originale multi-artistes) : l'artiste est remplacé par VA.

    VA.F1.The.Album.2025.FLAC.[16bit.48kHz]-NOTAG

Une bande originale composée par une seule personne garde le nom du compositeur en artiste.

##### G. Discographies

    Artiste.[DISCOGRAPHIE].Année.Codec.[Qualité]-TAG

    Nino.Ferrer.[DISCOGRAPHIE].2021.FLAC.[24bit.44.1kHz]-EICHBAUM

- **\[INTEGRALE\] réservé aux podcasts**

Le tag \[INTEGRALE\] n'est plus utilisé pour la musique. Une œuvre musicale complète est une \[DISCOGRAPHIE\], un ensemble commercial est un Box-Set.

##### H. Box-Sets et séries de compilations

**Box-Set** : nommé comme un album, avec le **titre commercial** du coffret et son année de parution.

    The.Beatles.The.Beatles.in.Mono.2009.CD-Rip.FLAC.[16bit.44.1kHz]-NOTAG

**Série de compilations terminée** (ex. Shaolin Soul, Nova Future Funk) : elle peut être postée en un seul torrent, avec la **plage de volumes** et l'année du dernier volume. Les séries encore en cours (ex. Nova Tunes) ne sont pas concernées : on poste les volumes un par un.

    VA.Serie.(Vol.1.A.n).AnnéeDernierVolume.Codec.[Qualité]-TAG

##### I. Live et bandes originales

Le type est donné par la balise. Le titre ne contient le mot « Live » que s'il fait partie du titre officiel de l'album (ex. Live.at.Pompeii).

##### J. Musique classique

Le compositeur se place juste après le titre de l'œuvre :

    Oeuvre.Compositeur.Année.Codec.[Qualité]-TAG

##### K. Podcasts et radio

    NomEmission.Date.Codec.[Qualité]-TAG

    Le.Bureau.des.mysteres.Saison.2.2018.2019.MP3.[192kbps]-NOTAG

    Le.Bureau.des.mysteres.[INTEGRALE].2018.2019.MP3.[192kbps]-NOTAG

##### L. Packs de samples

    [SAMPLE].Nom.Année.Codec.Bitrate

    [SAMPLE][PACK].Nom.Année.Codec.Bitrate

# VI. Les fiches audio

## 1. Fonctionnement et utilité

Le tracker interroge plusieurs bases pour enrichir les uploads de métadonnées :

- **MusicBrainz** : base de données collaborative. Elle référence de nombreuses sorties dématérialisées en plus des sorties sur support physique.

- **Discogs** : la base de référence pour les sorties sur support physique (cassette, vinyle, SACD, Blu-ray).

- **Deezer** : magasin de musique en ligne, au large catalogue dématérialisé.

Une fiche audio permet :

- D'indiquer précisément l'édition postée ;

- De remplir automatiquement la présentation avec les informations de cette édition.

## 2. Trouver la fiche dans la « Recherche musicale »

### A. Par l'adresse de la page

Choisissez la base, puis collez l'adresse de la page de l'édition.

Exemples :

- [https://musicbrainz.org/release/636d1f14-0f84-4b27-98b7-1bb2c6a96dbd](https://musicbrainz.org/release/636d1f14-0f84-4b27-98b7-1bb2c6a96dbd)

- [https://www.discogs.com/fr/release/9500168-Miles-Davis-Bitches-Brew](https://www.discogs.com/fr/release/9500168-Miles-Davis-Bitches-Brew)

- [https://www.deezer.com/fr/album/645702](https://www.deezer.com/fr/album/645702)

### B. Par la recherche automatique

Par défaut, une recherche est lancée à partir des informations du NFO : titre, date de sortie, édition spéciale, liste des pistes, durée, identifiants Discogs et MusicBrainz, EAN, référence catalogue. La fiche la plus cohérente est retenue.

**Attention :** Vérifiez toujours que la fiche retenue correspond bien à votre upload.

Champs reconnus dans un NFO, avec l'exemple ci-dessus :

| Champ               | Exemple                              |
|---------------------|--------------------------------------|
| ID Discogs          | r9500168                             |
| ID MusicBrainz      | 636d1f14-0f84-4b27-98b7-1bb2c6a96dbd |
| Référence catalogue | C2K 65774                            |
| EAN (code-barres)   | 074646577424                         |

Un même EAN ou une même référence catalogue peut couvrir plusieurs sorties.

### C. Par artiste et titre

Une recherche par artiste et titre d'album est aussi possible, mais elle est moins précise.

# VII. Interdit

- Archives (RAR, ZIP, 7z), sauf pack de samples vendu ainsi.

- Bootlegs, enregistrements au micro, captures vidéo.

- YouTube, SoundCloud, captures de flux, comptes gratuits de streaming.

- MQA (ce n'est pas un vrai lossless).

- Transcodage (MP3 vers AAC ou FLAC), faux lossless, faux hi-res, faux DSD, upmix stéréo vers 5.1.

- MP3 en CBR sous 320 kbps.

- Single ou maxi-single de moins de 20 minutes.

- Plusieurs formats dans un même torrent.

- CD-Rip sans .log valide, ou avec un .log modifié.

- Fichiers parasites (.DS_Store, Thumbs.db, raccourcis, exécutables, promos d'un autre site).

- Doublon d'une release existante.

*Un doute ? Vérifiez l'existant et relisez les règles avant d'uploader*

# VIII. Mini-guide

### 1. Vérifier la qualité

- [Spek](https://www.spek.cc/p/download) : spectrogramme pour repérer un faux FLAC ou un upmix.

### 2. Choisir la bonne édition

- Prenez l'édition qui correspond exactement à vos fichiers, pas une au hasard.

- Aucune sortie numérique sur MusicBrainz ou Discogs ? Choisissez le type de sortie Digital Media.

**Attention : Mauvaise édition = tout est à refaire.**

### 3. Tagger l'album

- [MusicBrainz Picard](https://picard.musicbrainz.org/) : très complet, recherche par empreinte acoustique, un peu lourd.

- [Mp3tag](https://www.mp3tag.de/en/download.html) : plus léger, plus simple pour débuter (base de recherche au choix).

- [foobar2000](https://www.foobar2000.org/) + l'extension [foo_discogger](https://github.com/ghDaYuYu/foo_discogger) : lecteur audio avec de nombreux outils.

**Attention : Intégrez la pochette (cover art) dans les tags.**

### 4. Justifier la source

- WEB (scrap) : lien vers l'album sur le magasin d'origine (Deezer, Tidal, Amazon Music…).

- 24 bits : lien Bandcamp, Qobuz ou HDtracks prouvant que cette édition existe **dans ce format (profondeur et fréquence)**.

### 5. Remplir la fiche audio

- Collez directement l'adresse de la fiche MusicBrainz, Discogs ou Deezer dans la recherche musicale.

- Scrap 16 bits absent de MusicBrainz : la fiche Deezer suffit.

- Le générateur remplit la présentation avec ces informations : vérifiez qu'elles sont justes.

Détails : voir la page « La fiche audio ».

### 6. Générer le NFO

- Sur la page d'upload : d'abord le MediaInfo, puis le NFO (toutes les informations techniques seront renseignées).

- Le générateur complète la présentation à partir du NFO et de la fiche audio.

**Jamais de fichier .nfo dans le dossier !** (Seule exception : le NFO d'origine d'une release Scene, voir la page « Les fichiers du torrent ».)

### Bonus : Ziknfo

[Ziknfo](https://ziknfo.com) : générateur de NFO et de présentation audio, avec un Spek en ligne pour repérer un upmix. Mode d'emploi : [sujet de Ju2222 sur le forum](https://c411.org/forum/t/generateur-de-nfo-prez-et-torrent-pour-l-audio-album-discographie-etc/18). Merci à Ju2222 pour cet outil constamment mis à jour !

# IX. Outils recommandés

| Outil | Usage |
|----|----|
| [EAC](https://www.exactaudiocopy.de/download/), XLD, whipper | Rip sécurisé de CD (Windows, macOS, Linux). |
| [Spek](https://www.spek.cc/p/download) | Spectrogramme : détection des faux lossless et faux hi-res. |
| [MusicBrainz Picard](https://picard.musicbrainz.org/) | Tagging automatique à partir de MusicBrainz. |
| [Mp3tag](https://www.mp3tag.de/en/download.html), [foobar2000](https://www.foobar2000.org/) | Tagging manuel. |
| [rsgain](https://github.com/complexlogic/rsgain) | Calcul et écriture des tags ReplayGain (album et piste). |
| [Ziknfo](https://ziknfo.com/), Gen.C411 | Génération de NFO conformes (signalent les tags). |
| [Ziknfo](https://ziknfo.com/) | Génération de présentation (outil de ju2222, cité avec son accord). [Tutoriel et présentation sur le forum](https://c411.org/forum/t/generateur-de-nfo-prez-et-torrent-pour-l-audio-album-discographie-etc/18). |

[Règles du contenu par catégorie](categories.md)
