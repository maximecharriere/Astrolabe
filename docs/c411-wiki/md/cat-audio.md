# Audio

Dernière modification par **aizzn** le 23 mars 2026 à 20:24

Difficulté : Avancé

Temps de lecture : 3 minutes

# Catégorie Audio

Les règles ci-dessous ont pour finalité de garantir une bibliothèque exploitable et cohérente, en encadrant les **formats acceptés** (lossless, lossy et formats spéciaux comme les ISO audio), les **sources autorisées** (CD, SACD, DVD-A, Blu-ray Audio, WEB légitime, vinyle), ainsi que des seuils minimaux de qualité pour les encodages compressés.Elles précisent également le traitement des **doublons**, les exigences spécifiques aux **CD-Rips** (cue/log/covers et références), et les standards de **métadonnées** indispensables à une indexation propre (tags, canaux, multicanal, multi-tracks). Enfin, une liste d’interdictions vient exclure les contenus incomplets, dégradés ou résultant de transcodages trompeurs, afin de préserver la qualité générale de la catégorie.

## Types de contenus autorisés

Avant d’examiner les formats et les exigences techniques, il convient de définir clairement ce qui peut être publié dans la catégorie. Les typologies suivantes structurent la bibliothèque et posent les règles de cohérence applicables aux ensembles (coffrets, discographies, intégrales).

- **Albums** complets

- **Coffrets** commerciaux

  - Les coffrets doivent être au **même format et même bitrate**

  - Les discographies peuvent avoir des bitrates différents entre albums, mais cela doit être indiqué dans la présentation et le NFO

  - Différences de profondeur/fréquence d'échantillonnage "officielles" sur album double (CD/DVD ou BD) tolérées si indiquées

- **Discographies** complètes (artiste ayant cessé son activité)

  - Suit les mêmes règles que les coffrets commerciaux ;)

- **Intégrales** : "Albums Studio" ou "Albums Live" (artiste ayant cessé son activité)

- **Podcasts** et émissions de radio

- **Packs de samples**

> **Note sur les discographies :** Elles doivent comprendre la totalité des œuvres de l'artiste. Les Best-Of, hommages et compilations ne sont pas indispensables.

## Formats acceptés

Une fois le contenu qualifié, le format devient le premier garant de compatibilité et de qualité. Les standards ci-dessous distinguent les encodages sans perte, les encodages compressés, ainsi que certains cas particuliers propres au monde audio.

### Formats audio

Ces formats constituent le socle principal de la catégorie. Le choix entre lossless et lossy doit refléter la source et la finalité de l’upload, sans transcodage artificiel.

- **Lossless :** FLAC, ALAC, WAV, WV, AIF

- **Lossy :** MP3, M4A (AAC), OGG (Vorbis/Opus), WMA

### Formats spéciaux

Certaines sources audio se distribuent sous des formes spécifiques qui ne se prêtent pas à un découpage classique. Les exceptions suivantes sont admises lorsqu’elles respectent les exigences associées.

- **ISO** : uniquement pour SACD, Blu-Ray Audio, DVD Audio

- **Fichiers mono-piste** : autorisés si accompagnés d'un fichier .CUE contenant les pistes

- **Mix DJ** : autorisés en mono-piste (impossibles à découper)

## Titres acceptées

Les caractères spéciaux sont autorisés dans le nom de l'oeuvre

## Sources acceptées

La source conditionne la légitimité de la qualité annoncée. Les origines suivantes sont admises car elles permettent une traçabilité raisonnable et un niveau de restitution cohérent avec les standards attendus.

- CD Audio

- DVD Audio

- Super Audio CD (SACD)

- CD DTS

- Blu-ray Audio

- WEB (services de streaming légitimes)

- Vinyle (rip)

## Bitrates minimums

Pour les formats compressés, un seuil minimal est requis afin d’éviter les encodages dégradés et les publications trompeuses. Ces minima constituent donc un plancher de qualité, non un objectif maximal.

|                  |                                 |
|------------------|---------------------------------|
| Format           | Bitrate minimum                 |
| MP3              | 320 kbps constant (VBR accepté) |
| AAC              | 256 kbps                        |
| Podcasts / Radio | 128 kbps                        |
| eBook Audio      | 64 kbps                         |

