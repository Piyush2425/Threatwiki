# DragonOK

## Aliases
- Bronze Overbrook
- Shallow Taurus
- G0017

## Description
DragonOK is a threat group that has targeted Japanese organizations with phishing emails. Due to overlapping TTPs, including similar custom tools, DragonOK is thought to have a direct or indirect relationship with the threat group {{Moafee}}. It is known to use a variety of malware, including Sysget/HelloBridge, PlugX, Poison Ivy, FormerFirstRat, NFlog, and NewCT.

Kaspersky also found relations between this group and {{Rancor}}.

## Motivation
- Information theft and espionage

## Known Tools
- [PlugX](../tools/plugx.md) (used by 39 threat actors)
- [Poison Ivy](../tools/poison-ivy.md) (used by 25 threat actors)
- [HTran](../tools/htran.md) (used by 10 threat actors)
- [FormerFirstRAT](../tools/formerfirstrat.md) (used by 5 threat actors)
- [Mongall](../tools/mongall.md) (used by 3 threat actors)
- [IsSpace](../tools/isspace.md) (used by 2 threat actors)
- [KHRAT](../tools/khrat.md) (used by 2 threat actors)
- [NFlog](../tools/nflog.md) (used by 2 threat actors)
- [TidePool](../tools/tidepool.md) (used by 2 threat actors)
- [NewCT](../tools/newct.md) (used by 1 threat actors)
- [Rambo](../tools/rambo.md) (used by 1 threat actors)
- [SysGet](../tools/sysget.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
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
  - [Dust Storm](../actors/dust-storm.md)
  - +16 more groups
- **[HTran](../tools/htran.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [Dalbit](../actors/dalbit.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Gallium](../actors/gallium.md)
  - [Moafee](../actors/moafee.md)
  - [Operation Diplomatic Specter](../actors/operation-diplomatic-specter.md)
  - [Scarlet Mimic](../actors/scarlet-mimic.md)
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
  - +1 more groups
- **[FormerFirstRAT](../tools/formerfirstrat.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [Bookworm](../actors/bookworm.md)
  - [RedAlpha](../actors/redalpha.md)
  - [Samurai Panda](../actors/samurai-panda.md)
  - [Turbine Panda, APT 26, Shell Crew, WebMasters, KungFu Kittens](../actors/turbine-panda-apt-26-shell-crew-webmasters-kungfu-kittens.md)
- **[Mongall](../tools/mongall.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Aoqin Dragon](../actors/aoqin-dragon.md)
  - [Moafee](../actors/moafee.md)
- **[IsSpace](../tools/isspace.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Samurai Panda](../actors/samurai-panda.md)
- **[KHRAT](../tools/khrat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Rancor](../actors/rancor.md)
- **[NFlog](../tools/nflog.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Moafee](../actors/moafee.md)
- **[TidePool](../tools/tidepool.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
- **[NewCT](../tools/newct.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Rambo](../tools/rambo.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SysGet](../tools/sysget.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2015-01', 'activity': 'This campaign involved five separate phishing attacks, each carrying a different variant of Sysget malware, also known as HelloBridge. The malware was included as an attachment intended to trick the user into opening the malware.\nAll five phishing campaigns targeted a Japanese manufacturing firm over the course of two months, but the final campaign also targeted a separate Japanese high-tech organization.\nhttps://unit42.paloaltonetworks.com/unit-42-identifies-new-dragonok-backdoor-malware-deployed-against-japanese-targets/'}
- {'date': '2016', 'activity': 'In recent months, Unit 42 has observed a number of attacks that we attribute to this group. Multiple new variants of the previously discussed sysget malware family have been observed in use by DragonOK. Sysget malware was delivered both directly via phishing emails, as well as in Rich Text Format (RTF) documents exploiting the CVE-2015-1641 vulnerability that in turn leveraged a very unique shellcode.\nhttps://unit42.paloaltonetworks.com/unit42-dragonok-updates-toolset-targets-multiple-geographic-regions/'}
- {'date': '2017-01', 'activity': 'Cybersecurity expert Niklas Femerstrand in an email yesterday pointed out that while servers in several different countries appear to be the origin the attack, it has been linked to the DragonOK campaign.\n“The DragonOK campaign has previously [in 2014] targeted organizations in Taiwan, Japan, Tibet and Russia, and political organizations in Cambodia since at least January, 2017,” he wrote, adding that there are “strong indications” the campaign is “an operation funded by China”.\nhttps://www.phnompenhpost.com/national/kingdom-targeted-new-malware'}

## Countries
- China

## Sectors
- High-Tech
- Manufacturing

## References
- https://www.fireeye.com/content/dam/fireeye-www/global/en/current-threats/pdfs/wp-operation-quantum-entanglement.pdf

## Graph Relationships
- USES -> tool: `formerfirstrat`
- USES -> tool: `htran`
- USES -> tool: `isspace`
- USES -> tool: `khrat`
- USES -> tool: `mongall`
- USES -> tool: `newct`
- USES -> tool: `nflog`
- USES -> tool: `plugx`
- USES -> tool: `poison-ivy`
- USES -> tool: `rambo`
- USES -> tool: `sysget`
- USES -> tool: `tidepool`
- RELATED_TO -> operation: `date-2015-01-activity-this-campaign-involved-five-separate-phishing-attacks-each-ca-18b9f908f830`
- RELATED_TO -> operation: `date-2016-activity-in-recent-months-unit-42-has-observed-a-number-of-attacks-that-w-4714e673d000`
- RELATED_TO -> operation: `date-2017-01-activity-cybersecurity-expert-niklas-femerstrand-in-an-email-yesterday-a43d66e33003`
- TARGETS -> sector: `high-tech`
- TARGETS -> sector: `manufacturing`
- OPERATES_IN -> country: `china`

