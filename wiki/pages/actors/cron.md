# Cron

## Aliases
- None

## Description
(The Hacker News) Group-IB first learned of the Cron malware gang in March 2015, when the criminal gang was distributing the Cron Bot malware disguised as Viber and Google Play apps.

The Cron malware gang abused the popularity of SMS-banking services and distributed the malware onto victims' Android devices by setting up apps designed to mimic banks' official apps.

The gang even inserted the malware into fake mobile apps for popular pornography websites, such as PornHub.

After targeting customers of the Bank in Russia, where they were living in, the Cron gang planned to expand its operation by targeting customers of banks in various countries, including the US, the UK, Germany, France, Turkey, Singapore, and Australia.

In June 2016, the gang rented a piece of malware called 'Tiny.z' for $2,000 per month, designed to attack customers of Russian banks as well as international banks in Britain, Germany, France, the United States and Turkey, among other countries.

## Motivation
- Financial crime

## Known Tools
- [TinyZBot](../tools/tinyzbot.md) (used by 2 threat actors)
- [Catelites Bot](../tools/catelites-bot.md) (used by 1 threat actors)
- [CronBot](../tools/cronbot.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[TinyZBot](../tools/tinyzbot.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Cutting Kitten, TG-2889](../actors/cutting-kitten-tg-2889.md)
- **[Catelites Bot](../tools/catelites-bot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[CronBot](../tools/cronbot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2017-12', 'activity': 'New malware targets accounts at over 2,200 financial institutions\nhttps://blog.avast.com/new-version-of-mobile-malware-catelites-possibly-linked-to-cron-cyber-gang'}

## Countries
- Russia

## Sectors
- Financial

## References
- https://thehackernews.com/2017/05/cron-mobile-banking-malware.html
- http://blog.group-ib.com/cron

## Graph Relationships
- USES -> tool: `catelites-bot`
- USES -> tool: `cronbot`
- USES -> tool: `tinyzbot`
- RELATED_TO -> operation: `date-2017-12-activity-new-malware-targets-accounts-at-over-2-200-financial-institut-7ea33b63093a`
- TARGETS -> sector: `financial`
- OPERATES_IN -> country: `russia`

