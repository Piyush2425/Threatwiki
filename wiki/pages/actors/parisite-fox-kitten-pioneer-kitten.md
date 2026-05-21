# Parisite, Fox Kitten, Pioneer Kitten

## Aliases
- Parisite
- Fox Kitten
- Pioneer Kitten
- Cobalt Foxglove
- Rubidium
- UNC757
- Lemon Sandstorm
- G0117

## Description
“This group has operated since at least 2017 based on infrastructure Dragos identified,” the report explained. “Parisite serves as the initial access group and enables further operations for {{APT 33, Elfin, Magnallium}}.”

(ClearSky) During the last quarter of 2019, ClearSky research team has uncovered a widespread Iranian offensive campaign which we call “Fox Kitten Campaign”; this campaign is being conducted in the last three years against dozens of companies and organizations in Israel and around the world. Though the campaign, the attackers succeeded in gaining access and persistent foothold in the networks of numerous companies and organizations from the IT,Telecommunication,Oil and Gas, Aviation, Government, and Security sectors around the world.

During our analysis, we have found an overlap, with medium-high probability, between this campaign’s infrastructure and the activity of an Iranian offensive group {{OilRig, APT 34, Helix Kitten, Chrysene}}. Additionally, we have identified, with medium probability, a connection between this campaign and the {{APT 33, Elfin, Magnallium}} and {{Chafer, APT 39}} groups.The campaign was first revealed by Dragos, named “Parisite”and attributed to APT33; we call the comprehensive campaign revealed in this report “Fox Kitten”.

The initial breach of the targeted organizations was performed, in most cases, by exploiting 1-day vulnerabilities in different VPN services such as: Pulse Secure VPN, Fortinet VPN, and Global Protect by Palo Alto Networks. Upon gaining foothold at the target, the attackers tried to maintain the access to the networks by opening a variety of communication tools, including opening RDP links over SSH tunneling, in order to camouflage and encrypt the communication with the targets. At the final stage, after successfully infiltrating the organization, the attackers have performed a routine process of identification, examination, and filtering of sensitive, valuable information from every targeted organization.The valuable information was sent back to the attackers for reconnaissance, espionage, or further infection of connected networks.

## Motivation
- Information theft and espionage

## Known Tools
- [FRP](../tools/frp.md) (used by 9 threat actors)
- [JuicyPotato](../tools/juicypotato.md) (used by 8 threat actors)
- [Plink](../tools/plink.md) (used by 6 threat actors)
- [Ngrok](../tools/ngrok.md) (used by 4 threat actors)
- [Invoke the Hash](../tools/invoke-the-hash.md) (used by 2 threat actors)
- [PuTTY](../tools/putty.md) (used by 2 threat actors)
- [Pay2Key](../tools/pay2key.md) (used by 1 threat actors)
- [Port.exe](../tools/port-exe.md) (used by 1 threat actors)
- [POWSSHNET](../tools/powsshnet.md) (used by 1 threat actors)
- [Serveo](../tools/serveo.md) (used by 1 threat actors)
- [SSHMinion](../tools/sshminion.md) (used by 1 threat actors)
- [STSRCheck](../tools/stsrcheck.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[FRP](../tools/frp.md)**: used by **9** threat actors.
  Other groups using this tool:
  - [ChamelGang](../actors/chamelgang.md)
  - [Dalbit](../actors/dalbit.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [LightBasin](../actors/lightbasin.md)
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
  - [TAG-38](../actors/tag-38.md)
  - [ToddyCat](../actors/toddycat.md)
  - [Volt Typhoon](../actors/volt-typhoon.md)
- **[JuicyPotato](../tools/juicypotato.md)**: used by **8** threat actors.
  Other groups using this tool:
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Dalbit](../actors/dalbit.md)
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Operation Silent Skimmer](../actors/operation-silent-skimmer.md)
  - [Sandworm Team, Iron Viking, Voodoo Bear](../actors/sandworm-team-iron-viking-voodoo-bear.md)
  - [Volatile Cedar](../actors/volatile-cedar.md)
