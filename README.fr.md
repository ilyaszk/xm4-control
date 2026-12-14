<p align="center"><img src="docs/logo.png" alt="Logo XM4 Control" width="128"></p>

# XM4 Control

[English](README.md) · **Français** · [Português (Brasil)](README.pt-BR.md)

Contrôle du casque **Sony WH-1000XM4** depuis Windows, sans l'appli mobile Sony.

<p>
  <img src="docs/flyout.fr.png" alt="Popup au-dessus de l'horloge" height="300">
  <img src="docs/main.fr.png" alt="Fenêtre principale : mode actuel, casque en 3D, réglages rapides" height="300">
</p>

- **Fenêtre principale** : mode actuel et casque en 3D, réglages rapides, pages Son, Égaliseur, Casque et Application
- **Popup au-dessus de l'horloge** : mode actuel et batterie, réduction de bruit / son ambiant / vent / désactivé,
  niveau du son ambiant, bascules Micro et Speak-to-Chat, accès direct à l'égaliseur
- **Micro on/off** : coupe le profil « mains libres » de Windows pour que le casque reste en stéréo haute qualité
  (plus de bascule en son « téléphone » quand Teams ou Discord ouvre le micro)
- **Raccourci global `Ctrl + Alt + N`** : réduction de bruit → son ambiant → désactivé, depuis n'importe quelle appli
- **Égaliseur** : préréglages Sony, courbe Clear Bass + 5 bandes à régler à la souris (glisser ou molette)
- Optimiseur de réduction de bruit, Speak-to-Chat (sensibilité, délai), DSEE Extreme, pause au retrait,
  extinction automatique, pavé tactile, guide vocal, réduction du vent
- Niveau de batterie dans l'icône de notification, alerte quand il passe sous 20 %, lancement au démarrage
  de Windows
- **Français, anglais et portugais brésilien** : suit la langue d'affichage de Windows, ou se choisit dans la page Application
- Popup WinUI 3, celui de Windows 11 (Acrylic, thème clair/sombre du système), aux couleurs des modes de la
  fenêtre principale ; fenêtre principale en HTML/CSS affichée par WebView2 (thème sombre, rendu du casque)
- Outil en ligne de commande `xm4` pour les scripts

## Installation

