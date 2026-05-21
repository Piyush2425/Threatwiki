# Doppel Spider

## Aliases
- Gold Heron
- Grief Group

## Description
(CrowdStrike) CrowdStrike Intelligence has identified a new ransomware variant identifying itself as BitPaymer. This new variant was behind a series of ransomware campaigns beginning in June 2019, including attacks against the City of Edcouch, Texas and the Chilean Ministry of Agriculture.

We have dubbed this new ransomware DoppelPaymer because it shares most of its code with the BitPaymer ransomware operated by {{Indrik Spider}}. However, there are a number of differences between DoppelPaymer and BitPaymer, which may signify that one or more members of Indrik Spider have split from the group and forked the source code of both Dridex and BitPaymer to start their own Big Game Hunting ransomware operation.

DoppelPaymer has been observed to be distributed by Smoke Loader (operated by {{Smoky Spider}}) and Emotet (operated by {{Mummy Spider, TA542}}).

## Motivation
- Financial gain

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [DoppelPaymer](../tools/doppelpaymer.md) (used by 1 threat actors)
- [Grief](../tools/grief.md) (used by 1 threat actors)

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
- **[DoppelPaymer](../tools/doppelpaymer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Grief](../tools/grief.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2020-02', 'activity': "The DoppelPaymer Ransomware is the latest family threatening to sell or publish a victim's stolen files if they do not pay a ransom demand.\nhttps://www.bleepingcomputer.com/news/security/doppelpaymer-ransomware-sells-victims-data-on-darknet-if-not-paid/"}
- {'date': '2020-03', 'activity': 'Ransomware scumbags leak Boeing, Lockheed Martin, SpaceX documents after contractor refuses to pay\nhttps://www.theregister.co.uk/2020/04/10/lockheed_martin_spacex_ransomware_leak/'}
- {'date': '2020-06', 'activity': 'DopplePaymer ransomware gang claims to have breached DMI, a major US IT and cybersecurity provider, and one of NASA IT contractors.\nhttps://www.zdnet.com/article/ransomware-gang-says-it-breached-one-of-nasas-it-contractors/'}
- {'date': '2020-08', 'activity': 'UK research university Newcastle University says that it will take several weeks to get IT services back online after DoppelPaymer ransomware operators breached its network and took systems offline on the morning of August 30th.\nhttps://www.bleepingcomputer.com/news/security/doppelpaymer-ransomware-hits-newcastle-university-leaks-data/'}
- {'date': '2020-09', 'activity': 'Death occurred after a patient was diverted to a nearby hospital after the Duesseldorf University Hospital suffered a ransomware attack.\nhttps://www.zdnet.com/article/first-death-reported-following-a-ransomware-attack-on-a-german-hospital/'}
- {'date': '2020-10', 'activity': 'On October 7th, Hall County in Georgia announced that they had suffered a ransomware attack that impacted their networks and phone systems.\nhttps://www.bleepingcomputer.com/news/security/georgia-county-voter-information-leaked-by-ransomware-gang/'}
- {'date': '2020-11', 'activity': 'Compal, the second-largest laptop manufacturer in the world, hit by ransomware\nhttps://www.zdnet.com/article/compal-the-second-largest-laptop-manufacturer-in-the-world-hit-by-ransomware/'}
- {'date': '2020-11', 'activity': 'MasterChef, Big Brother producer hit by DoppelPaymer ransomware\nhttps://www.bleepingcomputer.com/news/security/masterchef-big-brother-producer-hit-by-doppelpaymer-ransomware/'}
- {'date': '2020-12', 'activity': 'Foxconn electronics giant hit by ransomware, $34 million ransom\nhttps://www.bleepingcomputer.com/news/security/foxconn-electronics-giant-hit-by-ransomware-34-million-ransom/'}
- {'date': '2021-02', 'activity': 'Kia Motors America suffers ransomware attack, $20 million ransom\nhttps://www.bleepingcomputer.com/news/security/kia-motors-america-suffers-ransomware-attack-20-million-ransom/'}
- {'date': '2021-04', 'activity': 'Breach of the Illinois Attorney General’s Office\nhttps://illinoisattorneygeneral.gov/pressroom/2021_04/20210413.html'}
- {'date': '2021-07', 'activity': 'DoppelPaymer ransomware gang rebrands as the Grief group\nhttps://www.bleepingcomputer.com/news/security/doppelpaymer-ransomware-gang-rebrands-as-the-grief-group/'}
- {'date': '2021-09', 'activity': 'Ransomware gang threatens to wipe decryption key if negotiator hired\nhttps://www.bleepingcomputer.com/news/security/ransomware-gang-threatens-to-wipe-decryption-key-if-negotiator-hired/'}
- {'date': '2021-09', 'activity': 'Grief Gang’s New Quadruple Extortion Scheme Doesn’t Change the Game\nhttps://www.cybereason.com/blog/grief-gangs-new-quadruple-extortion-scheme-doesnt-change-the-game'}
- {'date': '2021-10', 'activity': 'Grief Ransomware Gang Claims 41 New Victims, Targeting Manufacturers; Municipalities; & Service Companies in U.K. & Europe\nhttps://www.esentire.com/security-advisories/grief-ransomware-gang-claims-41-new-victims-targeting-manufacturers-municipalities-service-companies-in-u-k-europe'}
- {'date': '2021-10', 'activity': 'NRA: No comment on Russian ransomware gang attack claims\nhttps://www.bleepingcomputer.com/news/security/nra-no-comment-on-russian-ransomware-gang-attack-claims/'}

## Countries
- Russia

## Sectors
- Government
- Manufacturing

## References
- https://www.crowdstrike.com/blog/doppelpaymer-ransomware-and-dridex-2/
- https://lifars.com/2019/11/from-dridex-to-bitpaymer-ransomware-to-doppelpaymerthe-evolution/
- https://www.bleepingcomputer.com/news/security/new-doppelpaymer-ransomware-emerges-from-bitpaymers-code/
- https://msrc-blog.microsoft.com/2019/11/20/customer-guidance-for-the-dopplepaymer-ransomware/
- https://beta.documentcloud.org/documents/20428892-doppelpaymer-fbi-pin-on-dec-10-2020

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `doppelpaymer`
- USES -> tool: `grief`
- RELATED_TO -> operation: `date-2020-02-activity-the-doppelpaymer-ransomware-is-the-latest-family-threatening-51be49202488`
- RELATED_TO -> operation: `date-2020-03-activity-ransomware-scumbags-leak-boeing-lockheed-martin-spacex-docume-c9f3bdb2e065`
- RELATED_TO -> operation: `date-2020-06-activity-dopplepaymer-ransomware-gang-claims-to-have-breached-dmi-a-ma-f7331b89b113`
- RELATED_TO -> operation: `date-2020-08-activity-uk-research-university-newcastle-university-says-that-it-will-ba23ace3f035`
- RELATED_TO -> operation: `date-2020-09-activity-death-occurred-after-a-patient-was-diverted-to-a-nearby-hospi-5992c8616387`
- RELATED_TO -> operation: `date-2020-10-activity-on-october-7th-hall-county-in-georgia-announced-that-they-had-28cb18bbc268`
- RELATED_TO -> operation: `date-2020-11-activity-compal-the-second-largest-laptop-manufacturer-in-the-world-hi-06f748164ffa`
- RELATED_TO -> operation: `date-2020-11-activity-masterchef-big-brother-producer-hit-by-doppelpaymer-ransomwar-8dbc3c30a76c`
- RELATED_TO -> operation: `date-2020-12-activity-foxconn-electronics-giant-hit-by-ransomware-34-million-ransom-940d513438b2`
- RELATED_TO -> operation: `date-2021-02-activity-kia-motors-america-suffers-ransomware-attack-20-million-ranso-0d56a735245b`
- RELATED_TO -> operation: `date-2021-04-activity-breach-of-the-illinois-attorney-general-s-office-nhttps-illin-09edfb3c7dfd`
- RELATED_TO -> operation: `date-2021-07-activity-doppelpaymer-ransomware-gang-rebrands-as-the-grief-group-nhtt-c9968b90607e`
- RELATED_TO -> operation: `date-2021-09-activity-ransomware-gang-threatens-to-wipe-decryption-key-if-negotiato-b1d049b4f2d1`
- RELATED_TO -> operation: `date-2021-09-activity-grief-gang-s-new-quadruple-extortion-scheme-doesn-t-change-th-6d4d7ee42bf0`
- RELATED_TO -> operation: `date-2021-10-activity-grief-ransomware-gang-claims-41-new-victims-targeting-manufac-897584aa5201`
- RELATED_TO -> operation: `date-2021-10-activity-nra-no-comment-on-russian-ransomware-gang-attack-claims-nhttp-b77707b44598`
- TARGETS -> sector: `government`
- TARGETS -> sector: `manufacturing`
- OPERATES_IN -> country: `russia`