> **FLAC et lossless :** Pas de bitrate minimum, mais les informations de profondeur (16/24 bits) et fréquence d'échantillonnage (44100/96000 Hz) doivent être indiquées.

## Fonctionnement des doublons

La politique de doublons vise à préserver une bibliothèque lisible et à éviter la multiplication de variantes équivalentes. Elle s’appuie donc sur la comparaison du format et du niveau de qualité annoncé.

**Est un doublon :**

- Même format, même bitrate qu'un upload existant

- Format de qualité inférieure si qualité supérieure déjà présente (ex: MP3 128 si MP3 320 existe)

**N'est PAS un doublon :**

- Album isolé si celui-ci existe dans une discographie/coffret

- FLAC : pas de règle de doublon basée sur la qualité

## Cas particulier :

La politique de doublons vise à préserver une bibliothèque lisible et à éviter la multiplication de variantes équivalentes. Elle s’appuie donc sur la comparaison du format et du niveau de qualité annoncé.

### CD-Rip

Pour les rips personnels depuis CD, les éléments suivants sont obligatoires :

##### Dans le titre

- Mention "CD-Rip"

##### Dans le torrent

- Fichier **cover.jpg** (500x500 pixels minimum) à la racine

- Covers : avant, arrière, CD + booklet/inlet si disponibles

- Fichier **.cue**

- Fichier **.log** généré par EAC (Exact Audio Copy) **OBLIGATOIRE**

- Fichier .m3u (facultatif)

##### Dans la présentation

- Référence catalogue (UPC ou code-barres)

- Lien vers une source de référence (Discogs, MusicBrainz...)

## Canaux audio

La configuration des canaux influence directement l’expérience d’écoute et doit correspondre à la source. Les règles ci-dessous évitent les “upmix” artificiels et garantissent une cohérence technique.

- **Stéréo (2.0)** : Format standard

- **Multicanal (4.0 / 5.1)** : Autorisé uniquement si provenant de sources DVD-Audio, CD DTS, SACD ou Blu-ray Audio

- **Multi-tracks** (pistes séparées : guitare, batterie, chant...) : Autorisé si le coffret/CD original est commercialisé

## Packs Coffret

Les coffrets officiels bénéficient du TAG **\[COFFRET\]** et d'une exception, leur permettant d'être multiformat (souvent piste audio + fichiers vidéo ou images)

Exemple :

    Artiste.Nom.[COFFRET].Année.Codec[Bitrate.Frequence]-TAG

## Packs de samples

Les packs de samples répondent à une logique de produit et non d’album. Ils sont acceptés lorsqu’ils conservent l’intégrité du contenu original et que leur distribution respecte le format de vente.

- Multi-format autorisé si vendu tel quel

- Aucune modification ne doit être faite sur le pack d'origine (sauf décompression)

## INTERDIT

Les interdictions ci-dessous visent à écarter les contenus inutilisables, trompeurs ou dégradés, ainsi que les pratiques de transcodage qui fabriquent artificiellement une “meilleure qualité”.

#### Formats et archives

- Formats d'archive : RAR, ZIP, 7z

- Enregistrements CAM / Micro

#### Qualité

- MP3 constant en dessous de 320 kbps

- Bitrate inférieur à 128 kbps (sauf podcasts à 64 kbps minimum)

- **Transcodage (upmix)** depuis qualité inférieure :

  - MP3 vers AAC ou FLAC

  - MP3 128 kbps vers 320 kbps

  - Stéréo vers 5.1

- MP3 ou autre format transcodé depuis YouTube ou hébergeur vidéo

- RIP Spotify, Deezer, Apple Music avec compte gratuit (qualité insuffisante)

#### Contenu

- CD non officiels et Bootlegs (sauf vos propres créations musicales)

- Singles isolés (sauf si durée ≥ 20 minutes)

- Multi-format dans un même album (sauf packs samples vendus ainsi ou coffret)

- Multi-bitrate dans un même album (ex: mélange 128 et 256 kbps)

[Règles du contenu par catégorie](categories.md)