Télécharger `Xm4Control.exe` dans les [Releases](https://github.com/ilyaszk/xm4-control/releases) et le lancer.
Rien d'autre à installer : l'exe embarque .NET, et la fenêtre principale utilise WebView2, déjà présent dans
Windows 11. Au premier lancement, Windows SmartScreen peut afficher
« Windows a protégé votre ordinateur » (l'exe n'est pas signé) : *Informations complémentaires > Exécuter quand même*.

Le casque doit être appairé dans *Paramètres > Bluetooth et appareils* ; l'appli s'y connecte toute seule dès
qu'il est allumé. Windows 11 range les nouvelles icônes dans la zone masquée (flèche `^`) : pour garder celle-ci
visible, *Paramètres > Personnalisation > Barre des tâches > Autres icônes de la barre d'état système*.

## Utilisation

- **Clic gauche** sur l'icône (une pile avec le niveau de batterie du casque, rouge à 20 % et moins, vide et
  atténuée quand le casque n'est pas connecté) : popup rapide. **Double-clic** : fenêtre principale.
  **Clic droit** : menu (modes, micro, réglages, quitter).
- **Relancer l'exe** (menu Démarrer, double-clic) ouvre la fenêtre principale de l'appli déjà lancée.
- Fermer la fenêtre principale libère sa mémoire ; l'appli reste dans la zone de notification.
- `Xm4Control.exe --log` écrit les trames échangées avec le casque dans `%LOCALAPPDATA%\Xm4Control\trace.log`.
- **Langue** : l'appli suit la langue d'affichage de Windows (français / portugais si Windows est dans cette
  langue, anglais sinon) ; *Application > Langue* la change tout de suite.

**Ligne de commande** (`xm4.exe`, aussi dans les Releases ; dans la langue d'affichage de Windows) :

```text
xm4 status                 état du casque
xm4 nc                     réduction de bruit
xm4 ambient [1-20] [voix]  son ambiant (voix : focus sur la voix)
xm4 wind | off             réduction du vent / désactivé
xm4 eq BassBoost           préréglage d'égaliseur
xm4 dsee|s2c|pause|autooff|touch|voice on|off
xm4 mic off                stéréo sans micro (mic on pour revenir)
xm4 raw 6602 -v            debug : payload brut, -v affiche les trames
```

Le casque n'accepte qu'une connexion de contrôle par PC : quand l'appli tourne, la CLI ne peut pas se
connecter au casque (sauf `xm4 mic` et `xm4 list`, qui passent par Windows).

## Comment ça marche

### Le casque : protocole Sony « MDR » v1 sur RFCOMM

Le XM4 expose un service Bluetooth classique RFCOMM propriétaire, UUID `96CC203E-5068-46AD-B32D-E316F5E069BA`
(c'est lui qu'utilise l'appli Sony). On s'y connecte avec un socket Winsock `AF_BTH` / `BTHPROTO_RFCOMM` ;
Windows retrouve le canal par SDP à partir de l'UUID.

Trame :

```text
3E | type | séquence | longueur (4 octets, big endian) | payload | checksum | 3C
```

- `type` : `0x01` ACK, `0x0C` commande, `0x0E` commande (2e jeu : guide vocal).
- `checksum` : somme modulo 256 des octets entre `3E` et le checksum.
- Échappement : `3C`, `3D`, `3E` dans la trame deviennent `3D` suivi de l'octet `& 0xEF`.
- Chaque message est acquitté. Un ACK porte la séquence `1 - n` ; la commande suivante réutilise la séquence
  du dernier ACK reçu. Le casque envoie aussi des notifications spontanées (bouton NC/AMB, batterie…).

Le premier octet du payload est la commande, par quadruplets GET (`n`), RET (`n+1`), SET (`n+2`), NOTIFY (`n+3`) :

| Fonction | GET | SET (exemple) |
|---|---|---|
| Init (réponse de 4 octets = protocole v1) | `00 00` | |
| Batterie | `10 00` → `11 00 <niveau> <en charge>` | |
| Codec | `18 00` → `19 00 <codec>` | |
| Son ambiant | `66 02` | `68 02 11 02 02 01 00 00` (réduction de bruit) |
| Égaliseur | `56 01` | `58 01 <préréglage> 00` |
| DSEE Extreme | `E6 02` | `E8 02 00 <on>` |
| Pavé tactile | `D6 D1` | `D8 D1 01 <on>` |
| Pause au retrait | `F6 03` | `F8 03 00 <on>` |
| Extinction automatique | `F6 04` | `F8 04 01 10 00` (quand on ne le porte plus), `11 00` (jamais) |
| Speak-to-Chat | `F6 05` | `F8 05 01 <on>` |
| Réglages Speak-to-Chat | `FA 05` | `FC 05 00 <sensibilité> <focus voix> <délai>` |
| Optimiseur de réduction de bruit | notifications `85 01 00 <étape>` | `84 01 00 01` (lancer), `00` (arrêter) |
| Guide vocal (type `0x0E`) | `46 01 01` | `48 01 01 <on>` |
| Éteindre le casque | | `22 00 01` |

Speak-to-Chat : sensibilité `00` auto, `01` élevée, `02` faible ; délai `00` court, `01` standard, `02` long,
`03` jamais. Optimiseur : `01` vérification du port, `02` pression atmosphérique, `10` analyse, `11` terminé.

Son ambiant, `68 02 <effet> 02 <nc> 01 <voix> <niveau>` : effet `00` éteint / `11` actif ;
nc `02` réduction de bruit, `01` vent, `00` son ambiant ; niveau de 1 à 20 (`0` en réduction de bruit).

Particularités constatées sur un XM4 en firmware 2.9.0 :

- Juste après la connexion, le casque ignore la première trame : l'init est réémise toutes les 300 ms.
- Speak-to-Chat répond `F7 05 00 <état>` au GET et `F9 05 01 <état>` après un SET ; `F9 05 02 ..` est un
  autre message, ignoré.
- Le pavé tactile est le réglage général `0xD1` : interrogé par `D0 D1`, le casque répond
  `TOUCH_PANEL_SETTING`. Il n'expose pas `0xD2` (utilisé par Gadgetbridge) ni `0xD3`, même si `D6 D2` reçoit
  une réponse. Valeur `01` = activé, comme les autres booléens du protocole v1.
- Le casque n'accepte pas plusieurs connexions RFCOMM rapprochées : laisser quelques secondes entre deux
  appels de la CLI.

### Le micro : profil mains libres de Windows

Ce n'est pas une commande du casque. Windows connecte deux profils : A2DP (stéréo, sans micro) et HFP
(mains libres, mono avec micro). Dès qu'une appli ouvre le micro, Windows bascule sur HFP et le son se dégrade.
L'appli active ou désactive le service HFP (`0000111E-…`) du casque avec `BluetoothSetServiceState`,
comme la case « Téléphonie mains libres » du Panneau de configuration. Pas besoin des droits administrateur.
Si Windows le réactive (réappairage…), l'appli le recoupe à la connexion suivante.

Le casque se reconnecte au PC par ce profil quand on l'allume : micro coupé, il ne se reconnecte donc plus tout
seul. Il faut le reconnecter depuis *Paramètres > Bluetooth et appareils*.

### Sources

- [Gadgetbridge](https://codeberg.org/Freeyourgadget/Gadgetbridge) : implémentation Android du protocole Sony
  (`service/devices/sony/headphones`)
- [SonyHeadphonesClient](https://github.com/Plutoberth/SonyHeadphonesClient) : premier client PC (archivé)
- [omarchy-headphones, PROTOCOL.md](https://raw.githubusercontent.com/ncr/omarchy-headphones/main/PROTOCOL.md) :
  captures sur un WH-1000XM4

## Développement

```text
src/Xm4Control.Core   protocole (trames, commandes, décodage), Bluetooth Win32, client RFCOMM
src/Xm4Control.App    appli WinUI 3 (Windows App SDK) : popup, icône de notification (H.NotifyIcon)
src/Xm4Control.App/Web  fenêtre principale en HTML/CSS/JS (WebView2), casque 3D avec three.js
src/Xm4Control.Cli    outil xm4
tests/                tests du protocole sur des trames capturées, vérification de la traduction de la page web
tools/headset-render  scripts Blender : modèle 3D allégé (Web/headset.glb) et image de secours (Web/headset.png)
```

Chaque texte visible existe en français, en anglais et en portugais du Brésil, côte à côte. En C# :
`T("Réduction de bruit", "Noise cancelling", "Cancelamento de ruído")` (`Lang` dans `Xm4Control.Core`) : une langue
oubliée ne compile pas. Dans la page web, écrite en français : des attributs `data-en` et `data-pt` pour le texte,
et `data-en-aria-label`, `data-pt-alt`… pour les attributs ; dans `app.js`, `T(fr, en, pt)`. `WebPageTests` échoue
s'il manque une traduction.

Le modèle 3D et l'image se recalculent avec Blender (`winget install BlenderFoundation.Blender`), à partir du
modèle glTF téléchargé depuis Sketchfab et décompressé dans `docs/3d/src/` (non versionné) :

```powershell
$blender = "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
& $blender -b -P tools/headset-render/export_web.py -- docs/3d/src/scene.gltf src/Xm4Control.App/Web/headset.glb
& $blender -b -P tools/headset-render/render.py -- docs/3d/src/scene.gltf src/Xm4Control.App/Web/headset.png
```

La page de la fenêtre principale s'ouvre aussi dans un navigateur, avec un état d'exemple, pour travailler le
design (servir le dossier `Web` en HTTP local : les modules JS ne se chargent pas en `file://`).

Prérequis : SDK .NET 10 (`winget install Microsoft.DotNet.SDK.10`). Pas besoin de Visual Studio.

```powershell
dotnet build
dotnet test
```

GitHub Actions (`.github/workflows/build.yml`) compile, teste et produit les deux exe à chaque push : ils se
téléchargent depuis l'exécution (artefact `xm4-control`, gardé 30 jours). Pour publier une version, changer la
version dans `Directory.Build.props`, commiter, puis pousser un tag annoté du même numéro, dont le message liste
les nouveautés (en anglais, comme la page de la release) :

```powershell
git tag -a v2.4.0 -m "- First change" -m "- Second change"
git push origin master v2.4.0
```

L'action crée alors la release avec les deux exe. Ses notes commencent par le message du tag (pour un tag léger,
la liste des commits depuis la version précédente), suivi de la description de `.github/release-notes.md`. Si la
release existe déjà (notes rédigées à la main), l'action y dépose seulement les exe.

L'appli est non empaquetée (pas de MSIX), avec le runtime Windows App SDK embarqué, élaguée et compressée en un
seul exe (environ 40 Mo, page web et modèle 3D compris) : ses fichiers sont extraits dans un dossier temporaire au
premier lancement. Pour compiler les exe en local, comme le fait l'action :

```powershell
dotnet publish src/Xm4Control.App -c Release -p:Platform=x64 -r win-x64 -o publish
dotnet publish src/Xm4Control.Cli -c Release -r win-x64 --self-contained -p:PublishSingleFile=true `
  -p:IncludeNativeLibrariesForSelfExtract=true -p:EnableCompressionInSingleFile=true -o publish
```

## Licence

[MIT](LICENSE). Projet indépendant, non affilié à Sony.

Le casque en 3D (et son image) est tiré du modèle « [SONY headphone WH-1000XM4](https://sketchfab.com/3d-models/sony-headphone-wh-1000xm4-f90f76c75d8143eb97eb49844050aa26) »
de [Chizuko V](https://sketchfab.com/chizuk0), sous licence [CC BY 4.0](http://creativecommons.org/licenses/by/4.0/).
Embarqués dans `Web/vendor` : [three.js](https://threejs.org) (MIT) et la police
[Geist](https://vercel.com/font) (SIL Open Font License), avec leurs licences.
