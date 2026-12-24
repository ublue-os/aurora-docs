---
title: Guide d'installation
description: Installer Aurora sur votre ordinateur de bureau ou portable.
---

## Téléchargement et écriture de l'image {#downloading--flashing}

Vous aurez besoin d'une clé USB d'au moins 16 Go.

Téléchargez l'ISO à l'aide du sélecteur de téléchargement du [site web](https://getaurora.dev).

Écrivez l'ISO sur votre support avec l'un de ces outils :

- [Fedora Media Writer](https://fedoraproject.org/workstation/download)
- [Rufus](https://rufus.ie/en/)
- [Etcher](https://etcher.balena.io/)

## Démarrage du programme d'installation d'Aurora {#booting-auroras-installer}

Démarrez sur l'ISO au lancement de votre appareil. L'installation est entièrement hors ligne et ne nécessite aucune connexion réseau. Suivez les instructions du programme d'installation. Une fois l'installation terminée, redémarrez l'ordinateur.

**Remarque** : nous ne prenons pas en charge le partitionnement personnalisé ni le dual-boot avec Windows. Si vous décidez d'effectuer un partitionnement manuel pendant l'installation, veillez à utiliser BTRFS comme type de système de fichiers. Nous ne prenons en charge que BTRFS. Votre système ne pourra pas démarrer sans BTRFS.

### Informations sur le démarrage sécurisé {#secure-boot-information}

Si le démarrage sécurisé est activé sur votre matériel, enregistrez la clé de démarrage sécurisé d'Universal Blue après l'installation, au premier démarrage, en sélectionnant « Enroll MOK » lorsque cela vous est proposé.

**Le mot de passe du démarrage sécurisé est** : `universalblue`.

Sinon, cliquez sur « Continue Boot » si votre matériel ne prend pas en charge le démarrage sécurisé ou si celui-ci est désactivé.

### Informations sur Memtest86+ {#memtest86-information}

Notre LiveCD intègre également Memtest86+. Vous pouvez utiliser cette entrée pour tester votre mémoire vive et détecter d'éventuelles erreurs. Si le démarrage sécurisé est activé, vous devrez le désactiver pour lancer Memtest86+. Après l'avoir exécuté, réactivez le démarrage sécurisé avant de démarrer l'environnement Live pour l'installation.

## Remarque sur le dual-boot avec Windows {#note-about-dual-booting-windows}

Le dual-boot n'est généralement pas pris en charge par Fedora Atomic Desktop. La méthode recommandée consiste à installer Windows sur son propre disque ou à utiliser Windows-to-Go, créé avec Rufus, sur un disque externe dédié à Windows.

La commande suivante crée une entrée dans votre lanceur d'applications qui utilise [efibootmgr](https://github.com/rhboot/efibootmgr) pour démarrer directement sous Windows depuis Aurora.

```
ujust configure-boot-to-windows
```

Le dual-boot sur un seul disque n'est **PAS** pris en charge.
