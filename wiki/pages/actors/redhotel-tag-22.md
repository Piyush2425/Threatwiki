# RedHotel, TAG-22

## Aliases
- RedHotel
- TAG-22
- Fishmonger

## Description
(Recorded Future) Recorded Future has identified a suspected Chinese state-sponsored group that we track as Threat Activity Group 22 (TAG-22) targeting telecommunications, academia, research and development, and government organizations in Nepal, the Philippines, Taiwan, and more historically, Hong Kong. In this most recent activity, the group likely used compromised GlassFish servers and Cobalt Strike in initial access operations before switching to the bespoke Winnti, ShadowPad, and Spyder backdoors for long-term access using dedicated actor-provisioned command and control infrastructure.

Also see {{Earth Lusca}}.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [ShadowPad Winnti](../tools/shadowpad-winnti.md) (used by 14 threat actors)
- [Winnti](../tools/winnti.md) (used by 12 threat actors)
- [FunnySwitch](../tools/funnyswitch.md) (used by 4 threat actors)
- [BIOPASS RAT](../tools/biopass-rat.md) (used by 2 threat actors)
- [Brute Ratel](../tools/brute-ratel.md) (used by 2 threat actors)
- [SprySOCKS](../tools/sprysocks.md) (used by 2 threat actors)
- [Spyder](../tools/spyder.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[Cobalt Strike](../tools/cobalt-strike.md)**: used by **67** threat actors.
  Other groups using this tool:
  - [ALTDOS, Desorden](../actors/altdos-desorden.md)
  - [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Barium](../actors/barium.md)
  - [Bronze Highland](../actors/bronze-highland.md)
  - +58 more groups
- **[ShadowPad Winnti](../tools/shadowpad-winnti.md)**: used by **14** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Earth Krahang](../actors/earth-krahang.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Icefog, Dagger Panda](../actors/icefog-dagger-panda.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [RedEcho](../actors/redecho.md)
  - [RedFoxtrot](../actors/redfoxtrot.md)
  - +5 more groups
- **[Winnti](../tools/winnti.md)**: used by **12** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Barium](../actors/barium.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
  - [Lead](../actors/lead.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - [PassCV](../actors/passcv.md)
  - +3 more groups
- **[FunnySwitch](../tools/funnyswitch.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Winnti Group, Wicked Panda](../actors/winnti-group-wicked-panda.md)
- **[BIOPASS RAT](../tools/biopass-rat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Earth Lusca](../actors/earth-lusca.md)
- **[Brute Ratel](../tools/brute-ratel.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Patchwork, Dropping Elephant](../actors/patchwork-dropping-elephant.md)
- **[SprySOCKS](../tools/sprysocks.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Earth Lusca](../actors/earth-lusca.md)
- **[Spyder](../tools/spyder.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)

## Related Groups
- None

## Operations
- {'date': '2021-07', 'activity': 'BIOPASS RAT: New Malware Sniffs Victims via Live Streaming<\nhttps://www.trendmicro.com/en_us/research/21/g/biopass-rat-new-malware-sniffs-victims-via-live-streaming.html'}
- {'date': '2022', 'activity': 'Operation “FishMedley”\nhttps://www.welivesecurity.com/en/eset-research/operation-fishmedley/'}

## Countries
- China

## Sectors
- Aerospace
- Education
- Government
- Media
- Telecommunications

## References
- https://www.recordedfuture.com/chinese-group-tag-22-targets-nepal-philippines-taiwan/
- https://go.recordedfuture.com/hubfs/reports/cta-2023-0808.pdf
- https://www.sentinelone.com/labs/unmasking-i-soon-the-leak-that-revealed-chinas-cyber-operations/

## Graph Relationships
- USES -> tool: `biopass-rat`
- USES -> tool: `brute-ratel`
- USES -> tool: `cobalt-strike`
- USES -> tool: `funnyswitch`
- USES -> tool: `shadowpad-winnti`
- USES -> tool: `sprysocks`
- USES -> tool: `spyder`
- USES -> tool: `winnti`
- RELATED_TO -> operation: `date-2021-07-activity-biopass-rat-new-malware-sniffs-victims-via-live-streaming-nht-be56f28dceec`
- RELATED_TO -> operation: `date-2022-activity-operation-fishmedley-nhttps-www-welivesecurity-com-en-eset-resea-a82cf52ed8b0`
- TARGETS -> sector: `aerospace`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- TARGETS -> sector: `media`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

