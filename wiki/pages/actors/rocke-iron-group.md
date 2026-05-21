# Rocke, Iron Group

## Aliases
- Rocke
- Iron Group
- Aged Libra
- G0106

## Description
(Talos) This threat actor initially came to our attention in April 2018, leveraging both Western and Chinese Git repositories to deliver malware to honeypot systems vulnerable to an Apache Struts vulnerability.

In late July, we became aware that the same actor was engaged in another similar campaign. Through our investigation into this new campaign, we were able to uncover more details about the actor.

## Motivation
- Financial gain

## Known Tools
- [Godlua](../tools/godlua.md) (used by 1 threat actors)
- [Kerberods](../tools/kerberods.md) (used by 1 threat actors)
- [LSD](../tools/lsd.md) (used by 1 threat actors)
- [Pro-Ocean](../tools/pro-ocean.md) (used by 1 threat actors)
- [several-0-day-vulnerabilities](../tools/several-0-day-vulnerabilities.md) (used by 1 threat actors)
- [Xbash](../tools/xbash.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Godlua](../tools/godlua.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Kerberods](../tools/kerberods.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[LSD](../tools/lsd.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Pro-Ocean](../tools/pro-ocean.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[several-0-day-vulnerabilities](../tools/several-0-day-vulnerabilities.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Xbash](../tools/xbash.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2018-04', 'activity': 'This threat actor initially came to our attention in April 2018, leveraging both Western and Chinese Git repositories to deliver malware to honeypot systems vulnerable to an Apache Struts vulnerability.\nhttps://blog.talosintelligence.com/2018/08/rocke-champion-of-monero-miners.html'}
- {'date': '2018-12', 'activity': 'By analyzing NetFlow data from December 2018 to June 16, 2019, we found that 28.1% of the cloud environments we surveyed had at least one fully established network connection with at least one known Rocke command-and-control (C2) domain. Several of those organizations maintained near daily connections. Meanwhile, 20% of the organizations maintained hourly heartbeats consistent with Rocke tactics, techniques, and procedures (TTPs).\nhttps://unit42.paloaltonetworks.com/rockein-the-netflow/'}
- {'date': '2019-01', 'activity': 'Palo Alto Networks Unit 42 recently captured and investigated new samples of the Linux coin mining malware used by the Rocke group. The family was suspected to be developed by the Iron cybercrime group and it’s also associated with the Xbash malware we reported on in September of 2018. The threat actor Rocke was originally revealed by Talos in August of 2018 and many remarkable behaviors were disclosed in their blog post. The samples described in this report were collected in October of 2018, and since that time the command and control servers they use have been shut down.\nhttps://unit42.paloaltonetworks.com/malware-used-by-rocke-group-evolves-to-evade-detection-by-cloud-security-products/'}
- {'date': '2019-05', 'activity': '{{Pacha Group}} Competing against Rocke Group for Cryptocurrency Mining Foothold on the Cloud\nhttps://www.intezer.com/blog-technical-analysis-cryptocurrency-mining-war-on-the-cloud/'}
- {'date': '2019-05', 'activity': 'Over the past month we have seen new features constantly being added to the malware. For instance, in their latest major update, they have added a function that exploits systems running the software development automation server Jenkins to increase their chance of infecting more systems, thereby generating more profits. In addition, they have also evolved their malware by adding new attack stages, as well as new redundancies in its multi-component execution to make it more dynamic and flexible.\nhttps://www.fortinet.com/blog/threat-research/rocke-variant-ready-to-box-mining-challengers.html'}
- {'date': '2019 Summer', 'activity': 'Rocke, a China-based cryptomining threat actor, has changed its Command and Control (C2) infrastructure away from Pastebin to a self-hosted solution during the summer of 2019.\nhttps://www.anomali.com/blog/illicit-cryptomining-threat-actor-rocke-changes-tactics-now-more-difficult-to-detect#When:14:00:00Z'}
- {'date': '2021-01', 'activity': 'Pro-Ocean: Rocke Group’s New Cryptojacking Malware\nhttps://unit42.paloaltonetworks.com/pro-ocean-rocke-groups-new-cryptojacking-malware/'}
- {'date': '2021-04', 'activity': 'Rocke Group Actively Targeting the Cloud: Wants Your SSH Keys\nhttps://www.intezer.com/blog/cloud-security/rocke-group-actively-targeting-the-cloud-wants-your-ssh-keys/'}

## Countries
- China

## Sectors
- None

## References
- https://redcanary.com/blog/rocke-cryptominer/

## Graph Relationships
- USES -> tool: `godlua`
- USES -> tool: `kerberods`
- USES -> tool: `lsd`
- USES -> tool: `pro-ocean`
- USES -> tool: `xbash`
- USES -> tool: `several-0-day-vulnerabilities`
- RELATED_TO -> operation: `date-2018-04-activity-this-threat-actor-initially-came-to-our-attention-in-april-20-74c130c5f076`
- RELATED_TO -> operation: `date-2018-12-activity-by-analyzing-netflow-data-from-december-2018-to-june-16-2019-78a614d57675`
- RELATED_TO -> operation: `date-2019-01-activity-palo-alto-networks-unit-42-recently-captured-and-investigated-36478da4afdf`
- RELATED_TO -> operation: `date-2019-05-activity-pacha-group-competing-against-rocke-group-for-cryptocurrency-6f26e7eee639`
- RELATED_TO -> operation: `date-2019-05-activity-over-the-past-month-we-have-seen-new-features-constantly-bein-9b6a88697b91`
- RELATED_TO -> operation: `date-2019-summer-activity-rocke-a-china-based-cryptomining-threat-actor-has-changed-386365b3153b`
- RELATED_TO -> operation: `date-2021-01-activity-pro-ocean-rocke-group-s-new-cryptojacking-malware-nhttps-unit-0616a0c4474c`
- RELATED_TO -> operation: `date-2021-04-activity-rocke-group-actively-targeting-the-cloud-wants-your-ssh-keys-4330e9e961cd`
- OPERATES_IN -> country: `china`

