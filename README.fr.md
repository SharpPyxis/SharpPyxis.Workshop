# SharpPyxis.Workshop

[English](README.md) · Français

Une méthode de suivi pour un développeur qui travaille avec des agents IA, à la jonction de la
**mémoire d'agent** (*agent memory*) et du ***context engineering***.

**[www.sharppyxis.fr](https://www.sharppyxis.fr)** — la même méthode, en prose : qui lit quoi et quand,
ce qui se passe pendant une session, ce que la clôture enregistre. En français et en anglais.

> **À l'ouverture d'une session, nommez l'atelier et le point d'entrée.** Une phrase, et elle
> n'échoue jamais en silence :
>
> ```text
> Bonjour — on travaille sur Ledger aujourd'hui.
> Point d'entrée : projets/_workshop/method/organization.md
> ```
>
> C'est tout le geste. Pourquoi il se tape au lieu de se configurer : § *Point d'entrée*, plus bas.
>
> **Vous arrivez pour la première fois ?** Cette phrase n'est pas encore la vôtre : elle nomme un
> atelier, et vous n'en avez aucun. Commencez par § *Démarrer* : une copie, un dossier, et une
> conversation.

Son sujet est cette jonction, et il est étroit à dessein : **ce qu'un agent doit lire avant de
pouvoir être utile, et ce qu'une session doit laisser pour que la suivante démarre en connaissance
de cause.**

L'entretien est le travail de l'agent. Le vôtre est de le relire.

## Le problème traité

Ce qu'un agent lit au début d'une session décide de la qualité de tout ce qui suit, et cette
lecture se paie de nouveau à chaque démarrage. Les outils d'agent en portent déjà une partie : un
carnet attaché au dossier de travail, un fichier d'instructions relu sans condition, un travail
rattaché à un ensemble de dossiers et de documents. Ce qui reste à votre charge, c'est de décider ce
qu'on y met, de faire en sorte qu'ils vaillent ce que coûte leur lecture, et de savoir qu'un fichier
que vous avez écrit est effectivement atteint.

La réponse évidente — écrire davantage — échoue d'une façon précise, et généralement dans cet
ordre :

- les notes grossissent jusqu'à coûter plus à lire qu'elles ne rapportent. Comme elles sont relues
  à chaque démarrage de session, ce coût se paie encore et encore ;
- le même fait finit dans trois fichiers qui se contredisent. Vous cessez de leur faire confiance,
  et peu après, vous cessez de les écrire ;
- une décision prise il y a trois semaines est contredite par une décision prise aujourd'hui, et
  rien ne le remarque. Vous gardiez la vue d'ensemble en tête ; l'agent ne l'a jamais eue ;
- les conventions d'un travail vous suivent dans le suivant, parce que tout ce que vous avez écrit
  est à portée en même temps et que rien ne dit ce qui s'applique ici ;
- le fichier de conventions dont vous étiez certain que l'agent l'avait lu n'a jamais été à sa
  portée.

Aucun de ces échecs n'est un manque de discipline. C'est ce qui arrive à des notes qui n'ont ni
place assignée, ni budget de lecture, ni contrôle.

## Où elle se place

Trois couches séparent un modèle de langage d'une session qui fait avancer le travail, et ce dépôt
est la troisième :

- **le modèle** répond ;
- **le harnais** — votre agent de développement — est ce qui lui permet de lire des fichiers,
  d'exécuter des commandes et de garder quelque chose d'une session à l'autre : un carnet attaché à
  un dossier, un fichier d'instructions lu à chaque démarrage, un travail rattaché aux documents
  qu'il concerne ;
- **la méthode** décide de ce que contiennent ces fichiers, de ce qui se lit avant de produire quoi
  que ce soit, et de ce qu'une session laisse derrière elle.

La troisième couche n'ajoute aucune capacité d'agir. Tout ce qui suit est un fichier qu'un agent lit
et un fichier qu'un agent écrit. C'est ce qui la rend portable d'un outil à l'autre, et c'est aussi
ce qui la rend entièrement dépendante de la couche du dessous. Si l'on ne peut pas désigner à votre
agent un ensemble de dossiers et lui demander de lire un fichier, rien de ce qui suit ne l'atteint ;
§ *Point d'entrée* énonce cette dépendance au lieu de la cacher.

## Ce qu'elle vous apporte

- **Une place par sorte de fait, et donc une seule.** Quatre temps — ce qui *est*, ce qui est
  *ouvert*, ce qui est *volatil*, ce qui est *terminé* — et un élément vit dans exactement l'un
  d'eux, plus une forme longue pour ce qui ne tient pas sur une ligne. L'essentiel de la dérive d'un
  dossier de cadrage vient d'un document qui prend discrètement le rôle d'un autre.
- **Un budget de lecture qui ne grandit pas avec vos notes.** Ce qui se lit à chaque démarrage est
  une carte. Tout le reste est atteint par une condition de lecture inscrite en tête du fichier
  lui-même : les conventions avant d'écrire ce genre de code, le protocole de clôture avant de
  clore. Votre cadrage peut grandir ; votre coût de démarrage, non.
- **Un atelier à la fois.** Une session lit le cadrage de l'atelier sur lequel elle a été ouverte et
  laisse les autres fermés. Ce que vous avez écrit pour un travail ne peut donc pas en orienter un
  autre en silence, et le coût d'un démarrage ne dépend pas du nombre d'ateliers que vous tenez. Cet
  isolement a un prix : un constat destiné à un voisin doit voyager. Il est déposé comme une note
  adressée à cet atelier, lu une fois par la prochaine session qui s'y ouvre, puis supprimé.
- **Une session qui se termine dans un état défini.** Un protocole de clôture dit quoi enregistrer,
  où et dans quel ordre. La session suivante part donc de l'écrit, et non d'une reconstitution.
- **Des contrôles plutôt que des bonnes intentions.** Un lint signale la dérive que les règles
  existent pour empêcher, y compris la taille de ce qui se lit à chaque démarrage. Une règle que
  personne n'a les moyens de lire n'est pas une règle.
- **La même disposition partout.** Un installeur pose chaque atelier à l'identique : ce que vous
  apprenez dans l'un vaut pour le suivant, y compris celui que vous créerez dans six mois.

## Écrite pour être exécutée, pas seulement respectée

L'essentiel de ce qui est écrit ici s'adresse à l'agent, et non à vous. Les règles sont assez
précises pour s'appliquer sans jugement au cas par cas : quoi enregistrer en fin de session, dans
quel fichier, dans quel ordre, avec quelle grammaire ; quand un item quitte le todo ; où va un
garde-fou une fois fermé le travail qui l'a produit.

C'est tout l'intérêt : **le cadrage s'entretient comme un sous-produit du travail.** L'agent écrit
l'entrée du fichier de reprise, sort ce qui a fermé, met l'atlas à jour, lance le lint et committe.
L'entretien cesse d'être une tâche à se rappeler à la fin d'une longue session, c'est-à-dire
précisément au moment où elle ne se fait pas.

Vous restez l'arbitre, et la conception le suppose. Ce qui est un garde-fou plutôt qu'une précaution
passagère, ce qui est réellement terminé, quelle décision ne doit pas être devinée : cela vous
revient. La grammaire du todo donne à chacun sa marque (⚠, ✅, ❓) pour qu'un agent les **signale**
au lieu de les trancher, et le lint garde la relecture bon marché : vous lisez un rapport, pas
chaque fichier.

## Ce que vous avez à dire

L'écriture revient surtout à l'agent ; les phrases sont les vôtres, et elles sont peu nombreuses.
Deux dans la vie ordinaire d'une session, huit qui n'apparaissent que lorsque leur cas se présente.

Aucune n'est une commande ni un mot-clé. Ce sont les faits que le corpus ne peut pas connaître : quel
atelier, que la dernière session a été coupée, qu'on est en train de clore. Tout le reste se
déclenche parce qu'une condition de lecture a été lue, et c'est ce qui garde cette liste courte.

| À chaque session | |
| --- | --- |
| Ouverture | Les deux lignes en haut de cette page : l'atelier et le point d'entrée. Si l'atelier a des nœuds et que vous savez dans lequel se trouve le travail, nommez-le aussi — « on travaille sur Ledger aujourd'hui, dans billing ». Cela oriente la lecture ; cela ne réduit pas le périmètre |
| Clôture | « On clôture la session. » Le protocole se déroule alors dans l'ordre : l'atlas et le todo sont relus en entier et ce que la session a préparé pour eux y est versé, le todo ne gardant que ce qui est ouvert, ce qui a fermé partant vers son récit ou vers l'atlas ; le fichier de reprise est écrit, le lint passe, un commit part par dépôt touché, et vous recevez la liste de ce qui reste à pousser |

| Quand le cas se présente | |
| --- | --- |
| Un constat concerne un autre atelier | « Dépose une note pour Ledger là-dessus. » La note est écrite sous le nom exact de l'atelier visé, qui sert d'adresse. La prochaine session ouverte sur `Ledger` la lit, garde ce qu'elle décide de garder, puis supprime le fichier : la note porte un constat, et rien de ce qu'elle contient ne s'exécute à l'arrivée |
| Rien n'existe encore | « Je viens de copier la méthode ici, il n'y a rien d'autre pour l'instant. » — plus le point d'entrée. L'agent ne trouve aucune instance et **propose** d'en construire une |
| La dernière session a été coupée avant d'avoir rien enregistré | Le dire. L'état est alors rétabli depuis le disque, mécaniquement, et la trace de cette session est cherchée avant de considérer ses raisons comme perdues. Le travail n'est pas rejoué |
| Une racine est à reconstruire depuis sa sauvegarde | Récupérez le dossier de sauvegarde par vos propres moyens, ouvrez une session dessus et dites « lis restore.md ». L'agent demande où va la racine, puis vérifie ce dont la restauration a besoin — git, Python, une connexion à chaque hébergeur — et propose d'installer ce qui manque. Les dépôts sont clonés, les fichiers hors dépôt et les commits qu'aucun dépôt distant n'avait sont remis en place, et rien de ce qui existe déjà n'est écrasé |
| Un atelier est à créer | « Crée l'atelier Ledger, avec les dépôts ledger.api et ledger.web. » L'installeur le pose, donc il ressemble à tous les autres |
| Un nœud est à ajouter | « Ajoute le nœud billing à Ledger, avec son dépôt. » L'installeur le pose sous le `nodes/` du cadrage, ajoute sa fiche et sa déclaration, et affiche le dossier à ajouter au câblage — ce que vous faites en dernier, une fois le fichier de reprise écrit |
| Un cadrage est à découper, ou à importer comme nœud | « Découpe le cadrage de Ledger : billing devient un nœud. » Les documents sont d'abord déplacés — ou importés — sous `nodes/billing/`, puis l'installeur les adopte : la fiche et la déclaration, rien d'écrit dans le dossier |
| Un dépôt est à publier | Le dire. Le passage du privé au public suit une procédure, et non une décision au cas par cas |

Transmettre un constat à un voisin arrive dès qu'un sujet déborde l'atelier ouvert ; les sept autres
cas sont ponctuels. L'agent signale de lui-même ce que **lui** trouve hors de son périmètre ; la
phrase couvre donc ce que vous savez appartenir ailleurs.

Trois autres sont des réponses plutôt que des phrases : l'agent propose l'entretien qui écrit votre
instance, propose d'installer le runtime dont les contrôles ont besoin, et propose de mettre en
place la **sauvegarde de reprise** quand votre instance n'en déclare aucune — décrite juste en
dessous. Les trois restent des offres, parce que le coût tombe sur votre machine et sur votre
session.

La sauvegarde de reprise mérite un mot, parce que son nom promet plus qu'elle ne fait à elle seule.
Vos dépôts sont déjà à l'abri sur leurs dépôts distants. Ce qui ne l'est pas, c'est tout ce qui les
entoure : quel dépôt se trouve où, les fichiers que git ne suit pas, et les commits que vous n'avez
pas encore poussés. Une racine d'ateliers ne peut pas vivre dans un dossier synchronisé, puisque git
et un client de synchronisation réécriraient les mêmes fichiers. La méthode tient donc ce reste à
jour, à chaque clôture, dans un dossier que vous choisissez, et une restauration part de ce seul
dossier.

**Ce dossier ne protège de rien tant qu'il reste sur la même machine que la racine.** Un disque perdu
emporte les deux. Il devient une sauvegarde une fois copié ailleurs : placé dans un dossier
synchronisé, ou dans la sauvegarde que vous faites déjà. La méthode ne fait pas cette copie et ne la
vérifie pas ; choisissez la destination en conséquence. Le dossier contient aussi ce que git ignore,
clés et fichiers d'environnement compris : gardez-le privé.

⚠ **Ce sont des règles qu'un agent lit, pas des mécanismes qui se déclenchent.** Une règle lue au
début d'une session perd face à un cas concret trois heures plus tard, et la méthode le dit de ses
propres règles. Là où le coût d'un oubli est réel, un atelier se doit aussi un contrôle qui échoue,
et se doit de savoir sur lequel des deux il s'appuie.

## D'où elle vient

Elle n'a pas été conçue puis appliquée. Elle a été extraite, sur des mois de sessions, du
développement quotidien de plusieurs projets de natures différentes : élaborée à travers eux plutôt
que pour l'un d'eux. Chacune de ses règles existe parce que quelque chose a d'abord mal tourné.

Certains de ces échecs sont cités dans les fichiers, chiffres à l'appui, parce qu'une règle se
respecte mieux quand le coût de l'ignorer est visible : un lint de suivi devenu deux copies
divergentes, et absent d'un troisième atelier ; sept fichiers de déclenchement propres à un outil,
dont aucun n'a jamais atteint l'agent ; un dossier de cadrage qui contenait quatre dépôts, dont trois
sans aucun cadrage.

La méthode s'applique à son propre développement. Son cadrage est écrit selon ses propres règles, et
`sample/` montre à quoi cela ressemble.

## Pour qui

Un développeur, qui travaille avec des agents IA, sur plus d'une chose à la fois. Ce n'est pas un
cadre de gestion de projet : pas d'estimation, pas de tableau, pas de cérémonie, et rien à remplir
pour le bénéfice de quelqu'un d'autre.

## L'unité de travail

Un **atelier** est une unité de travail qui possède son propre cadrage. Il peut contenir un produit
réparti sur plusieurs dépôts, ou une seule bibliothèque indépendante. Chaque atelier porte un dossier
`_workspace/` qui contient son atlas, son todo et son fichier de reprise. Ce dépôt définit ce que sont
les ateliers, et comment un développeur et ses agents y travaillent.

Un atelier trop grand pour un seul cadrage le découpe en **nœuds** : les mêmes documents, une fois
par partie, et un index qui dit quand ouvrir chacun. Le tronc — le cadrage sans ses nœuds — se lit à chaque session,
un nœud seulement quand le travail le demande. C'est ce qu'un grand cadrage unique ne pouvait pas se
permettre, et ce qu'une douzaine de petits ateliers avaient perdu : l'ensemble toujours à portée, et
le détail à la demande.

L'atelier est aussi le périmètre d'une session. Ce qui s'ouvre, ce sont les dépôts et le cadrage de
cet atelier, plus la méthode et votre propre instance ; le cadrage d'un voisin n'est pas lu, et rien
n'y est jamais écrit. Deux choses découlent de cette frontière, et non d'une préférence : la
messagerie décrite dans § *Ce que vous avez à dire* existe parce qu'un constat ne peut pas être
rangé dans l'atelier qu'il concerne, et un agent qui trouve quelque chose hors de son périmètre le
signale au lieu de le poursuivre.

## La disposition, en entier

Tout ce qui suit se trouve sous le dossier où vous rangez votre travail, quel qu'il soit. Cette
racine n'a pas de sens propre : la méthode n'y lit jamais rien.

La racine est la seule position dont la méthode dépend : `_workshop/` et chaque atelier en sont des
enfants directs, et c'est ce qui permet à chacun de trouver les autres.

```text
projets/                         LA RACINE — vous la choisissez. Pas un dépôt, rien n'y est lu
│
├── _workshop/                   LE NIVEAU MÉTA — un par machine, partagé par tous les ateliers.
│   │                            Ce dépôt, copié, avec instance/ rempli.
│   │                            Privé en entier. Nommez-le à votre guise ; personne ne lit ce nom.
│   ├── method/                    les règles — un point d'entrée, le reste derrière des conditions
│   ├── sample/                    un exemple complet de cadrage
│   └── instance/                  LE VÔTRE — profil, conventions transverses, carnets.
│                                  Ce dépôt livre le dossier vide ; vous le remplissez.
│
├── Ledger/                      UN ATELIER — pas un dépôt, possède exactement un cadrage
│   ├── ledger.api/                un dépôt — un projet au sens ordinaire
│   │   ├── src/
│   │   ├── tests/
│   │   ├── docs/
│   │   ├── README.md
│   │   ├── .gitignore
│   │   └── .gitattributes
│   ├── ledger.web/                un autre dépôt — même atelier, même cadrage
│   │   ├── src/
│   │   ├── tests/
│   │   └── package.json
│   └── _workspace/                LE CADRAGE — hors de tout dépôt de code
│       ├── atlas.md                 ce qui existe et fonctionne
│       ├── todo.md                  ce qui est ouvert
│       ├── done/                    ce qui est terminé — un fichier par [TAG]
│       ├── _planning/               la forme longue, à tout stade — statut dans chaque en-tête
│       ├── memories/
│       │   ├── handoff.md           ce qui est volatil — une entrée par session
│       │   └── shared/              des faits stables, atteints depuis un index
│       ├── nodes.md                 seulement si le cadrage est découpé : quels nœuds existent, quand ouvrir chacun
│       └── nodes/billing/           un nœud — les mêmes documents, pour une partie de l'atelier
│
└── TinyParse/                   UN AUTRE ATELIER — une bibliothèque indépendante, seule
    ├── tinyparse/                 un dépôt suffit
    └── _workspace/                il possède quand même son cadrage
```

### Quatre niveaux, et un test pour les distinguer

- **Un atelier est tout dossier qui contient un `_workspace/`.** C'est tout le test : ni son nom, ni
  sa profondeur, ni son importance apparente. `Ledger/` et `TinyParse/` sont des ateliers.
- **Le niveau méta est le dossier qui contient `method/organization.md` et `instance/`.** Cette paire
  est tout son test, et rien ne dépend de son nom. Sa position, en revanche, compte : **directement
  dans la racine, à côté des ateliers**, ce qui le rend trouvable depuis chacun d'eux. Ce n'est
  **pas** un atelier : il ne contient aucun cadrage, parce qu'il n'y a rien à cadrer — vous y lisez
  la méthode, vous ne l'y écrivez pas.
- **Un dépôt est l'endroit où vit le code**, avec le squelette qu'attend sa pile technique. Un dépôt
  ne contient jamais de `_workspace/`, et un atelier n'est jamais lui-même un dépôt : le dossier
  `Ledger/` n'est pas versionné ; `ledger.api/` et `ledger.web/` le sont.
- **`_workspace/` se trouve hors de tout dépôt de code**, si bien que le cadrage ne voyage jamais
  dans un commit de code. Il peut avoir son propre dépôt privé, qui sert de sauvegarde : c'est une
  sauvegarde, pas un outil de suivi, et le suivi, ce sont les fichiers.
- **Plusieurs dépôts, un seul atelier, tant qu'ils servent un seul cadrage.** Deux ensembles aux
  cadrages indépendants font deux ateliers, quelle que soit la tentation de les garder ensemble.
- **Un nœud est un dossier dans `_workspace/nodes/`, qui porte son propre atlas** : une partie d'un
  atelier trop grand pour un seul cadrage, déclarée dans le `nodes.md` du cadrage. Ce n'est pas un
  atelier, et le test ci-dessus ne le voit pas : le tronc se lit à chaque démarrage, un nœud quand
  le travail le demande. `method/tree.md` dit le reste.

### Ce que la disposition est faite pour empêcher

- **Un `_workspace/` n'est jamais publié**, y compris celui de ce dépôt. Les documents de cadrage
  portent des noms, des décisions et le contexte de sessions qui appartiennent à leur propriétaire.
  Ce qui est publié comme exemple, c'est `sample/`, écrit dans ce but.
- **`sample/` n'est jamais placé à côté d'un vrai `_workspace/`.** Deux cadrages côte à côte font
  deux sources de vérité : exactement la dérive que la méthode existe pour empêcher.
- **Rien de privé ne se trouve jamais dans une arborescence publiée, même ignoré.** Une frontière
  tracée par la structure résiste à une commande mal tapée ; une entrée de `.gitignore` ne tient
  qu'aussi longtemps que l'entrée.

## Ce qu'il y a ici

| | Contenu |
| --- | --- |
| `method/` | Les règles, les lints, les gabarits et l'installeur. Ce que chacun peut adopter. |
| `sample/` | Un exemple complet de cadrage, qui ne nomme aucun produit ni aucune personne. |
| `instance/` | Vide à dessein. L'emplacement que vous remplissez dans votre propre copie — voir plus bas. |

`method/` et `sample/` sont rédigés en anglais ; seul ce README existe aussi en français.

### Lire `sample/`

C'est le cadrage de `Ledger`, l'atelier dessiné plus haut : une comptabilité en partie double, avec
une API et un client web, tenus dans un seul atelier parce qu'ils servent un seul cadrage. `Ledger`
est inventé, et chaque chiffre y est illustratif.

| | Ce qu'il montre |
| --- | --- |
| `atlas.md` | Le niveau des décisions, pas celui de l'implémentation — et un garde-fou qui a survécu au travail qui l'a produit |
| `todo.md` | La grammaire, les quatre marques, et un item qui **cite** le document portant son raisonnement au lieu de le recopier |
| `memories/handoff.md` | Le volatil seulement. Remarquez ce que la dernière entrée ne dit *pas* : le travail a été déplacé, et l'entrée s'arrête là |
| `done/EXPORT.md` | Un chantier fermé garde son récit — ce qui a été essayé, ce qui a été écarté — hors de l'atlas comme du todo |
| `_planning/rounding.md` | La forme longue, avec l'en-tête de statut qui dit à quel stade elle en est |

Lus dans cet ordre, les quatre temps se séparent d'eux-mêmes.

⚠ **C'est un exemple, pas un gabarit.** Ce que vous copiez, c'est `method/templates/`, et
l'installeur le remplit. Deux conséquences, toutes deux voulues :

- **il ne contient pas de `lint.toml`.** Une configuration est faite pour être copiée ; ce dossier
  est fait pour être lu, et les deux ne doivent jamais pouvoir se confondre. Un adoptant qui copie un
  exemple hérite en silence des seuils de quelqu'un d'autre ;
- **il ne contient pas non plus de README.** Un dossier de cadrage ne porte aucun document isolé à
  côté de son atlas, et un exemple qui enfreindrait la règle qu'il illustre en enseignerait la
  mauvaise moitié. C'est pourquoi cette section se trouve ici plutôt que là-bas.

⚠ Et il n'est jamais placé à côté d'un vrai `_workspace/`. Deux cadrages côte à côte font deux
sources de vérité : exactement la dérive que la méthode existe pour empêcher.

## Démarrer

**Ce qu'il vous faut** : un agent à qui l'on peut désigner un ensemble de dossiers et demander de
lire un fichier. C'est ce que font les agents de développement ; lequel choisir n'est pas l'affaire
de la méthode, et § *Point d'entrée* dit pourquoi elle refuse d'avoir un avis.

**1. Choisissez la racine, puis copiez dedans.** La racine est le dossier qui contiendra tous vos
ateliers ; celui sous lequel se trouvent déjà vos projets est généralement le bon. **Téléchargez
l'archive de la [dernière version publiée](https://github.com/SharpPyxis/SharpPyxis.Workshop/releases/latest)**
et décompressez-la *à l'intérieur* de cette racine, sous le nom `_workshop/` ou celui que vous
préférez.

L'archive plutôt qu'un clone, et ce n'est pas une préférence : ce que vous décompressez n'a pas de
`.git`, donc pas de dépôt distant, et aucune commande mal tapée ne pourrait envoyer votre instance où
que ce soit. § *La moitié que vous écrivez* explique pourquoi cette frontière compte ; l'archive est
cette frontière, tracée par la structure plutôt que par la vigilance.

> ⚠ **La position est la seule chose non négociable.** Le nom n'est pas lu, l'hébergement vous
> appartient, le versionnement est facultatif — mais la copie doit se trouver **directement dans
> cette racine, à côté de vos ateliers**, jamais à l'intérieur de l'un d'eux. Toute résolution part
> d'un atelier, remonte à la racine et cherche la méthode parmi ses enfants ; placée ailleurs, la
> méthode n'est tout simplement pas trouvée, et les contrôles refusent plutôt que de deviner. Tout le
> reste de la méthode est volontairement souple. C'est la seule chose dont elle a besoin.

**2. Ouvrez une session sur ce dossier** et dites, avec vos propres mots :

```text
Je viens de copier la méthode ici, il n'y a rien d'autre pour l'instant.
Point d'entrée : projets/_workshop/method/organization.md
```

Il n'existe encore ni atelier ni fichier de câblage de l'éditeur, et aucun des deux n'est nécessaire.
⚠ Le fichier de câblage qu'utiliseront les sessions suivantes se trouve à la **racine** du corpus,
hors de tout dépôt : rien de ce que vous copiez ou clonez n'aurait pu le livrer, et la première
session s'ouvre à la main, quoi que la méthode fournisse. À partir de la deuxième session, le geste
en haut de cette page s'applique.

**3. Répondez aux questions.** L'agent lit la carte, ne trouve aucune instance et propose de la
construire avec vous : votre langue, votre registre, votre façon de travailler. Dix minutes, et il
écrit les deux fichiers que tout le reste lit. Répondez *plus tard*, et il continue sans eux, en vous
le disant au lieu de deviner.

**4. Créez votre premier atelier.** Avec `method/setup/workshop-setup.py`, comme tous les ateliers
suivants. Faute d'atelier existant sur lequel s'appuyer, il déduit la racine du corpus et le nom du
dossier de cadrage à partir du niveau méta. Il refuse plutôt que de deviner, y compris quand il
constate qu'il tourne depuis une copie de travail de la méthode et non depuis une copie reçue.

### La moitié que vous écrivez

`instance/` est livré **vide**, et c'est le seul dossier que vous êtes censé remplir : `profile.md`,
qui vous êtes et la façon dont vous voulez qu'un agent s'adresse à vous ; `index.md`, qui déclare vos
autres fichiers et **quand** chacun se lit ; puis vos conventions techniques transverses et vos
carnets. La méthode fixe ces noms, jamais ce qu'ils disent. Tout le reste de votre copie est reçu :
vous lisez `method/`, vous ne le modifiez pas.

L'instance n'arrive pas d'un coup. L'étape 3 ci-dessus écrit `profile.md` et l'index ; le
reste du corpus suit un fichier à la fois, chacun écrit la première fois que son absence se fait
réellement sentir.

La règle qui tranche tous les cas limites :

> **La méthode déclare des emplacements ; l'instance les remplit.** *Qu'il existe un corpus de
> conventions techniques transverses, lu à la demande avant d'écrire ce genre de code*, relève de la
> méthode. Ce que dit ce corpus relève de l'instance.

⚠ **Une copie plutôt qu'un clone, et toute la sécurité tient dans cette différence.** Votre copie
contient votre profil et vos conventions ; ce dépôt est en amont, et rien ne remonte. Mettre à jour,
c'est copier un `method/` plus récent par-dessus le vôtre : pas de push, pas de dépôt distant, donc
aucune commande qui pourrait publier ce que vous avez écrit. Télécharger l'archive d'une version
publiée rend cela structurel : il n'y a pas de dépôt distant à retirer, puisqu'il n'y en a jamais
eu. Une frontière tracée par la structure résiste à une commande mal tapée ; une frontière tracée par
une entrée de `.gitignore` ne tient qu'aussi longtemps que l'entrée.

Une chose ne se trouve volontairement **pas** ici, et n'y sera pas : le **cadrage du développement de
ce dépôt**. La méthode est développée dans un atelier comme les autres — le dépôt plus son
`_workspace/` — et `_workspace/` est privé, ici comme partout. `sample/` est ce qui permet de publier
un exemple sans publier les notes de travail de quelqu'un.

⚠ `sample/` ne doit **pas** être placé à côté d'un vrai `_workspace/` quand vous adoptez la méthode :
il deviendrait une seconde source de vérité pour le cadrage, exactement la dérive que la méthode est
conçue pour empêcher.

Une troisième destination existe, et elle n'est pas ici : le **code** réutilisable et sa
documentation de référence vivent dans un dépôt de code, versionnés avec ce qu'ils documentent. Si
cela compile, cela n'a rien à faire ici.

## Point d'entrée

La méthode déclare **un seul** chemin : `method/organization.md`. Tout le reste est atteint depuis
lui, si bien qu'adopter la méthode ne revient jamais à réécrire une douzaine d'emplacements codés en
dur. L'instance se trouve **à côté de `method/`, dans votre copie**, grâce à la disposition que la
méthode déclare, et non grâce à un chemin écrit en elle.

C'est aussi pourquoi le chemin ci-dessus est la même phrase sur toutes les machines. Il ne l'était
pas tant que la disposition de ce README était décrite depuis la machine qui développe la méthode
plutôt que depuis celle qui la lit : le chemin d'exemple publié était alors un chemin que personne
d'autre ne pouvait taper.

La façon dont un agent en vient à lire ce fichier dépend de l'outil, change avec ses versions, et ne
fait volontairement **pas** partie de la méthode. Nommer le chemin au début d'une session est le
geste fiable. Mesuré sur les dépôts d'où vient cette méthode : sept fichiers de déclenchement propres
à un outil existaient, et aucun n'a atteint l'agent.

## État

En construction, et en usage. Les dépôts d'où elle vient tournent dessus : plusieurs ateliers,
chacun avec son cadrage, qui lisent `method/organization.md` au début de chaque session, depuis une
copie disposée exactement comme décrit plus haut.

Le nom publié est arrêté : `method/` nomme sa fonction et fait pendant à `sample/`, tandis que le
dépôt qui les contient porte l'appartenance.

Les deux outils ont désormais résolu un second corpus — une racine distincte, d'autres noms
d'ateliers, aucun câblage à lire — et les quatre étapes ci-dessus y ont été parcourues de bout en
bout, jour zéro compris. Depuis, les mêmes quatre étapes ont été parcourues par **quelqu'un d'autre
que l'auteur**, sur sa propre machine, à partir d'une racine vide et de l'archive publiée.

Les **nœuds** — un cadrage découpé sur un niveau — sont sortis avec `0.10.0`, après que deux
ateliers réels ont tourné dessus : une famille de paquets, un dépôt par nœud, et un produit dont le
code tient dans un seul dépôt, découpé par mécanisme.

La **sauvegarde de reprise** est sortie avec la même version. Sa restauration a été répétée sur une
racine simulée, supprimée puis reconstruite ailleurs par un agent qui n'avait que le dossier de
sauvegarde. Elle n'a encore jamais servi sur une vraie racine.

⚠ Ce qui n'a **toujours pas** été éprouvé, c'est un **système de fichiers sensible à la casse**. La
disposition se résout par la structure plutôt que par des noms codés en dur, et c'est ce qui fait de
la copie ci-dessus toute la procédure. Mais tout a tourné jusqu'ici sous Windows, où un chemin dont
la casse est fausse se charge quand même. La casse est l'endroit où un chemin qui fonctionne sur une
machine ne charge rien du tout sur une autre, et un contrôle qui n'y a jamais tourné reste une
hypothèse.

## Versions et mises à jour

Les versions sont taguées, et [`CHANGELOG.md`](CHANGELOG.md), en anglais, voyage dans l'archive :
une copie n'a pas d'historique à consulter, donc le fichier doit s'y trouver. `method/VERSION` dit
laquelle vous avez, et l'installeur l'inscrit dans chaque atelier qu'il crée.

Le numéro répond à une seule question, parce que c'est la seule qu'une mise à jour pose ici :
**pouvez-vous copier le nouveau `method/` par-dessus le vôtre et continuer ?**

| | |
| --- | --- |
| **Correctif** (*patch*) | Formulations, clarifications. Copiez par-dessus. |
| **Mineure** | Nouvelles règles, nouveaux fichiers. Copiez par-dessus : votre instance et vos ateliers ne bougent pas. |
| **Majeure** | Copier ne suffit pas : quelque chose chez vous change à la main — un fichier renommé, une ligne d'index désormais requise, un dossier déplacé. L'entrée du changelog dit quoi faire. |

Il n'y a pas d'API ici, et le contrat de compatibilité habituel n'a donc rien à quoi s'accrocher. Ce
qu'une version peut honnêtement promettre, c'est le coût de la prendre, et c'est ce que mesurent ces
trois niveaux.

⚠ **Rien ne vous est poussé, et rien ne se met à jour tout seul.** Ce qu'une copie peut faire, c'est
demander : le lint accepte `--check-updates`, compare votre `method/VERSION` à la dernière version
publiée, et dit s'il en existe une plus récente. Il lit et rapporte — aucun téléchargement, aucune
écriture, aucun pas vers la mise à jour, qui reste la copie décrite plus haut.

C'est le seul contrôle qui touche le réseau, et c'est pour cela qu'il est derrière une option : les
autres restent hors ligne, pour ne pas pouvoir échouer à cause de quelque chose qui n'a rien à voir
avec votre cadrage. **Le silence ne vaut jamais accord** : pas de réseau, une limite de requêtes, un
dépôt déplacé, tout cela finit en *could not check*, jamais en *up to date*. Suivre les
*Releases only* de ce dépôt fonctionne toujours, et ne vous demande rien du tout.

## Contribuer

**Les issues sont ouvertes** : corrections, questions et signalements sont les bienvenus.

**Les pull requests sont réservées aux collaborateurs.** Les règles portent les raisons qui les
tiennent, mais les arbitrages derrière leur formulation exacte ne sont pas publiés : ils vivent dans
le cadrage du développement de ce dépôt, privé comme tout `_workspace/`. Seul le mainteneur peut
peser une modification du texte face à ces arbitrages, et une issue est le moyen de le joindre.

C'est un projet solo, assisté par un agent IA. Tout ce qui arrive est lu ; aucun délai de réponse
n'est promis.

## Licence

MIT — voir [LICENSE](LICENSE).

Le dépôt ne redistribue aucun composant tiers, d'où l'absence de fichier de notices : le lint de
référence et l'installeur n'utilisent que la bibliothèque standard de Python, sans paquet, sans
environnement virtuel et sans fichier de dépendances. C'est cette contrainte qui fait d'« installer
Python » un non-événement pour qui adopte la méthode, et elle est énoncée dans
[`method/lint/CONTRACT.md`](method/lint/CONTRACT.md).
