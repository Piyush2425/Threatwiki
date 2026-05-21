# xHunt

## Aliases
- SectorD01
- Hive0081
- Cobalt Katana
- Hunter Serpens

## Description
(Palo Alto) Between May and June 2019, Unit 42 observed previously unknown tools used in the targeting of transportation and shipping organizations based in Kuwait.

The first known attack in this campaign targeted a Kuwait transportation and shipping company in which the actors installed a backdoor tool named Hisoka. Several custom tools were later downloaded to the system in order to carry out post-exploitation activities. All of these tools appear to have been created by the same developer. We were able to collect several variations of these tools including one dating back to July 2018.

The developer of the collected tools used character names from the anime series Hunter x Hunter, which is the basis for the campaign name “xHunt.” The names of the tools collected include backdoor tools Sakabota, Hisoka, Netero and Killua. These tools not only use HTTP for their command and control (C2) channels, but certain variants of these tools use DNS tunneling or emails to communicate with their C2 as well. While DNS tunneling as a C2 channel is fairly common, the specific method in which this group used email to facilitate C2 communications has not been observed by Unit 42 in quite some time. This method uses Exchange Web Services (EWS) and stolen credentials to create email “drafts” to communicate between the actor and the tool. In addition to the aforementioned backdoor tools, we also observed tools referred to as Gon and EYE, which provide the backdoor access and the ability to carry out post-exploitation activities.

## Motivation
- Information theft and espionage

## Known Tools
- [BumbleBee](../tools/bumblebee.md) (used by 1 threat actors)
- [CASHY200](../tools/cashy200.md) (used by 1 threat actors)
- [EYE](../tools/eye.md) (used by 1 threat actors)
- [Gon](../tools/gon.md) (used by 1 threat actors)
- [Hisoka](../tools/hisoka.md) (used by 1 threat actors)
- [Killua](../tools/killua.md) (used by 1 threat actors)
- [Netero](../tools/netero.md) (used by 1 threat actors)
- [Sakabota](../tools/sakabota.md) (used by 1 threat actors)
- [Snugy](../tools/snugy.md) (used by 1 threat actors)
- [TriFive](../tools/trifive.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[BumbleBee](../tools/bumblebee.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[CASHY200](../tools/cashy200.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[EYE](../tools/eye.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Gon](../tools/gon.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Hisoka](../tools/hisoka.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Killua](../tools/killua.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Netero](../tools/netero.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Sakabota](../tools/sakabota.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Snugy](../tools/snugy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TriFive](../tools/trifive.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2018-05', 'activity': 'On May 1 and June 3, 2018, we first saw executables that installed and executed CASHY200 PowerShell scripts\nhttps://unit42.paloaltonetworks.com/more-xhunt-new-powershell-backdoor-blocked-through-dns-tunnel-detection/'}
- {'date': '2019-08', 'activity': 'Newly Discovered Backdoors Using Deleted Email Drafts and DNS Tunneling for Command and Control\nhttps://unit42.paloaltonetworks.com/xhunt-campaign-backdoors/\nhttps://unit42.paloaltonetworks.com/bumblebee-webshell-xhunt-campaign/'}

## Countries
- Iran

## Sectors
- Shipping and Logistics

## References
- https://unit42.paloaltonetworks.com/xhunt-campaign-attacks-on-kuwait-shipping-and-transportation-organizations/

## Graph Relationships
- USES -> tool: `bumblebee`
- USES -> tool: `cashy200`
- USES -> tool: `gon`
- USES -> tool: `eye`
- USES -> tool: `hisoka`
- USES -> tool: `killua`
- USES -> tool: `netero`
- USES -> tool: `sakabota`
- USES -> tool: `snugy`
- USES -> tool: `trifive`
- RELATED_TO -> operation: `date-2018-05-activity-on-may-1-and-june-3-2018-we-first-saw-executables-that-instal-0f9dc9b16fe5`
- RELATED_TO -> operation: `date-2019-08-activity-newly-discovered-backdoors-using-deleted-email-drafts-and-dns-d03d7b58341a`
- TARGETS -> sector: `shipping-and-logistics`
- OPERATES_IN -> country: `iran`

