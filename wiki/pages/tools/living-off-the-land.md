# Living off the Land

## Aliases
- LOLBins
- LOLBAS

## Description
(Talos) Attackers' trends tend to come and go. But one popular technique we're seeing at this time is the use of living-off-the-land binaries — or 'LoLBins'. LoLBins are used by different actors combined with fileless malware and legitimate cloud services to improve chances of staying undetected within an organisation, usually during post-exploitation attack phases.

Living-off-the-land tactics mean that attackers are using pre-installed tools to carry out their work. This makes it more difficult for defenders to detect attacks and researchers to identify the attackers behind the campaign. In the attacks we're seeing, there are binaries supplied by the victim's operating system that are normally used for legitimate purposes, but in these cases, are being abused by the attackers.

(LOLBAS Project) The goal of the LOLBAS project is to document every binary, script, and library that can be used for Living Off The Land techniques.

A LOLBin/Lib/Script must:

• Be a Microsoft-signed file, either native to the OS or downloaded from Microsoft.
• Have extra 'unexpected' functionality. It is not interesting to document intended use cases.
o Exceptions are application whitelisting bypasses
• Have functionality that would be useful to an APT or red team

Interesting functionality can include:

• Executing code
o Arbitrary code execution
o Pass-through execution of other programs (unsigned) or scripts (via a LOLBin)
• Compiling code
• File operations
o Downloading
o Upload
o Copy
• Persistence
o Pass-through persistence utilizing existing LOLBin
o Persistence (e.g. hide data in ADS, execute at logon)
• UAC bypass
• Credential theft
• Dumping process memory
• Surveillance (e.g. keylogger, network trace)
• Log evasion/modification
• DLL side-loading/hijacking without being relocated elsewhere in the filesystem.

## Motivation
- Unknown

## Known Tools
- None


## Related Groups
- None

## Operations
- None

## Countries
- Unknown

## Sectors
- None

## References
- https://github.com/LOLBAS-Project/LOLBAS
- https://lolbas-project.github.io/
- https://blog.talosintelligence.com/2019/11/hunting-for-lolbins.html
- https://www.microsoft.com/security/blog/2021/03/09/azure-lolbins-protecting-against-the-dual-use-of-virtual-machine-extensions/
- https://www.darkreading.com/edge-articles/is-an-attacker-living-off-your-land-
- https://www.cybereason.com/blog/threat-hunting-from-lolbins-to-your-crown-jewels
- https://pentera.io/blog/the-lol-isnt-so-funny-when-it-bites-you-in-the-bas/
- https://www.darkreading.com/vulnerabilities-threats/as-lotl-attacks-evolve-so-must-defenses
- https://blog.barracuda.com/2025/03/03/living-off-the-land--how-threat-actors-use-your-system-to-steal-
- https://www.helpnetsecurity.com/2025/07/01/bitdefender-lotl-security-incidents-phasr/

## Graph Relationships
- None

## Used By Threat Actors (58)
- [Antlion](../actors/antlion.md)
- [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
- [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
- [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
- [APT 41](../actors/apt-41.md)
- [AVIVORE](../actors/avivore.md)
- [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
- [BlackTech, Circuit Panda, Radio Panda](../actors/blacktech-circuit-panda-radio-panda.md)
- [Bronze Highland](../actors/bronze-highland.md)
- [Cadet Blizzard](../actors/cadet-blizzard.md)
- [Calypso](../actors/calypso.md)
- [Chafer, APT 39](../actors/chafer-apt-39.md)
- [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
- [CoralRaider](../actors/coralraider.md)
- [Dark Pink](../actors/dark-pink.md)
- [DEV-0270, Nemesis Kitten](../actors/dev-0270-nemesis-kitten.md)
- [Earth Freybug](../actors/earth-freybug.md)
- [El Machete](../actors/el-machete.md)
- [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
- [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
- [Flax Typhoon](../actors/flax-typhoon.md)
- [FunnyDream](../actors/funnydream.md)
- [Gallmaker](../actors/gallmaker.md)
- [Gangnam Industrial Style](../actors/gangnam-industrial-style.md)
- [Goblin Panda, Cycldek, Conimes](../actors/goblin-panda-cycldek-conimes.md)
- [Gorgon Group](../actors/gorgon-group.md)
- [Honeybee](../actors/honeybee.md)
- [Hydrochasma](../actors/hydrochasma.md)
- [Karakurt](../actors/karakurt.md)
- [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
- [Kimsuky, Velvet Chollima](../actors/kimsuky-velvet-chollima.md)
- [Lazarus Group, Hidden Cobra, Labyrinth Chollima](../actors/lazarus-group-hidden-cobra-labyrinth-chollima.md)
- [Leviathan, APT 40, TEMP.Periscope](../actors/leviathan-apt-40-temp-periscope.md)
- [LightBasin](../actors/lightbasin.md)
- [Lotus Blossom, Spring Dragon, Thrip](../actors/lotus-blossom-spring-dragon-thrip.md)
- [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
- [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
- [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
- [OPERA1ER](../actors/opera1er.md)
- [Operation Digital Eye](../actors/operation-digital-eye.md)
- [Operation Silent Skimmer](../actors/operation-silent-skimmer.md)
- [Orangeworm](../actors/orangeworm.md)
- [Platinum](../actors/platinum.md)
- [Sandworm Team, Iron Viking, Voodoo Bear](../actors/sandworm-team-iron-viking-voodoo-bear.md)
- [Scattered Spider](../actors/scattered-spider.md)
- [Silence, Contract Crew](../actors/silence-contract-crew.md)
- [Sofacy, APT 28, Fancy Bear, Sednit](../actors/sofacy-apt-28-fancy-bear-sednit.md)
- [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
- [TA505, Graceful Spider, Gold Evergreen](../actors/ta505-graceful-spider-gold-evergreen.md)
- [TA554](../actors/ta554.md)
- [TeleBots](../actors/telebots.md)
- [Temper Panda, admin@338](../actors/temper-panda-admin-338.md)
- [Tonto Team, HartBeat, Karma Panda](../actors/tonto-team-hartbeat-karma-panda.md)
- [Turbine Panda, APT 26, Shell Crew, WebMasters, KungFu Kittens](../actors/turbine-panda-apt-26-shell-crew-webmasters-kungfu-kittens.md)
- [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
- [Volt Typhoon](../actors/volt-typhoon.md)
- [Whitefly, Mofang](../actors/whitefly-mofang.md)
- [WIRTE Group](../actors/wirte-group.md)
