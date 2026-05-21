# Mallard Spider

## Aliases
- Gold Lagoon

## Description
(The Hacker News) First documented in 2008, Qbot (aka QuakBot, QakBot, or Pinkslipbot) has evolved over the years from an information stealer to a 'Swiss Army knife' adept in delivering other kinds of malware, including Prolock ransomware, and even remotely connect to a target's Windows system to carry out banking transactions from the victim's IP address.

Attackers usually infect victims using phishing techniques to lure victims to websites that use exploits to inject Qbot via a dropper.

QakBot has been observed to be distributed by Emotet (operated by {{Mummy Spider, TA542}}).

## Motivation
- Financial crime
- Financial gain

## Known Tools
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [Egregor](../tools/egregor.md) (used by 2 threat actors)
- [ProLock](../tools/prolock.md) (used by 1 threat actors)
- [QakBot](../tools/qakbot.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Mimikatz](../tools/mimikatz.md)**: used by **62** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Boss Spider, Gold Lowell](../actors/boss-spider-gold-lowell.md)
  - +53 more groups
- **[Egregor](../tools/egregor.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TA2101, Maze Team](../actors/ta2101-maze-team.md)
- **[ProLock](../tools/prolock.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[QakBot](../tools/qakbot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2020-03', 'activity': 'PwndLocker Fixes Crypto Bug, Rebrands as ProLock Ransomware\nhttps://www.bleepingcomputer.com/news/security/pwndlocker-fixes-crypto-bug-rebrands-as-prolock-ransomware/'}
- {'date': '2020-03', 'activity': 'Ransomware Attack Renders LaSalle County Government Computers Unusable\nhttps://chicago.cbslocal.com/2020/03/04/ransomware-attack-renders-lasalle-county-government-computers-unusable/'}
- {'date': '2020-04', 'activity': 'QBot malware is back replacing IcedID in malspam campaigns\nhttps://www.bleepingcomputer.com/news/security/qbot-malware-is-back-replacing-icedid-in-malspam-campaigns/'}
- {'date': '2020-05', 'activity': 'FBI warns of ProLock ransomware decryptor not working properly\nhttps://www.bleepingcomputer.com/news/security/fbi-warns-of-prolock-ransomware-decryptor-not-working-properly/'}
- {'date': '2020-05', 'activity': 'Ransomware Hit ATM Giant Diebold Nixdorf\nhttps://krebsonsecurity.com/2020/05/ransomware-hit-atm-giant-diebold-nixdorf/'}
- {'date': '2020-05', 'activity': 'ProLock Ransomware teams up with QakBot trojan for network access\nhttps://www.bleepingcomputer.com/news/security/prolock-ransomware-teams-up-with-qakbot-trojan-for-network-access/'}
- {'date': '2020-08', 'activity': 'Qbot steals your email threads again to infect other victims\nhttps://www.bleepingcomputer.com/news/security/qbot-steals-your-email-threads-again-to-infect-other-victims/'}
- {'date': '2020-09', 'activity': 'FBI issues second alert about ProLock ransomware stealing data\nhttps://www.bleepingcomputer.com/news/security/fbi-issues-second-alert-about-prolock-ransomware-stealing-data/'}
- {'date': '2020-09', 'activity': 'ProLock ransomware increases payment demand and victim count\nhttps://www.bleepingcomputer.com/news/security/prolock-ransomware-increases-payment-demand-and-victim-count/'}
- {'date': '2020-10', 'activity': 'QBot uses Windows Defender Antivirus phishing bait to infect PCs\nhttps://www.bleepingcomputer.com/news/security/qbot-uses-windows-defender-antivirus-phishing-bait-to-infect-pcs/'}
- {'date': '2020-11', 'activity': 'QBot phishing lures victims using US election interference emails\nhttps://www.bleepingcomputer.com/news/security/qbot-phishing-lures-victims-using-us-election-interference-emails/'}
- {'date': '2020-11', 'activity': 'QBot partners with Egregor ransomware in bot-fueled attacks\nhttps://www.bleepingcomputer.com/news/security/qbot-partners-with-egregor-ransomware-in-bot-fueled-attacks/'}
- {'date': '2020-12', 'activity': 'Qbot malware switched to stealthy new Windows autostart method\nhttps://www.bleepingcomputer.com/news/security/qbot-malware-switched-to-stealthy-new-windows-autostart-method/'}

## Countries
- [Unknown]

## Sectors
- None

## References
- https://thehackernews.com/2020/08/qakbot-banking-trojan.html

## Graph Relationships
- USES -> tool: `egregor`
- USES -> tool: `mimikatz`
- USES -> tool: `prolock`
- USES -> tool: `qakbot`
- RELATED_TO -> operation: `date-2020-03-activity-pwndlocker-fixes-crypto-bug-rebrands-as-prolock-ransomware-nh-368b6bd224a4`
- RELATED_TO -> operation: `date-2020-03-activity-ransomware-attack-renders-lasalle-county-government-computers-828fa4586de5`
- RELATED_TO -> operation: `date-2020-04-activity-qbot-malware-is-back-replacing-icedid-in-malspam-campaigns-nh-7fc51843a2ea`
- RELATED_TO -> operation: `date-2020-05-activity-fbi-warns-of-prolock-ransomware-decryptor-not-working-properl-3ccdd4df08ac`
- RELATED_TO -> operation: `date-2020-05-activity-ransomware-hit-atm-giant-diebold-nixdorf-nhttps-krebsonsecuri-dd7c608f1ad2`
- RELATED_TO -> operation: `date-2020-05-activity-prolock-ransomware-teams-up-with-qakbot-trojan-for-network-ac-7ea0349fbe67`
- RELATED_TO -> operation: `date-2020-08-activity-qbot-steals-your-email-threads-again-to-infect-other-victims-07def39ba347`
- RELATED_TO -> operation: `date-2020-09-activity-fbi-issues-second-alert-about-prolock-ransomware-stealing-dat-f057fb71f777`
- RELATED_TO -> operation: `date-2020-09-activity-prolock-ransomware-increases-payment-demand-and-victim-count-7605c5e0bbfe`
- RELATED_TO -> operation: `date-2020-10-activity-qbot-uses-windows-defender-antivirus-phishing-bait-to-infect-5f94961beefb`
- RELATED_TO -> operation: `date-2020-11-activity-qbot-phishing-lures-victims-using-us-election-interference-em-bb240c6d636d`
- RELATED_TO -> operation: `date-2020-11-activity-qbot-partners-with-egregor-ransomware-in-bot-fueled-attacks-n-95704e99f9cd`
- RELATED_TO -> operation: `date-2020-12-activity-qbot-malware-switched-to-stealthy-new-windows-autostart-metho-3f0e56e653c5`
- OPERATES_IN -> country: `unknown`

