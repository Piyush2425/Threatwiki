# Mummy Spider, TA542

## Aliases
- Mummy Spider
- TA542
- ATK 104
- Mealybug
- Gold Crestwood

## Description
(Crowdstrike) Mummy Spider is a criminal entity linked to the core development of the malware most commonly known as Emotet or Geodo. First observed in mid-2014, this malware shared code with the Bugat (aka Feodo) banking Trojan. However, Mummy Spider swiftly developed the malware’s capabilities to include an RSA key exchange for command and control (C2) communication and a modular architecture.

Mummy Spider does not follow typical criminal behavioral patterns. In particular, Mummy Spider usually conducts attacks for a few months before ceasing operations for a period of between three and 12 months, before returning with a new variant or version.

After a 10 month hiatus, Mummy Spider returned Emotet to operation in December 2016 but the latest variant is not deploying a banking Trojan module with web injects, it is currently acting as a ‘loader’ delivering other malware packages. The primary modules perform reconnaissance on victim machines, drop freeware tools for credential collection from web browsers and mail clients and a spam plugin for self-propagation. The malware is also issuing commands to download and execute other malware families such as the banking Trojans Dridex and Qakbot.

Mummy Spider advertised Emotet on underground forums until 2015, at which time it became private. Therefore, it is highly likely that Emotet is operated solely for use by Mummy Spider or with a small trusted group of customers.

Emotet has been observed to distribute BokBot ({{Lunar Spider}}), Dridex ({{Indrik Spider}}), DoppelPaymer ({{Doppel Spider}}), Zeus Panda ({{Bamboo Spider, TA544}}) and Trickbot ({{Wizard Spider, Gold Blackburn}}), as well as QakBot ({{Mallard Spider}}).

## Motivation
- Financial crime

