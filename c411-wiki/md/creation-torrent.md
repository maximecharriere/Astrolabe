# La Création d'un Torrent

Dernière modification par **aizzn** le 24 janvier 2026 à 05:03

Difficulté : Débutant

Temps de lecture : 5 à 10 minutes

# La Création d'un Torrent

**Bienvenue !**

Avant de commencer, nous tenons à vous remercier pour votre engagement et votre contribution

Merci, au nom de tous.

Afin de créer votre fichier .torrent dans les meilleures conditions, il convient toutefois de respecter quelques mesures préalables. Nous vous invitons donc à prendre connaissance des [**prérequis de publication**](publication-seed.md). Une fois ces éléments assimilés, nous pouvons passer à la première étape :)

## 1. La création du torrent à partir de votre fichier

Pour publier un torrent sur un tracker, qu’il s’agisse d’un reupload ou d’un contenu inédit, il est nécessaire de générer un nouveau fichier .torrent. Celui-ci intégrera votre adresse d'annonce privée, afin d’associer correctement l’activité à votre compte

Pour se faire, vous aller devoir vous rendre dans **l'outil créateur de torrent** de votre client torrent :

- **Sur qBittorrent**![](https://i.ibb.co/d0pNZHLR/Screenshot-2026-01-09-at-02-30-24.png)Vous le retrouverez dans le menu outil

- **Sur ruTorrent**![](https://i.ibb.co/Zp3y2BN9/Screenshot-2026-01-09-at-02-12-51.png)Pour créer un torrent, il faut cliquer sur la petite étoile :)

## 2. La sélection des fichiers

Vous allez ensuite vous rendre directement à l'emplacement dans lequel se trouve le(s) fichier(s) que vous souhaitez partager :

- **Sur qBittorrent**  

![](https://i.ibb.co/KxDKRP2C/Screenshot-2026-01-09-at-02-41-35.png)

- **Sur ruTorrent**

![](https://i.ibb.co/5xX6w6Bj/Screenshot-2026-01-09-at-02-15-36.png)NOTE : *Si vous souhaitez uploads plusieurs fichiers*, placez tous ces fichiers dans le même dossier, et sélectionnez ce dossier depuis votre client torrent :)

Une fois cette étape réalisée, vous devez renseigner votre adresse d’annonce privée dans la rubrique « Trackers » de l’outil. Nous pouvons alors passer à l’étape suivante afin de comprendre précisément ce que cela implique ;)

## 3. La sélection de la taille de pièce

Lors de la création d’un fichier .torrent, les fichiers que vous souhaitez partager sont découpées en « pièces » (pieces).

Ce découpage permet d’optimiser la distribution entre les peers, en facilitant l’échange, la vérification et la reconstitution du fichier. Le choix de la taille des pièces doit être adapté au poids total du contenu : un mauvais réglage peut ralentir la propagation dans le swarm, alourdir inutilement le torrent ou, dans les cas les plus problématiques, entraîner des erreurs de vérification et rendre le torrent inexploitable.

Voici le barème à suivre en fonction de la taille du fichier que vous souhaitez partager :

|                  |                   |
|------------------|-------------------|
| Poids du fichier | Taille des pièces |
| Inférieur à 1 Go | 1 Mo              |
| Inférieur à 2 Go | 2 Mo              |
| Inférieur à 3 Go | 4 Mo              |
| Inférieur à 8 Go | 8 Mo              |
| Supérieur à 8 Go | 16 Mo             |

*NOTE* : Lorsque vous partagez un grand nombre de fichiers dont la taille cumulée reste faible (par exemple moins de 1 Go), vous pouvez sans hésiter choisir une taille de pièces légèrement plus élevée. Cela permet de limiter le nombre total de pièces et d’alléger le fichier .torrent ;)

Une fois la tranche correspondant à la taille totale de votre partage identifiée, vous pouvez sélectionner la taille des pièces directement dans votre client torrent :

- **Sur qBittorrent**

  

![](https://i.ibb.co/zHZTTK4b/Screenshot-2026-01-23-at-04-38-48.png)

  

- **Sur ruTorrent**

![](https://i.ibb.co/Kjpcy5jK/Untitled.jpg)***ATTENTION* :** Si le .torrent dépasse les 16 Mo, il risque d’être refusé ou mal géré par de nombreux clients torrent. Pour éviter ce cas, **ne sélectionnez jamais l’option “Auto”** et définissez toujours une taille de pièces manuellement.

Une fois cette étape réalisée, vous devez renseigner votre adresse d’annonce privée dans la rubrique « Trackers » de l’outil. Nous pouvons alors passer à l’étape suivante afin de comprendre précisément ce que cela implique ;)

## 4. L'ajout du liens d'annonce privée (=passkey)

- *Petit point l'adresse d'annonce privée*

**L’adresse d’annonce privée contient votre passkey** (la suite de caractères située juste après /announce/…). Cette passkey constitue l’identifiant technique rattaché à votre compte ; c’est la raison pour laquelle on parle le plus souvent de « passkey » plutôt que d’« adresse d’annonce privée ».

Toute personne qui en prend possession peut l’utiliser pour annoncer des torrents en votre nom et, dans les faits, agir sous l’identité de votre compte. **Les conséquences retombent toujours sur vous**, le tracker considérant l’activité comme étant la vôtre.

En pratique, un seul conseil s’impose : **conservez votre passkey pour vous** ;)

Revenons au guide.

- **La récupération de l'adresse d'annonce privée**

Pour récupérer votre adresse d'annonce privée, vous devez accéder à votre profil :![](https://i.ibb.co/4w2PVSr1/Screenshot-2026-01-09-at-01-40-07.png)Une fois sur votre profil, il ne vous reste plus qu'à scroller pour voir votre adresse d'annonce juste ici :![](https://i.ibb.co/999HQqhq/Screenshot-2026-01-09-at-02-58-21.png)Maintenant que vous êtes en possession de votre adresse d'annonce, vous pouvez désormais retourner sur le client torrent, pour l'ajouter :

- **L'ajout de l'adresse d'annonce sur votre client torrent**

  - **Sur qBittorrent  
    **

  

![](https://i.ibb.co/vxRpspzQ/Screenshot-2026-01-09-at-01-49-43.png)

  

- **Sur ruTorrent**

![](https://i.ibb.co/BV9TBc9g/Screenshot-2026-01-09-at-02-16-39.png)Veillez à cocher les options **« Commencer à seeder »** et **« Tracker privé »**. Elles permettent d’activer immédiatement le partage du torrent, condition indispensable à sa mise en ligne effective.

Gardez à l’esprit qu’**un torrent sans seed est un torrent mort** ; dans ces conditions, la Team Pending ne pourra pas valider un torrent qui n’est pas disponible.

Il ne vous reste alors qu’à cliquer sur **« Créer »** afin de générer votre fichier .torrent.

Vous êtes désormais en mesure de partager votre torrent !

Direction la page */upload* pour l'étape suivante ;)![](https://i.ibb.co/tTqVgsBr/Screenshot-2026-01-09-at-01-58-43.png)

## 5. L'upload du .torrent sur C411

À partir de la page upload, vous allez pouvoir finaliser les derniers détails de la mise en ligne de votre torrent, pour se faire vous devez choisir la catégorie et remplir la description de votre torrent.

- **Le choix de la catégorie**

Vous allez devoir choisir une catégorie et une sous catégorie correspondant à votre upload.![](https://i.ibb.co/g1XZyqq/Screenshot-2026-01-09-at-02-03-53.png)Une fois le choix effectué, vous allez pouvoir choisir d'activer ou de désactiver l'Assistant de présentation auto (TMBD), pour en savoir plus, voir [**Assistant de présentation auto**](description-nfo.md#les-outils-c411)![](https://i.ibb.co/5gGWbYXP/Screenshot-2026-01-09-at-02-08-00.png)Vous êtes maintenant prêt à passer au remplissage de la description :)

- **La description et le .nfo**

À présent, il ne vous reste plus qu'à vérifier que votre description est bien conforme : voir [**Le formalisme de la description & le NFO**](description-nfo.md)

**Petit tips :** Lorsque votre .nfo et votre .torrent sont conformes, l'assistant de présentation auto (s'il est activé) se chargera du reste et vous n'aurez plus qu'à vérifier son travail et valider l'upload de votre torrent ;)

## 6. La validation de l'upload

Votre upload sera ensuite soumis à la **Team Pending** (=TP) pour validation

La Team Pending est l'équipe de modération des uploads, pour en savoir plus sur leur méthode de fonctionnement et leurs critères de validation : voir [**Évaluation & Statut Uploader**](evaluation-statut.md)

Une fois que le torrent est validé, assurez vous de respecter les [règles de seed](publication-seed.md#pouvoir-seeder-lupload) puis ça y est :)

Vous êtes arrivé au bout et votre torrent est désormais disponible sur le tracker !!

Merci pour votre contribution uploader ;)

[Guide de l'Uploader](upload-rules.md)
