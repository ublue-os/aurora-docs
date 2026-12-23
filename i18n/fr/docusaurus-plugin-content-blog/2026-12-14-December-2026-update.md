---
title: "Petite mise à jour de décembre 2026 - ISO, Kate, changements à venir sur testing"
slug: small-dec26-update
description: Petite mise à jour de décembre 2026
authors:
  - inffy
  - renner0e
comments: false
---

Salut les Stargazers,

Juste une petite mise à jour maintenant que nous sommes déjà en décembre et que les fêtes approchent.

<!-- truncate -->

## Changements sur les médias d'installation

### Compression zstd pour les nouvelles installations

Nous avons également (ré)activé la compression zstd pour BTRFS par défaut. Elle était désactivée par défaut en raison d'un [bug de longue date dans Anaconda](https://bugzilla.redhat.com/show_bug.cgi?id=2332319), mais nous avons maintenant implémenté une solution de contournement qui la réactive. Ceci n'est activé que sur les nouvelles installations.

Si vous êtes déjà sur Aurora, vous pouvez l'activer en utilisant [cette](https://discussion.fedoraproject.org/t/root-mount-options-are-ignored-in-fedora-atomic-desktops-42-and-later/148562#p-394299-workarounds-4) solution de contournement.

### Bootc

L'installateur utilise désormais `bootc` pour installer Aurora. Il s'agit d'un changement « en coulisses » qui ne changera pas vraiment l'apparence.

### Memtest86+