## Known Tools
- [Emotet](../tools/emotet.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Emotet](../tools/emotet.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2017-08', 'activity': 'While the earlier variants of EMOTET primarily targeted the banking sector, our Smart Protection Network (SPN) data reveals that this time, the malware isn’t being picky about the industries it chooses to attack. The affected companies come from different industries, including manufacturing, food and beverage, and healthcare. Again, it is possible that due to the nature of its distribution, EMOTET now has a wider scope.\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/emotet-returns-starts-spreading-via-spam-botnet/'}
- {'date': '2018-10', 'activity': 'Emotet Awakens With New Campaign of Mass Email Exfiltration\nhttps://www.kryptoslogic.com/blog/2018/10/emotet-awakens-with-new-campaign-of-mass-email-exfiltration/'}
- {'date': '2018-11', 'activity': 'According to our telemetry, the latest Emotet activity was launched on November 5, 2018, following a period of low activity. Figure 1 shows a spike in the Emotet detection rate in the beginning of November 2018, as seen in our telemetry data.\nhttps://www.welivesecurity.com/2018/11/09/emotet-launches-major-new-spam-campaign/\nhttps://www.welivesecurity.com/2018/12/28/analysis-latest-emotet-propagation-campaign/'}
- {'date': '2018-11', 'activity': 'Secret Service Investigates Breach at U.S. Govt IT Contractor\nhttps://krebsonsecurity.com/2019/09/secret-service-investigates-breach-at-u-s-govt-it-contractor/'}
- {'date': '2019-01', 'activity': 'Between January 1, 2019, to May 1, 2019, threat actors conducted thousands of malicious email campaigns, hundreds of which were sent to Canadian organizations. While discussions of threats in this region often focus on “North America” generally or just the United States, nearly 100 campaigns during this period were either specifically targeted at Canadian organizations or were customized for Canadian audiences.\nhttps://www.proofpoint.com/us/threat-insight/post/beyond-north-america-threat-actors-target-canada-specifically'}
- {'date': '2019-04', 'activity': 'Beginning the morning of April 9th, the Emotet gang began utilizing what appears to be the stolen emails of their victims. It was noted back in October of 2018 that a new module was added that could steal the email content on a victim’s machine.\nhttps://cofense.com/emotet-gang-switches-highly-customized-templates-utilizing-stolen-email-content-victims/'}
- {'date': '2019-09', 'activity': 'Emotet is back after a summer break\nhttps://blog.talosintelligence.com/2019/09/emotet-is-back-after-summer-break.html\nhttps://threatpost.com/emotet-resurgence-continues-with-new-tactics-techniques-and-procedures/149914/'}
- {'date': '2019-12', 'activity': 'The city of Frankfurt, Germany, became the latest victim of Emotet after an infection forced it to close its IT network. But the financial center wasn’t the only area that was targeted by Emotet, as there were also incidents that occurred in Gießen and Bad Homburg, a town and a city north of Frankfurt, respectively, as well as in Freiburg, a city in southwest Germany.\nhttps://www.trendmicro.com/vinfo/us/security/news/cybercrime-and-digital-threats/emotet-attack-causes-shutdown-of-frankfurt-s-it-network'}
- {'date': '2020-01', 'activity': 'Threat actor group TA542, the group that’s behind Emotet, is back from their Christmas holiday. Based on past activity and what we’re seeing in just three days, one of the world’s most disruptive threats is back to work and everyone around the world should take note and implement steps to protect themselves.\nhttps://www.proofpoint.com/us/corporate-blog/post/emotet-returns-after-holiday-break-major-campaigns\nhttps://blog.talosintelligence.com/2020/01/stolen-emails-reflect-emotets-organic.html'}
- {'date': '2020-01', 'activity': 'Pretending to be the Permanent Mission of Norway, the Emotet operators performed a targeted phishing attack against email addresses associated with users at the United Nations.\nhttps://www.bleepingcomputer.com/news/security/united-nations-targeted-with-emotet-malware-phishing-attack/'}
- {'date': '2020-01', 'activity': 'EMOTET Uses Corona Virus Outbreak in New Spam Campaign\nhttps://www.trendmicro.com/vinfo/th/threat-encyclopedia/spam/3682/emotet-uses-corona-virus-outbreak-in-new-spam-campaign'}
- {'date': '2020-02', 'activity': 'Emotet Evolves With new Wi-Fi Spreader\nhttps://www.binarydefense.com/emotet-evolves-with-new-wi-fi-spreader/'}
- {'date': '2020-02', 'activity': 'Emotet SMiShing Uses Fake Bank Domains in Targeted Attacks, Payloads Hint at TrickBot Connection\nhttps://securityintelligence.com/posts/emotet-smishing-uses-fake-bank-domains-in-targeted-attacks-payloads-hint-at-trickbot-connection/'}
- {'date': '2020-03', 'activity': 'Emotet Wi-Fi Spreader Upgraded\nhttps://www.binarydefense.com/emotet-wi-fi-spreader-upgraded/'}
- {'date': '2020-06', 'activity': 'Emotet malware now steals your email attachments to attack contacts\nhttps://www.bleepingcomputer.com/news/security/emotet-malware-now-steals-your-email-attachments-to-attack-contacts/'}
- {'date': '2020-07', 'activity': 'It was never a question of “if” but “when”. After five months of absence, the dreaded Emotet has returned. Following several false alarms over the last few weeks, a spam campaign was first spotted on July 13 showing signs of a likely comeback.\nhttps://blog.malwarebytes.com/trojans/2020/07/long-dreaded-emotet-has-returned/'}
- {'date': '2020-07', 'activity': 'Researchers tracking Emotet botnet noticed that the malware started to push QakBot banking trojan at an unusually high rate, replacing the longtime TrickBot payload.\nhttps://www.bleepingcomputer.com/news/security/emotet-botnet-is-now-heavily-spreading-qakbot-malware/'}
- {'date': '2020-08', 'activity': 'Emotet malware strikes U.S. businesses with COVID-19 spam\nhttps://www.bleepingcomputer.com/news/security/emotet-malware-strikes-us-businesses-with-covid-19-spam/'}
- {'date': '2020-08', 'activity': 'Emotet strikes Quebec’s Department of Justice\nhttps://www.welivesecurity.com/2020/09/16/emotet-quebec-department-justice-eset/'}
- {'date': '2020-08', 'activity': 'Since August, CISA and MS-ISAC have seen a significant increase in malicious cyber actors targeting state and local governments with Emotet phishing emails.\nhttps://us-cert.cisa.gov/ncas/alerts/aa20-280a'}
- {'date': '2020-10', 'activity': "On October 1, 2020, we observed thousands of Emotet email messages with the subject “Team Blue Take Action” sent to hundreds of organizations in the US. The message body is taken directly from a page on the Democratic National Committee's website, with the addition of a line requesting that the recipient open the attached document.\nhttps://www.proofpoint.com/us/blog/threat-insight/emotet-makes-timely-adoption-political-and-elections-lures"}
- {'date': '2020-10', 'activity': 'New Emotet attacks use fake Windows Update lures\nhttps://www.zdnet.com/article/new-emotet-attacks-use-fake-windows-update-lures/'}
- {'date': '2020-12', 'activity': "Emotet malware hits Lithuania's National Public Health Center\nhttps://www.bleepingcomputer.com/news/security/emotet-malware-hits-lithuanias-national-public-health-center/"}
- {'date': '2021-11', 'activity': 'Emotet malware is back and rebuilding its botnet via TrickBot\nhttps://www.bleepingcomputer.com/news/security/emotet-malware-is-back-and-rebuilding-its-botnet-via-trickbot/'}
- {'date': '2021-12', 'activity': 'Emotet now drops Cobalt Strike, fast forwards ransomware attacks\nhttps://www.bleepingcomputer.com/news/security/emotet-now-drops-cobalt-strike-fast-forwards-ransomware-attacks/'}
- {'date': '2022-01', 'activity': 'Emotet Spam Abuses Unconventional IP Address Formats to Spread Malware\nhttps://www.trendmicro.com/en_us/research/22/a/emotet-spam-abuses-unconventional-ip-address-formats-spread-malware.html'}
- {'date': '2022-02', 'activity': 'New Emotet Infection Method\nhttps://unit42.paloaltonetworks.com/new-emotet-infection-method/'}
- {'date': '2022-03', 'activity': 'Emotet Targeting Japanese Organizations\nhttps://www.cybereason.com/blog/research/threat-alert-emotet-targeting-japanese-organizations'}
- {'date': '2022-03', 'activity': 'Emotet Spoofs IRS in Tax Season-Themed Phishing Email Campaign\nhttps://cofense.com/blog/emotet-spoofs-irs-in-tax-season/'}
- {'date': '2022-04', 'activity': 'Emotet modules and recent attacks\nhttps://securelist.com/emotet-modules-and-recent-attacks/106290/'}
- {'date': '2022-04', 'activity': 'Emotet botnet switches to 64-bit modules, increases activity\nhttps://www.bleepingcomputer.com/news/security/emotet-botnet-switches-to-64-bit-modules-increases-activity/'}
- {'date': '2022-04', 'activity': 'Emotet malware infects users again after fixing broken installer\nhttps://www.bleepingcomputer.com/news/security/emotet-malware-infects-users-again-after-fixing-broken-installer/'}
- {'date': '2022-04', 'activity': 'Emotet Tests New Delivery Techniques\nhttps://www.proofpoint.com/us/blog/threat-insight/emotet-tests-new-delivery-techniques'}
- {'date': '2022-04', 'activity': 'Emotet malware now installs via PowerShell in Windows shortcut files\nhttps://www.bleepingcomputer.com/news/security/emotet-malware-now-installs-via-powershell-in-windows-shortcut-files/'}
- {'date': '2022-06', 'activity': 'Emotet malware now steals credit cards from Google Chrome users\nhttps://www.bleepingcomputer.com/news/security/emotet-malware-now-steals-credit-cards-from-google-chrome-users/'}
- {'date': '2022-06', 'activity': 'Back From the Dead, Emotet Returns in 2022\nhttps://www.deepinstinct.com/blog/emotet-malware-returns-in-2022'}
- {'date': '2022-11', 'activity': 'Emotet botnet starts blasting malware again after 4 month break\nhttps://www.bleepingcomputer.com/news/security/emotet-botnet-starts-blasting-malware-again-after-4-month-break/\nhttps://blog.talosintelligence.com/emotet-coming-in-hot/'}

## Countries
- [Unknown]

## Sectors
- Defense
- Energy
- Financial
- Government
- Healthcare
- Manufacturing
- Retail
- Shipping and Logistics
- Utilities
- Technology

## References
- https://blog.trendmicro.com/trendlabs-security-intelligence/new-banking-malware-uses-network-sniffing-for-data-theft/
- https://documents.trendmicro.com/assets/white_papers/ExploringEmotetsActivities_Final.pdf
- https://www.crowdstrike.com/blog/meet-crowdstrikes-adversary-of-the-month-for-february-mummy-spider/
- https://www.proofpoint.com/us/threat-insight/post/threat-actor-profile-ta542-banker-malware-distribution-service
- https://www.malwarebytes.com/emotet/
- https://www.symantec.com/blogs/threat-intelligence/evolution-emotet-trojan-distributor
- https://securelist.com/the-banking-trojan-emotet-detailed-analysis/69560/

## Graph Relationships
- USES -> tool: `emotet`
- RELATED_TO -> operation: `date-2017-08-activity-while-the-earlier-variants-of-emotet-primarily-targeted-the-b-6c496bad2d26`
- RELATED_TO -> operation: `date-2018-10-activity-emotet-awakens-with-new-campaign-of-mass-email-exfiltration-n-fe5755b87cce`
- RELATED_TO -> operation: `date-2018-11-activity-according-to-our-telemetry-the-latest-emotet-activity-was-lau-dbfbeb5f3c41`
- RELATED_TO -> operation: `date-2018-11-activity-secret-service-investigates-breach-at-u-s-govt-it-contractor-62d2539c1f30`
- RELATED_TO -> operation: `date-2019-01-activity-between-january-1-2019-to-may-1-2019-threat-actors-conducted-ffd3050f3dd2`
- RELATED_TO -> operation: `date-2019-04-activity-beginning-the-morning-of-april-9th-the-emotet-gang-began-util-562aac66e19f`
- RELATED_TO -> operation: `date-2019-09-activity-emotet-is-back-after-a-summer-break-nhttps-blog-talosintellig-8df8215743b8`
- RELATED_TO -> operation: `date-2019-12-activity-the-city-of-frankfurt-germany-became-the-latest-victim-of-emo-f25055e86e7c`
- RELATED_TO -> operation: `date-2020-01-activity-threat-actor-group-ta542-the-group-that-s-behind-emotet-is-ba-dee01392d210`
- RELATED_TO -> operation: `date-2020-01-activity-pretending-to-be-the-permanent-mission-of-norway-the-emotet-o-917ab046199b`
- RELATED_TO -> operation: `date-2020-01-activity-emotet-uses-corona-virus-outbreak-in-new-spam-campaign-nhttps-50835d30d47f`
- RELATED_TO -> operation: `date-2020-02-activity-emotet-evolves-with-new-wi-fi-spreader-nhttps-www-binarydefen-90dc0585c655`
- RELATED_TO -> operation: `date-2020-02-activity-emotet-smishing-uses-fake-bank-domains-in-targeted-attacks-pa-45fcabcec775`
- RELATED_TO -> operation: `date-2020-03-activity-emotet-wi-fi-spreader-upgraded-nhttps-www-binarydefense-com-e-5079aa68ad7f`
- RELATED_TO -> operation: `date-2020-06-activity-emotet-malware-now-steals-your-email-attachments-to-attack-co-5bedecd5f6ee`
- RELATED_TO -> operation: `date-2020-07-activity-it-was-never-a-question-of-if-but-when-after-five-months-of-a-15592391162e`
- RELATED_TO -> operation: `date-2020-07-activity-researchers-tracking-emotet-botnet-noticed-that-the-malware-s-2703b68bd150`
- RELATED_TO -> operation: `date-2020-08-activity-emotet-malware-strikes-u-s-businesses-with-covid-19-spam-nhtt-403be059e4f9`
- RELATED_TO -> operation: `date-2020-08-activity-emotet-strikes-quebec-s-department-of-justice-nhttps-www-weli-02f3a9254003`
- RELATED_TO -> operation: `date-2020-08-activity-since-august-cisa-and-ms-isac-have-seen-a-significant-increas-33c79f9fa4d9`
- RELATED_TO -> operation: `date-2020-10-activity-on-october-1-2020-we-observed-thousands-of-emotet-email-messa-a6d75d146f8e`
- RELATED_TO -> operation: `date-2020-10-activity-new-emotet-attacks-use-fake-windows-update-lures-nhttps-www-z-111146c2ba32`
- RELATED_TO -> operation: `date-2020-12-activity-emotet-malware-hits-lithuania-s-national-public-health-center-f893ab3513f7`
- RELATED_TO -> operation: `date-2021-11-activity-emotet-malware-is-back-and-rebuilding-its-botnet-via-trickbot-de244ad2a866`
- RELATED_TO -> operation: `date-2021-12-activity-emotet-now-drops-cobalt-strike-fast-forwards-ransomware-attac-11c3f90c970e`
- RELATED_TO -> operation: `date-2022-01-activity-emotet-spam-abuses-unconventional-ip-address-formats-to-sprea-ba9e28afe4b0`
- RELATED_TO -> operation: `date-2022-02-activity-new-emotet-infection-method-nhttps-unit42-paloaltonetworks-co-653e234a7287`
- RELATED_TO -> operation: `date-2022-03-activity-emotet-targeting-japanese-organizations-nhttps-www-cybereason-f69053f8f4c9`
- RELATED_TO -> operation: `date-2022-03-activity-emotet-spoofs-irs-in-tax-season-themed-phishing-email-campaig-322fcfedf22e`
- RELATED_TO -> operation: `date-2022-04-activity-emotet-modules-and-recent-attacks-nhttps-securelist-com-emote-12f7d2ff1a60`
- RELATED_TO -> operation: `date-2022-04-activity-emotet-botnet-switches-to-64-bit-modules-increases-activity-n-a6daf989cbf8`
- RELATED_TO -> operation: `date-2022-04-activity-emotet-malware-infects-users-again-after-fixing-broken-instal-a8d2561379e2`
- RELATED_TO -> operation: `date-2022-04-activity-emotet-tests-new-delivery-techniques-nhttps-www-proofpoint-co-94d7f3727fe0`
- RELATED_TO -> operation: `date-2022-04-activity-emotet-malware-now-installs-via-powershell-in-windows-shortcu-1c93d4ff67cb`
- RELATED_TO -> operation: `date-2022-06-activity-emotet-malware-now-steals-credit-cards-from-google-chrome-use-532c31085408`
- RELATED_TO -> operation: `date-2022-06-activity-back-from-the-dead-emotet-returns-in-2022-nhttps-www-deepinst-f379d7bbcdf6`
- RELATED_TO -> operation: `date-2022-11-activity-emotet-botnet-starts-blasting-malware-again-after-4-month-bre-59aba3508479`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `retail`
- TARGETS -> sector: `shipping-and-logistics`
- TARGETS -> sector: `utilities`
- TARGETS -> sector: `technology`
- OPERATES_IN -> country: `unknown`

