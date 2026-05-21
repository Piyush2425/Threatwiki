# Cobalt Strike

## Aliases
- CobaltStrike
- Agentemis
- BEACON
- cobeacon

## Description
Cobalt Strike is a paid penetration testing product that allows an attacker to deploy an agent named 'Beacon' on the victim machine. Beacon includes a wealth of functionality to the attacker, including, but not limited to command execution, key logging, file transfer, SOCKS proxying, privilege escalation, mimikatz, port scanning and lateral movement. Beacon is in-memory/file-less, in that it consists of stageless or multi-stage shellcode that once loaded by exploiting a vulnerability or executing a shellcode loader, will reflectively load itself into the memory of a process without touching the disk. It supports C2 and staging over HTTP, HTTPS, DNS, SMB named pipes as well as forward and reverse TCP; Beacons can be daisy-chained. Cobalt Strike comes with a toolkit for developing shellcode loaders, called Artifact Kit.

The Beacon implant has become popular amongst targeted attackers and criminal users as it is well written, stable, and highly customizable.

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
- https://www.cobaltstrike.com/
- https://www.fireeye.com/blog/threat-research/2017/06/phished-at-the-request-of-counsel.html
- https://blogs.jpcert.or.jp/en/2018/08/volatility-plugin-for-detecting-cobalt-strike-beacon.html
- https://github.com/JPCERTCC/aa-tools/blob/master/cobaltstrikescan.py
- https://www.fireeye.com/blog/threat-research/2018/11/not-so-cozy-an-uncomfortable-examination-of-a-suspected-apt29-phishing-campaign.html
- http://blog.morphisec.com/new-global-attack-on-point-of-sale-systems
- https://www.lac.co.jp/lacwatch/people/20180521_001638.html
- https://www.pentestpartners.com/security-blog/cobalt-strike-walkthrough-for-red-teamers/
- https://www.bleepingcomputer.com/news/security/threat-actors-use-older-cobalt-strike-versions-to-blend-in/
- https://documents.trendmicro.com/assets/white_papers/wp-cashing-in-on-atm-malware.pdf
- https://blog.talosintelligence.com/2020/09/coverage-strikes-back-cobalt-strike-paper.html
- https://www.bleepingcomputer.com/news/security/alleged-source-code-of-cobalt-strike-toolkit-shared-online/
- https://www.darkreading.com/threat-intelligence/how-to-identify-cobalt-strike-on-your-network/a/d-id/1339357
- https://www.deepinstinct.com/2021/03/18/cobalt-strike-post-exploitation-attackers-toolkit/
- https://www.darkreading.com/attacks-breaches/cobalt-strike-becomes-a-preferred-hacking-tool-by-cybercrime-apt-groups/d/d-id/1341073
- http://www.intel471.com/blog/cobalt-strike-cybercriminals-trickbot-qbot-hancitor
- https://blog.malwarebytes.com/researchers-corner/2021/06/cobalt-strike-a-penetration-testing-tool-popular-among-criminals/
- https://www.proofpoint.com/us/blog/threat-insight/cobalt-strike-favorite-tool-apt-crimeware
- https://labs.sentinelone.com/hotcobalt-new-cobalt-strike-dos-vulnerability-that-lets-you-halt-operations/
- https://www.intezer.com/blog/malware-analysis/cobalt-strike-detect-this-persistent-threat/
- https://www.intezer.com/blog/malware-analysis/vermilionstrike-reimplementation-cobaltstrike/
- https://www.recordedfuture.com/detect-cobalt-strike-inside-look/
- https://elis531989.medium.com/the-squirrel-strikes-back-analysis-of-the-newly-emerged-cobalt-strike-loader-squirrelwaffle-937b73dbd9f9
- https://blog.nviso.eu/2021/10/21/cobalt-strike-using-known-private-keys-to-decrypt-traffic-part-1/
- https://www.cybereason.com/blog/threat-analysis-report-all-paths-lead-to-cobalt-strike-icedid-emotet-and-qbot
- https://asec.ahnlab.com/en/31811/
- https://unit42.paloaltonetworks.com/cobalt-strike-malleable-c2-profile/
- https://unit42.paloaltonetworks.com/cobalt-strike-metadata-encoding-decoding/
- https://unit42.paloaltonetworks.com/cobalt-strike-metadata-encryption-decryption/
- https://securityintelligence.com/posts/analysis-rce-vulnerability-cobalt-strike/
- https://cloud.google.com/blog/products/identity-security/making-cobalt-strike-harder-for-threat-actors-to-abuse
- https://unit42.paloaltonetworks.com/cobalt-strike-memory-analysis/
- https://securityintelligence.com/posts/defining-cobalt-strike-reflective-loader/
- https://unit42.paloaltonetworks.com/cobalt-strike-malleable-c2/
- https://asec.ahnlab.com/en/59110/
- https://unit42.paloaltonetworks.com/attackers-exploit-public-cobalt-strike-profiles/
- https://www.europol.europa.eu/media-press/newsroom/news/europol-coordinates-global-action-against-criminal-abuse-of-cobalt-strike
- https://www.cobaltstrike.com/blog/update-stopping-cybercriminals-from-abusing-cobalt-strike