[Memtest86+](https://memtest.org/) est désormais disponible dans le menu du chargeur de démarrage Grub. Actuellement, cela nécessite de désactiver le Secure Boot dans votre BIOS/UEFI, sinon vous ne pourrez pas démarrer dessus. Plus d'informations à ce sujet dans notre [documentation](https://docs.getaurora.dev/guides/install-guide#memtest86-information).

![memtest86+](/img/blog/memtest86.png)

## Sortie d'Easy Anticheat v2

Epic a [publié](https://onlineservices.epicgames.com/news/eac-linux-v2-brings-fortnite-to-linux-in-beta) son Easy Anticheat v2 et a en même temps porté Fortnite sur Linux en version bêta.

Aurora (ainsi que d'autres images Universal Blue comme Bazzite) est prêt dès le premier jour. Grâce au développeur de Bazzite [tapoxi](https://github.com/tedohayer), nous disposons d'une commande ujust pratique qui vérifie les paramètres de votre PC pour les prérequis d'EACv2. Ainsi, quelles que soient les instructions que vous trouvez en ligne concernant Easy Anticheat et Bazzite, les mêmes s'appliquent à Aurora.

Exécutez `ujust check-anticheat` et le script vérifiera les prérequis. Il vous donnera également les commandes nécessaires à exécuter pour modifier les paramètres. Vous devrez activer le Secure Boot (ON) et ajouter quelques arguments au noyau.

![check-anticheat ujust](/img/blog/check-anticheat.png)

Le script peut également définir ces arguments pour vous. Après avoir exécuté le script et si vous voyez certaines lignes marquées comme FAIL, exécutez `ujust check-anticheat --set-kargs`. Une fois terminé, redémarrez votre ordinateur et, une fois de retour, relancez la vérification : toutes les lignes devraient être marquées comme PASS.

Vous trouverez un peu plus d'informations dans notre [documentation](https://docs.getaurora.dev/guides/gaming#anti-cheat-support).

## Notifications de mise à jour optionnelles

Nous avons également implémenté (merci encore à [bashilias](https://github.com/bashilias) pour son travail là-dessus !) des notifications lorsqu'une nouvelle mise à jour de l'image est prête pour un redémarrage. Il s'agit d'un paramètre facultatif et vous pouvez activer les notifications en exécutant `ujust toggle-update-notification`. C'était une demande de longue date de certains utilisateurs.

## Kate va passer en Flatpak

En janvier, nous allons apporter un changement à Kate, l'éditeur de texte avancé de KDE.

Kate fait actuellement partie de l'image et est installé en tant que RPM. Fin janvier, nous supprimerons la version RPM et passerons à la version [Flatpak](https://flathub.org/en/apps/org.kde.kate).

Actuellement, Kate et KWrite sont tous deux présents dans l'image en tant que RPM, ce qui est un peu redondant. KWrite est un éditeur de texte « normal », tandis que Kate est un éditeur beaucoup plus polyvalent destiné aux programmeurs.

[bashilias](https://github.com/bashilias) a déjà ouvert une [PR](https://github.com/get-aurora-dev/common/pull/341) pour ce changement, et nous la fusionnerons vers la fin du mois de janvier. Vous pouvez suivre la PR sur GitHub ou vous y abonner pour être averti lorsqu'elle sera fusionnée.

Une fois la PR fusionnée, vous pourrez installer Kate depuis Bazaar. Il sera également installé par défaut lorsque vous basculerez sur l'image `dx` et installerez les Flatpaks `dx` lorsque `ujust devmode` vous le demandera.

## Changements à venir déjà dans `testing`

Quelques autres changements arriveront vers la fin de cette année et/ou le début de l'année prochaine, selon le moment où tout sera prêt.

Si vous souhaitez les essayer plus tôt, veuillez passer sur `testing` via `ujust rebase-helper` et laisser vos retours sur GitHub et Discord.

### Un nouvel outil graphique de mise à jour

Nous allons également apporter un nouvel outil graphique de mise à jour à Aurora. Cette [application](https://github.com/rfrench3/bazzite-updater) est déjà utilisée sur Bazzite depuis un certain temps et s'est révélée vraiment excellente. L'outil gérera également d'autres choses comme le passage à d'anciennes versions d'Aurora, les journaux des modifications (changelogs), et plus encore.

L'ancienne page « Aurora Preferences » dans la configuration du système n'est plus nécessaire et sera donc supprimée.

### Bazaar installera divers IDE sur Aurora

Par le passé, nous avions choisi de ne pas exposer divers IDE de Flathub dans Bazaar car ils étaient cassés de diverses manières, n'ayant pas été conçus pour fonctionner dans des environnements isolés (sandbox) comme Flatpak. Bazaar est désormais configuré pour installer VSCode et la suite JetBrains depuis Homebrew à la place.

![bazaar-hooks](/img/blog/bazaar-hooks-vscode.png)

### La branche `latest` va disparaître

Notre branche `latest` était auparavant l'endroit où tous les nouveaux changements arrivaient en premier. Mais aujourd'hui, elle se trouve dans une situation étrange parce que nous avons introduit la branche `testing` il y a quelque temps, qui est plus adaptée à cet usage. Nous avons donc décidé de retirer la branche `latest` à l'avenir.

Une fois ce retrait effectué, nous lierons la branche `latest` à `stable` afin que vous ne vous retrouviez pas sans mises à jour système ; vous les recevrez simplement de manière hebdomadaire. Cela ne nécessite aucune intervention manuelle, bien que nous vous recommandions de choisir entre `:stable` ou `:testing` en basculant vers le tag d'image approprié.

Les mises à jour des applications Flatpak continueront de fonctionner comme elles l'ont toujours fait.

Si vous souhaitez recevoir les derniers changements dès qu'ils arrivent, vous pouvez passer sur la branche `testing`. Elle sera publiée quotidiennement (probablement plusieurs fois par jour) lorsque nous effectuons des modifications. C'est un bon moyen pour les utilisateurs d'aider au développement en signalant d'éventuels bugs et problèmes. Même si son nom le suggère, elle ne sera pas instable (la plupart d'entre nous l'utilisons quotidiennement sur nos machines de toute façon), elle disposera simplement du dernier noyau plus rapidement par exemple.

## Concours de fonds d'écran

Annoncé sur Discord mais également présent ici dans cet article de blog, nous organisons un concours de fonds d'écran jusqu'à la fin de 2026. Pour plus d'informations sur les prix et comment participer, veuillez rejoindre le Discord sur [discord.getaurora.dev](https://discord.getaurora.dev).

## Plus de 3000 stargazers

Un autre petit cap à annoncer. Notre [countme](https://github.com/ublue-os/countme) montre qu'il y a maintenant plus de 3200 appareils hebdomadaires utilisant Aurora. Nous remercions toutes les personnes qui nous ont fait confiance. J'espère que vous prenez tous autant de plaisir à utiliser Aurora que nous en avons à la créer :).

![Croissance d'Aurora](/img/blog/growth_aurora-dec26.png)

## 1000 utilisateurs sur Discord

Nous avons également récemment franchi le seuil des 1000 utilisateurs sur notre serveur Discord communautaire, alors qu'il n'a même pas 1 an. Si vous souhaitez rejoindre cette formidable communauté, vous pouvez utiliser le lien ci-dessus pour entrer, gratuitement bien sûr. ;D

C'est tout pour le moment. Profitez du reste de votre année 2026, reposez-vous pendant vos vacances et nous nous retrouverons en 2027. Joyeuses fêtes ! (Et n'oubliez pas, vous pourrez peut-être apercevoir le Père Noël à Noël en contemplant les étoiles.)

Joyeuses fêtes,

~ L'équipe Aurora

[Lien de discussion](https://github.com/ublue-os/aurora/discussions/3502)
