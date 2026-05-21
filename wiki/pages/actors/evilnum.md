# Evilnum

## Aliases
- Jointworm
- TA4563
- G0120

## Description
(Palo Alto) We witnessed attacks targeting the financial technology (FinTech) sector, primarily focused on organizations based in Israel. While researching these attacks, we discovered a possible relationship between Cardinal RAT and another malware family named EVILNUM. EVILNUM is a JavaScript-based malware family that is used in attacks against similar organizations.

There is overlap between this group and {{Deceptikons, DeathStalker}}.

## Motivation
- Information theft and espionage

## Known Tools
- [LaZagne](../tools/lazagne.md) (used by 15 threat actors)
- [More_eggs](../tools/more-eggs.md) (used by 4 threat actors)
- [MailPassView](../tools/mailpassview.md) (used by 3 threat actors)
- [TerraStealer](../tools/terrastealer.md) (used by 3 threat actors)
- [ChromeCookiesView](../tools/chromecookiesview.md) (used by 2 threat actors)
- [Evilnum](../tools/evilnum.md) (used by 2 threat actors)
- [TerraPreter](../tools/terrapreter.md) (used by 2 threat actors)
- [TerraTV](../tools/terratv.md) (used by 2 threat actors)
- [Bypass-UAC](../tools/bypass-uac.md) (used by 1 threat actors)
- [Cardinal RAT](../tools/cardinal-rat.md) (used by 1 threat actors)
- [IronPython](../tools/ironpython.md) (used by 1 threat actors)
- [ProduKey](../tools/produkey.md) (used by 1 threat actors)
- [PyVil RAT](../tools/pyvil-rat.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[LaZagne](../tools/lazagne.md)**: used by **15** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Gallium](../actors/gallium.md)
  - [Gangnam Industrial Style](../actors/gangnam-industrial-style.md)
  - [IAmTheKing](../actors/iamtheking.md)
  - [Leafminer, Raspite](../actors/leafminer-raspite.md)
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
  - +6 more groups
- **[More_eggs](../tools/more-eggs.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Cobalt Group](../actors/cobalt-group.md)
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
  - [Venom Spider, Golden Chickens](../actors/venom-spider-golden-chickens.md)
- **[MailPassView](../tools/mailpassview.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Kimsuky, Velvet Chollima](../actors/kimsuky-velvet-chollima.md)
  - [XDSpy](../actors/xdspy.md)
- **[TerraStealer](../tools/terrastealer.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
  - [Venom Spider, Golden Chickens](../actors/venom-spider-golden-chickens.md)
- **[ChromeCookiesView](../tools/chromecookiesview.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
- **[Evilnum](../tools/evilnum.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Deceptikons, DeathStalker](../actors/deceptikons-deathstalker.md)
- **[TerraPreter](../tools/terrapreter.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Venom Spider, Golden Chickens](../actors/venom-spider-golden-chickens.md)
- **[TerraTV](../tools/terratv.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Venom Spider, Golden Chickens](../actors/venom-spider-golden-chickens.md)
- **[Bypass-UAC](../tools/bypass-uac.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Cardinal RAT](../tools/cardinal-rat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[IronPython](../tools/ironpython.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ProduKey](../tools/produkey.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PyVil RAT](../tools/pyvil-rat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2020-05', 'activity': 'Operation “Phantom in the [Command] Shell”\nPrevailion’s Tailored Intelligence Team has detected two new criminal campaigns targeting the global financial industry with the EVILNUM malware, one of which became active on May 3rd 2020.\nhttps://blog.prevailion.com/2020/05/phantom-in-command-shell5.html'}
- {'date': '2020-08', 'activity': 'In recent weeks, the Nocturnus team has observed new activity by the group, including several notable changes from tactics observed previously.\nhttps://www.cybereason.com/blog/no-rest-for-the-wicked-evilnum-unleashes-pyvil-rat'}
- {'date': '2021-12', 'activity': 'Buy, Sell, Steal, EvilNum Targets Cryptocurrency, Forex, Commodities\nhttps://www.proofpoint.com/us/blog/threat-insight/buy-sell-steal-evilnum-targets-cryptocurrency-forex-commodities'}
- {'date': '2022', 'activity': 'Return of the Evilnum APT with updated TTPs and new targets\nhttps://www.zscaler.com/blogs/security-research/return-evilnum-apt-updated-ttps-and-new-targets'}

## Countries
- [Unknown]

## Sectors
- Financial
- Government

## References
- https://unit42.paloaltonetworks.com/cardinal-rat-sins-again-targets-israeli-fin-tech-firms/
- https://www.welivesecurity.com/2020/07/09/more-evil-deep-look-evilnum-toolset/
- https://github.com/eset/malware-ioc/tree/master/evilnum
- https://symantec.broadcom.com/hubfs/SED-Threats-Financial-Sector.pdf

## Graph Relationships
- USES -> tool: `bypass-uac`
- USES -> tool: `cardinal-rat`
- USES -> tool: `chromecookiesview`
- USES -> tool: `evilnum`
- USES -> tool: `ironpython`
- USES -> tool: `lazagne`
- USES -> tool: `mailpassview`
- USES -> tool: `more-eggs`
- USES -> tool: `produkey`
- USES -> tool: `pyvil-rat`
- USES -> tool: `terrapreter`
- USES -> tool: `terrastealer`
- USES -> tool: `terratv`
- RELATED_TO -> operation: `date-2020-05-activity-operation-phantom-in-the-command-shell-nprevailion-s-tailored-cd48466adfa0`
- RELATED_TO -> operation: `date-2020-08-activity-in-recent-weeks-the-nocturnus-team-has-observed-new-activity-b0a16aecf1c4`
- RELATED_TO -> operation: `date-2021-12-activity-buy-sell-steal-evilnum-targets-cryptocurrency-forex-commoditi-84f36991f150`
- RELATED_TO -> operation: `date-2022-activity-return-of-the-evilnum-apt-with-updated-ttps-and-new-targets-nhtt-b613b36ef51d`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `unknown`

