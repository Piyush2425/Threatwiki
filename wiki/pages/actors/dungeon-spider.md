# Dungeon Spider

## Aliases
- None

## Description
(CrowdStrike) Dungeon Spider is a criminal group operating the ransomware most commonly known as Locky, which has been active since February 2016 and was last observed in late 2017. Locky is a ransomware tool that encrypts files using a combination of cryptographic algorithms: RSA with a key size of 2,048 bits, and AES with a key size of 128 bits. Locky targets a large number of file extensions and is able to encrypt data on shared network drives. In an attempt to further impact victims and prevent file recovery, Locky deletes all of the Shadow Volume Copies on the machine.

Dungeon Spider primarily relies on broad spam campaigns with malicious attachments for distribution. Locky is the community/industry name associated with this actor.

Locky has been observed to be distributed via Necurs (operated by {{Monty Spider}}).

## Motivation
- Financial gain

## Known Tools
- [Locky](../tools/locky.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[Locky](../tools/locky.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TA505, Graceful Spider, Gold Evergreen](../actors/ta505-graceful-spider-gold-evergreen.md)

## Related Groups
- None

## Operations
- {'date': '2016-02', 'activity': 'A cyberattack launched against the Hollywood Presbyterian Medical Center has forced staff to declare an “internal emergency” and left employees unable to access patient files.\nhttps://www.zdnet.com/article/hollywood-hospital-becomes-ransomware-victim/'}
- {'date': '2016-02', 'activity': 'A red marquee bannered on the homepage of the Methodist Hospital in Henderson, Kentucky announced a cyberattack that successfully penetrated their networks, prompting it to operate under an “internal state of emergency”.\nhttps://www.trendmicro.com/vinfo/us/security/news/cyber-attacks/locky-ransomware-strain-led-kentucky-hospital-to-an-internal-state-of-emergency'}
- {'date': '2016-04', 'activity': 'Japanese Trends in the Aggressive Activity of the “Locky” Ransomware\nhttps://www.fortinet.com/blog/threat-research/japanese-trends-in-the-aggressive-activity-of-the-locky-ransomware.html'}
- {'date': '2016-06', 'activity': 'Locky Ransomware Hides Under Multiple Obfuscated Layers of JavaScript\nhttps://www.mcafee.com/blogs/other-blogs/mcafee-labs/locky-ransomware-hides-under-multiple-obfuscated-layers-of-javascript/'}
- {'date': '2016-08', 'activity': 'Locky Ransomware Distributed Via DOCM Attachments in Latest Email Campaigns\nhttps://www.fireeye.com/blog/threat-research/2016/08/locky_ransomwaredis.html'}
- {'date': '2017-01', 'activity': 'Without Necurs, Locky Struggles\nhttps://blog.talosintelligence.com/2017/01/locky-struggles.html'}
- {'date': '2017-04', 'activity': 'Now, cybercriminals are using PDFs instead of Word documents to deliver Locky ransomware.\nhttps://www.vadesecure.com/en/locky-malware-comeback/'}
- {'date': '2017-08', 'activity': 'New Locky Ransomware Phishing Attacks Beat Machine Learning Tools\nhttps://www.darkreading.com/attacks-breaches/new-locky-ransomware-phishing-attacks-beat-machine-learning-tools/d/d-id/1330010'}
- {'date': '2017-08', 'activity': 'Locky Ransomware switches to the Lukitus extension for Encrypted Files\nhttps://www.bleepingcomputer.com/news/security/locky-ransomware-switches-to-the-lukitus-extension-for-encrypted-files/'}
- {'date': '2017-09', 'activity': 'Locky ransomware strikes at Amazon\nhttps://www.pandasecurity.com/mediacenter/malware/locky-ransomware-strikes-amazon/'}
- {'date': '2017-11', 'activity': 'The most recent change for Locky came as one of the most popular ways to spread malware: spear phishing emails.\nhttps://threatvector.cylance.com/en_us/home/threat-spotlight-locky-ransomware.html'}
- {'date': '2018-02', 'activity': 'Locky Ransomware Is Back in a Big Way\nhttps://shadownet.co.za/2019/07/01/locky-ransomware-is-back-in-a-big-way/'}

## Countries
- Russia

## Sectors
- None

## References
- https://www.crowdstrike.com/blog/meet-crowdstrikes-adversary-of-the-month-for-october-dungeon-spider/
- https://www.proofpoint.com/us/threat-insight/post/Dridex-Actors-Get-In-the-Ransomware-Game-With-Locky
- https://securelist.com/locky-the-encryptor-taking-the-world-by-storm/74398/
- https://en.wikipedia.org/wiki/Locky

## Graph Relationships
- USES -> tool: `locky`
- RELATED_TO -> operation: `date-2016-02-activity-a-cyberattack-launched-against-the-hollywood-presbyterian-med-5ed9afafaeb3`
- RELATED_TO -> operation: `date-2016-02-activity-a-red-marquee-bannered-on-the-homepage-of-the-methodist-hospi-a3888c7a89fa`
- RELATED_TO -> operation: `date-2016-04-activity-japanese-trends-in-the-aggressive-activity-of-the-locky-ranso-9af701838631`
- RELATED_TO -> operation: `date-2016-06-activity-locky-ransomware-hides-under-multiple-obfuscated-layers-of-ja-75e254a7806d`
- RELATED_TO -> operation: `date-2016-08-activity-locky-ransomware-distributed-via-docm-attachments-in-latest-e-f73154411bdf`
- RELATED_TO -> operation: `date-2017-01-activity-without-necurs-locky-struggles-nhttps-blog-talosintelligence-dd30cb00d8a5`
- RELATED_TO -> operation: `date-2017-04-activity-now-cybercriminals-are-using-pdfs-instead-of-word-documents-t-da241f4b951f`
- RELATED_TO -> operation: `date-2017-08-activity-new-locky-ransomware-phishing-attacks-beat-machine-learning-t-c8cc26c585e0`
- RELATED_TO -> operation: `date-2017-08-activity-locky-ransomware-switches-to-the-lukitus-extension-for-encryp-4e51bbe9dc39`
- RELATED_TO -> operation: `date-2017-09-activity-locky-ransomware-strikes-at-amazon-nhttps-www-pandasecurity-c-fc5e26c3ecae`
- RELATED_TO -> operation: `date-2017-11-activity-the-most-recent-change-for-locky-came-as-one-of-the-most-popu-f93f7b51239e`
- RELATED_TO -> operation: `date-2018-02-activity-locky-ransomware-is-back-in-a-big-way-nhttps-shadownet-co-za-2421f3626265`
- OPERATES_IN -> country: `russia`