- **[Plink](../tools/plink.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Gallium](../actors/gallium.md)
  - [HomeLand Justice](../actors/homeland-justice.md)
  - [Lazarus Group, Hidden Cobra, Labyrinth Chollima](../actors/lazarus-group-hidden-cobra-labyrinth-chollima.md)
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
- **[Ngrok](../tools/ngrok.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [OPERA1ER](../actors/opera1er.md)
  - [Scattered Spider](../actors/scattered-spider.md)
  - [ToddyCat](../actors/toddycat.md)
- **[Invoke the Hash](../tools/invoke-the-hash.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
- **[PuTTY](../tools/putty.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [GCMAN](../actors/gcman.md)
- **[Pay2Key](../tools/pay2key.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Port.exe](../tools/port-exe.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[POWSSHNET](../tools/powsshnet.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Serveo](../tools/serveo.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SSHMinion](../tools/sshminion.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[STSRCheck](../tools/stsrcheck.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2019 Late', 'activity': '“Fox Kitten” Campaign\nhttps://www.clearskysec.com/wp-content/uploads/2020/02/ClearSky-Fox-Kitten-Campaign-v1.pdf'}
- {'date': '2020-07', 'activity': 'In late July 2020, an actor assessed to be associated with PIONEER KITTEN was identified as advertising to sell access to compromised networks on an underground forum.\nhttps://www.crowdstrike.com/blog/who-is-pioneer-kitten/'}
- {'date': '2020-09', 'activity': 'This threat actor has been observed exploiting several publicly known Common Vulnerabilities and Exposures (CVEs) dealing with Pulse Secure virtual private network (VPN), Citrix NetScaler, and F5 vulnerabilities.\nhttps://us-cert.cisa.gov/ncas/alerts/aa20-259a'}
- {'date': '2020-11', 'activity': 'Pay2Kitten – Fox Kitten 2\nhttps://www.clearskysec.com/wp-content/uploads/2020/12/Pay2Kitten.pdf'}

## Countries
- Iran

## Sectors
- Aviation
- Chemical
- Energy
- Defense
- Engineering
- Financial
- Government
- Healthcare
- IT
- Media
- Manufacturing
- Oil and gas
- Retail
- Telecommunications

## References
- https://dragos.com/blog/industry-news/the-state-of-threats-to-electric-entities-in-north-america/
- https://threatpost.com/oil-and-gas-specialist-apt-pivots-to-u-s-power-plants/151699/
- https://www.clearskysec.com/wp-content/uploads/2020/02/ClearSky-Fox-Kitten-Campaign-v1.pdf
- https://www.crowdstrike.com/blog/who-is-pioneer-kitten/
- https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-241a
- https://censys.com/analysis-of-fox-kitten-infrastructure-reveals-unique-host-patterns-and-potentially-new-iocs/

## Graph Relationships
- USES -> tool: `frp`
- USES -> tool: `invoke-the-hash`
- USES -> tool: `juicypotato`
- USES -> tool: `ngrok`
- USES -> tool: `pay2key`
- USES -> tool: `port-exe`
- USES -> tool: `powsshnet`
- USES -> tool: `plink`
- USES -> tool: `putty`
- USES -> tool: `serveo`
- USES -> tool: `sshminion`
- USES -> tool: `stsrcheck`
- RELATED_TO -> operation: `date-2019-late-activity-fox-kitten-campaign-nhttps-www-clearskysec-com-wp-content-u-9efb96901738`
- RELATED_TO -> operation: `date-2020-07-activity-in-late-july-2020-an-actor-assessed-to-be-associated-with-pio-b6417a48e5c6`
- RELATED_TO -> operation: `date-2020-09-activity-this-threat-actor-has-been-observed-exploiting-several-public-b3926ff90d01`
- RELATED_TO -> operation: `date-2020-11-activity-pay2kitten-fox-kitten-2-nhttps-www-clearskysec-com-wp-content-34524efb0828`
- TARGETS -> sector: `aviation`
- TARGETS -> sector: `chemical`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `engineering`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `it`
- TARGETS -> sector: `media`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `oil-and-gas`
- TARGETS -> sector: `retail`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `iran`