## Graph Relationships
- None

## Used By Threat Actors (67)
- [ALTDOS, Desorden](../actors/altdos-desorden.md)
- [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
- [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
- [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
- [APT 41](../actors/apt-41.md)
- [Aquatic Panda](../actors/aquatic-panda.md)
- [Barium](../actors/barium.md)
- [Bronze Highland](../actors/bronze-highland.md)
- [Bronze Starlight](../actors/bronze-starlight.md)
- [Carbanak, Anunak](../actors/carbanak-anunak.md)
- [ChamelGang](../actors/chamelgang.md)
- [Chimera](../actors/chimera.md)
- [Cobalt Group](../actors/cobalt-group.md)
- [CopyKittens, Slayer Kitten](../actors/copykittens-slayer-kitten.md)
- [Dalbit](../actors/dalbit.md)
- [DarkHydrus, LazyMeerkat](../actors/darkhydrus-lazymeerkat.md)
- [Doppel Spider](../actors/doppel-spider.md)
- [Earth Alux](../actors/earth-alux.md)
- [Earth Baxia](../actors/earth-baxia.md)
- [Earth Krahang](../actors/earth-krahang.md)
- [Earth Kurma](../actors/earth-kurma.md)
- [Earth Longzhi](../actors/earth-longzhi.md)
- [Earth Lusca](../actors/earth-lusca.md)
- [Earth Wendigo](../actors/earth-wendigo.md)
- [FIN12](../actors/fin12.md)
- [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
- [FIN7](../actors/fin7.md)
- [Gallium](../actors/gallium.md)
- [GambleForce](../actors/gambleforce.md)
- [Gelsemium](../actors/gelsemium.md)
- [Grayling](../actors/grayling.md)
- [Harvester](../actors/harvester.md)
- [Hydrochasma](../actors/hydrochasma.md)
- [Indrik Spider](../actors/indrik-spider.md)
- [Karakurt](../actors/karakurt.md)
- [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
- [Lead](../actors/lead.md)
- [Leviathan, APT 40, TEMP.Periscope](../actors/leviathan-apt-40-temp-periscope.md)
- [LuminousMoth](../actors/luminousmoth.md)
- [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
- [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
- [OldGremlin](../actors/oldgremlin.md)
- [OPERA1ER](../actors/opera1er.md)
- [Operation Ghostwriter](../actors/operation-ghostwriter.md)
- [Operation Silent Skimmer](../actors/operation-silent-skimmer.md)
- [Operation SLOW#TEMPEST](../actors/operation-slow-tempest.md)
- [PassCV](../actors/passcv.md)
- [Pinchy Spider, Gold Southfield](../actors/pinchy-spider-gold-southfield.md)
- [Rancor](../actors/rancor.md)
- [Reaper, APT 37, Ricochet Chollima, ScarCruft](../actors/reaper-apt-37-ricochet-chollima-scarcruft.md)
- [RedDelta](../actors/reddelta.md)
- [RedGolf](../actors/redgolf.md)
- [RedHotel, TAG-22](../actors/redhotel-tag-22.md)
- [SaintBear, Lorec53](../actors/saintbear-lorec53.md)
- [Salt Typhoon, GhostEmperor](../actors/salt-typhoon-ghostemperor.md)
- [SharpPanda, Sharp Dragon](../actors/sharppanda-sharp-dragon.md)
- [Sprite Spider, Gold Dupont](../actors/sprite-spider-gold-dupont.md)
- [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
- [TA2101, Maze Team](../actors/ta2101-maze-team.md)
- [TA511](../actors/ta511.md)
- [TAG-100](../actors/tag-100.md)
- [TAG-28](../actors/tag-28.md)
- [Turbine Panda, APT 26, Shell Crew, WebMasters, KungFu Kittens](../actors/turbine-panda-apt-26-shell-crew-webmasters-kungfu-kittens.md)
- [UNC1878](../actors/unc1878.md)
- [UNC2447](../actors/unc2447.md)
- [Winnti Group, Wicked Panda](../actors/winnti-group-wicked-panda.md)
- [Wizard Spider, Gold Blackburn](../actors/wizard-spider-gold-blackburn.md)
