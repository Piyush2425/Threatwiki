# RedDelta

## Aliases
- TA416

## Description
(Recorded Future) From early May 2020, The Vatican and the Catholic Diocese of Hong Kong were among several Catholic Church-related organizations that were targeted by RedDelta, a Chinese-state sponsored threat activity group tracked by Insikt Group. This series of suspected network intrusions also targeted the Hong Kong Study Mission to China and the Pontifical Institute for Foreign Missions (PIME), Italy. These organizations have not been publicly reported as targets of Chinese threat activity groups prior to this campaign.

These network intrusions occured ahead of the anticipated September 2020 renewal of the landmark 2018 China-Vatican provisional agreement, a deal which reportedly resulted in the Chinese Communist Party (CCP) gaining more control and oversight over the country’s historically persecuted “underground” Catholic community. In addition to the Holy See itself, another likely target of the campaign includes the current head of the Hong Kong Study Mission to China, whose predecessor was considered to have played a vital role in the 2018 agreement.

The suspected intrusion into the Vatican would offer RedDelta insight into the negotiating position of the Holy See ahead of the deal’s September 2020 renewal. The targeting of the Hong Kong Study Mission and its Catholic Diocese could also provide a valuable intelligence source for both monitoring the diocese’s relations with the Vatican and its position on Hong Kong’s pro-democracy movement amidst widespread protests and the recent sweeping Hong Kong national security law.

While there is considerable overlap between the observed TTPs of RedDelta and the threat activity group publicly referred to as {{Mustang Panda, Bronze President}} (also known as BRONZE PRESIDENT and HoneyMyte), there are a few notable distinctions which lead us to designate this activity as RedDelta:
• The version of PlugX used by RedDelta in this campaign uses a different C2 traffic encryption method and has a different configuration encryption mechanism than traditional PlugX.
• The malware infection chain employed in this campaign has not been publicly reported as used by Mustang Panda.

In addition to the targeting of entities related to the Catholic Church, Insikt Group also identified RedDelta targeting law enforcement and government entities in India and a government organization in Indonesia.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [PlugX](../tools/plugx.md) (used by 39 threat actors)
- [Poison Ivy](../tools/poison-ivy.md) (used by 25 threat actors)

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
- **[PlugX](../tools/plugx.md)**: used by **39** threat actors.
  Other groups using this tool:
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Barium](../actors/barium.md)
  - +30 more groups
- **[Poison Ivy](../tools/poison-ivy.md)**: used by **25** threat actors.
  Other groups using this tool:
  - [Anchor Panda, APT 14](../actors/anchor-panda-apt-14.md)
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 6](../actors/apt-6.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Bookworm](../actors/bookworm.md)
  - [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
  - [DragonOK](../actors/dragonok.md)
  - +16 more groups

## Related Groups
- None

## Operations
- {'date': '2020-08', 'activity': 'RedDelta Resumes Its Targeting of the Vatican and Hong Kong Catholic Diocese\nhttps://go.recordedfuture.com/hubfs/reports/cta-2020-0915.pdf'}
- {'date': '2020-09', 'activity': 'Following the Chinese National Day holiday in September, Proofpoint researchers observed a resumption of activity by the APT actor TA416.\nhttps://www.proofpoint.com/us/blog/threat-insight/ta416-goes-ground-and-returns-golang-plugx-malware-loader'}
- {'date': '2021-03', 'activity': 'Operation “Dianxun”\nOperation Diànxùn: Cyberespionage Campaign Targeting Telecommunication Companies\nhttps://www.mcafee.com/blogs/other-blogs/mcafee-labs/operation-dianxun-cyberespionage-campaign-targeting-telecommunication-companies/'}
- {'date': '2022-02', 'activity': 'Most recently on February 28, 2022, TA416 began using a compromised email address of a diplomat from a European NATO country to target a different country’s diplomatic offices. The targeted individual worked in refugee and migrant services.\nhttps://www.proofpoint.com/us/blog/threat-insight/good-bad-and-web-bug-ta416-increases-operational-tempo-against-european'}
- {'date': '2023-07', 'activity': 'Chinese State-Sponsored RedDelta Targeted Taiwan, Mongolia, and Southeast Asia with Adapted PlugX Infection Chain\nhttps://go.recordedfuture.com/hubfs/reports/cta-cn-2025-0109.pdf'}

## Countries
- China

## Sectors
- Government
- Law enforcement
- Telecommunications
- The Vatican and Catholic Church-related organizations

## References
- https://go.recordedfuture.com/hubfs/reports/cta-2020-0728.pdf

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `plugx`
- USES -> tool: `poison-ivy`
- RELATED_TO -> operation: `date-2020-08-activity-reddelta-resumes-its-targeting-of-the-vatican-and-hong-kong-c-40a3e88ddb75`
- RELATED_TO -> operation: `date-2020-09-activity-following-the-chinese-national-day-holiday-in-september-proof-458d67860424`
- RELATED_TO -> operation: `date-2021-03-activity-operation-dianxun-noperation-di-nx-n-cyberespionage-campaign-54c429027ced`
- RELATED_TO -> operation: `date-2022-02-activity-most-recently-on-february-28-2022-ta416-began-using-a-comprom-274e3d0008a3`
- RELATED_TO -> operation: `date-2023-07-activity-chinese-state-sponsored-reddelta-targeted-taiwan-mongolia-and-388e57a24021`
- TARGETS -> sector: `government`
- TARGETS -> sector: `law-enforcement`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `the-vatican-and-catholic-church-related-organizations`
- OPERATES_IN -> country: `china`

