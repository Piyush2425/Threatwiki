# Buhtrap, Ratopak Spider

## Aliases
- Buhtrap
- Ratopak Spider
- UAC-0008

## Description
(Group-IB) Buhtrap has been active since 2014, however their first attacks against financial institutions were only detected in August 2015. Earlier, the group had only focused on targeting banking clients. At the moment, the group is known to target Russian and Ukrainian banks.

From August 2015 to February 2016 Buhtrap managed to conduct 13 successful attacks against Russian banks for a total amount of 1.8 billion rubles ($25.7 mln). The number of successful attacks against Ukrainian banks has not been identified.

Buhtrap is the first hacker group using a network worm to infect the overall bank infrastructure that significantly increases the difficulty of removing all malicious functions from the network. As a result, banks have to shut down the whole infrastructure which provokes delay in servicing customers and additional losses.

Malicious programs intentionally scan for machines with an automated Bank-Customer system of the Central Bank of Russia (further referred to as BCS CBR). We have not identified incidents of attacks involving online money transfer systems, ATM machines or payment gates which are known to be of interest for other criminal groups.

Buhtrap has some infrastructure overlap with {{TA505, Graceful Spider, Gold Evergreen}}.

## Motivation
- Financial crime

## Known Tools
- [FlawedAmmyy](../tools/flawedammyy.md) (used by 6 threat actors)
- [NSIS](../tools/nsis.md) (used by 3 threat actors)
- [Buhtrap](../tools/buhtrap.md) (used by 1 threat actors)
- [Niteris EK](../tools/niteris-ek.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[FlawedAmmyy](../tools/flawedammyy.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
  - [Cobalt Group](../actors/cobalt-group.md)
  - [FIN11](../actors/fin11.md)
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
  - [TA505, Graceful Spider, Gold Evergreen](../actors/ta505-graceful-spider-gold-evergreen.md)
- **[NSIS](../tools/nsis.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Cobalt Group](../actors/cobalt-group.md)
  - [RATicate](../actors/raticate.md)
- **[Buhtrap](../tools/buhtrap.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Niteris EK](../tools/niteris-ek.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2014', 'activity': 'On October 20, 2014 we notified Group-IB Bot-Trek Intelligence subscribers about phishing emails which were sent from the info@beeline-mail.ru address with the subject “Invoice No 522375-ФЛОРЛ-14-115” (pic. 1). The beeline-mail.ru domain name was also registered on October 20, 2014.\nhttps://www.group-ib.com/brochures/gib-buhtrap-report.pdf'}
- {'date': '2015-10', 'activity': 'We noticed in late October that users visiting the Ammyy website to download the free version of its remote administrator software were being served a bundle containing not only the legitimate Remote Desktop Software Ammyy Admin, but also an NSIS (Nullsoft Scriptable Installation Software) installer ultimately intended to install the tools used by the Buhtrap gang to spy on and control their victims’ computers.\nhttps://www.welivesecurity.com/2015/11/11/operation-buhtrap-malware-distributed-via-ammyy-com/'}
- {'date': '2015-12', 'activity': 'In December 2015, employees from several Russian banks were targeted with spoofed emails, a common technique in attack campaigns. The emails were made to look like they were from the Central Bank of Russia and offered employment to their recipients. Instead of being an actual employment offer, the emails were an attempt to deliver Trojan.Ratopak onto the target’s computer.\nhttps://www.symantec.com/connect/blogs/russian-bank-employees-received-fake-job-offers-targeted-email-attack'}
- {'date': '2016-09', 'activity': 'Breach of the Russian boxing site allboxing[.].ru\nhttps://www.forcepoint.com/blog/security-labs/highly-evasive-code-injection-awaits-user-interaction-delivering-malware'}
- {'date': '2017', 'activity': 'Operation “TwoBee”\nBuhtrap resurfaced in the beginning of 2017 in the TwoBee campaign, where it served primarily as means of malware delivery. In March of last year, it hit the news (literally), spreading through several compromised major news outlets in whose main pages malicious actors implanted scripts. This scripts executed an exploit for Internet Explorer in visitor’s browsers.\nhttps://www.kaspersky.com/blog/financial-trojans-2019/25690/'}
- {'date': '2019-06', 'activity': 'Throughout our tracking, we’ve seen this group deploy its main backdoor as well as other tools against various victims, but June 2019 was the first time we saw the Buhtrap group use a zero-day exploit as part of a campaign. In that case, we observed Buhtrap using a local privilege escalation exploit, CVE-2019-1132, against one of its victims.\nhttps://www.welivesecurity.com/2019/07/11/buhtrap-zero-day-espionage-campaigns/'}

## Countries
- Russia

## Sectors
- Financial
- Government

## References
- https://www.group-ib.com/brochures/gib-buhtrap-report.pdf
- https://www.welivesecurity.com/2015/04/09/operation-buhtrap/

## Graph Relationships
- USES -> tool: `buhtrap`
- USES -> tool: `flawedammyy`
- USES -> tool: `niteris-ek`
- USES -> tool: `nsis`
- RELATED_TO -> operation: `date-2014-activity-on-october-20-2014-we-notified-group-ib-bot-trek-intelligence-su-5a1646ad6c43`
- RELATED_TO -> operation: `date-2015-10-activity-we-noticed-in-late-october-that-users-visiting-the-ammyy-webs-ca989f7b4d73`
- RELATED_TO -> operation: `date-2015-12-activity-in-december-2015-employees-from-several-russian-banks-were-ta-7f388e0389a9`
- RELATED_TO -> operation: `date-2016-09-activity-breach-of-the-russian-boxing-site-allboxing-ru-nhttps-www-for-aa14949482f0`
- RELATED_TO -> operation: `date-2017-activity-operation-twobee-nbuhtrap-resurfaced-in-the-beginning-of-2017-in-9e200f1b5d78`
- RELATED_TO -> operation: `date-2019-06-activity-throughout-our-tracking-we-ve-seen-this-group-deploy-its-main-68558c236d80`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `russia`

