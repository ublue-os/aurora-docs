---
title: "Small December 2026 update - ISOs, Kate, upcoming changes to testing"
slug: small-dec26-update
description: Small December 2026 update
authors:
  - inffy
  - renner0e
comments: false
---

Hey Stargazers,

Just a small update now that we're already in December and the Holidays are approaching.

<!-- truncate -->

## Installation media changes

### zstd compression for new installs

We have also (re-)enabled zstd compression for BTRFS by default. This has been off by default because of a [long standing bug in Anaconda](https://bugzilla.redhat.com/show_bug.cgi?id=2332319), but we have now implemented a workaround that sets it back on. This is only enabled on new installs.

If you are already on Aurora you can enable it by using [this](https://discussion.fedoraproject.org/t/root-mount-options-are-ignored-in-fedora-atomic-desktops-42-and-later/148562#p-394299-workarounds-4) workaround.

### Bootc

The installer now uses `bootc` to install Aurora. This is a 'behind the scenes' change and won't really look anything different.

### Memtest86+

[Memtest86+](https://memtest.org/) in now available in the Grub bootloader menu. Currently this requires that you turn Secure Boot off in your BIOS/UEFI or else you won't be able to boot into it. Small info about it on our [docs](https://docs.getaurora.dev/guides/install-guide#memtest86-information).

![memtest86+](/img/blog/memtest86.png)

## Easy Anticheat v2 released

Epic [released](https://onlineservices.epicgames.com/news/eac-linux-v2-brings-fortnite-to-linux-in-beta) its Easy Anticheat v2 and at the same time brought Fortnite for linux as a beta.

Aurora (other Universal Blue images - like Bazzite) is ready to go from day one. Thanks to Bazzite developer [tapoxi](https://github.com/tedohayer) we have a nice ujust recipe that checks your PCs settings for the EACv2 requirements. So whatever instructions you find online regarding Easy Anticheat and Bazzite, the same things apply to Aurora.

Run `ujust check-anticheat` and the script will check the requirements. It will also give you the necessary commands that you will need to run to make the settings changes. You will need secureboot to be ON and few kernel args need to be added.

![check-anticheat ujust](/img/blog/check-anticheat.png)

The script can also set those arguments for you. After you have run the script and you see some lines marked as FAIL, run `ujust check-anticheat --set-kargs`. After it has run, reboot your computer and once back in, run the check again and you should have all the lines marked as PASS.

Find little more info on our [documentation](https://docs.getaurora.dev/guides/gaming#anti-cheat-support).

## Optional Update notifications

We have also implemented (thanks [bashilias](https://github.com/bashilias) again for working on this!) notifications when a new image update has been made ready for a reboot. This is an opt-in setting and you can enable the notifications by running `ujust toggle-update-notification`. This was a request that some users had for a long time.

## Kate will be a Flatpak

In January we will be making a change to Kate, KDE's advanced text editor.

Kate is currently part of the image and installed as an RPM. At the end of January we will remove the RPM version and switch to the [Flatpak](https://flathub.org/en/apps/org.kde.kate) version.

Right now both Kate and KWrite are on the image as RPMs, which is a little redundant. KWrite is a "normal" text editor, while Kate is a much more versatile editor aimed at programmers.

[bashilias](https://github.com/bashilias) has already opened a [PR](https://github.com/get-aurora-dev/common/pull/341) for the change, and we will merge it sometime near the end of January. You can follow the PR on GitHub or subscribe to it to get notified when it's merged.

Once the PR is merged, you can install Kate from Bazaar. It will also be installed by default when you rebase to the `dx` image and install the `dx` Flatpaks when prompted by `ujust devmode`.

## Upcoming changes already in `testing`

There are few other changes coming somewhere during end of this year and/or start of the next year, depending on when things are ready.

If you want to try them out earlier, then please switch to `testing` via `ujust rebase-helper` and leave feedback on Github and Discord.

### A new graphical updater

We will also be bringing a new graphical updater tool to Aurora. This [application](https://github.com/rfrench3/bazzite-updater) has been in use on Bazzite for a while now and it has been really great. The tool will handle other things as well like for switching to older versions of Aurora, changelogs and more.

The old "Aurora Preferences" System Settings page is now no longer needed, so it will be removed.

### Bazaar will install various IDEs on Aurora

We have chosen to not expose various IDEs from Flathub in Bazaar in the past due to them being broken in various ways because they were not made in mind to work in sandboxed environments like Flatpak. Bazaar is now configured to install VSCode, and Jetbrains suite from homebrew instead.

![bazaar-hooks](/img/blog/bazaar-hooks-vscode.png)

### `latest` stream will be going away

Our `latest` stream used to be the place where all the new changes landed first. But nowadays it sits in a weird place because we introduced the `testing` stream a while back and is more fit for this purpose. So we have decided to retire the `latest` stream going forward.

Once we move with the retiring, we will link the `latest` stream to `stable` so you won't be left without system updates, you will just get them weekly instead. This requires no manual intervention, although we do recommend making a decision to switch to either `:stable` or `:testing` by switching to the proper image tag.

Flatpak application updates will continue to work the same as they ever did.

If you want the newest changes when they happen, you can switch to the `testing` stream. It will be published daily (likely multiple times) when we make changes. It's a good way for users to help with development by reporting possible bugs and issues. Even if the name suggests, it's not going to be unstable (most of us have run it daily on our machines anyway), it will just have a the newest kernel faster for example.

## Wallpaper Competition

Announced on the Discord but also to have it here in the blog post, we have a wallpaper competition running until the end of 2026. To get more information about the price and how to enter, please join the discord over at [discord.getaurora.dev](https://discord.getaurora.dev).

## Over 3000 stargazers

Also a small milestone to announce. Our [countme](https://github.com/ublue-os/countme) shows that there are now over 3200 weekly devices using Aurora. We thank everyone that has put their trust in us. I hope you all have as much fun using Aurora as we have making it :).

![Aurora growth](/img/blog/growth_aurora-dec26.png)

## 1000 Discord Users

We also recently crossed the threshold of 1000 Users on our Community Discord Server, at not even 1 year old. If you want to join the awesome community, you can use the link above to get in, free of charge of course. ;D

This is everything for now. Enjoy the rest of your 2026, rest in your holidays and we'll see each other in 2027. Happy Holidays! (And don't forget, maybe you can spot Santa on Christmas by gazing at the stars.)

Happy holidays,

~ The Aurora team

[Discussion Link](https://github.com/ublue-os/aurora/discussions/3502)
