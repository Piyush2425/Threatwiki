# APT 12, Numbered Panda

## Aliases
- APT 12
- Numbered Panda
- CTG-8223
- Bronze Globe
- BeeBus
- Calc Team
- DynCALC
- DNSCalc
- Group 22
- Crimson Iron
- Hexagon Typhoon
- G0005

## Description
(CrowdStrike) Numbered Panda has a long list of high-profile victims and is known by a number of names including: DYNCALC, IXESHE, JOY RAT, APT-12, etc.  Numbered Panda has targeted a variety of victims including but not limited to media outlets, high-tech companies, and multiple governments. Numbered Panda has targeted organizations in time-sensitive operations such as the Fukushima Reactor Incident of 2011, likely filling intelligence gaps in the ground cleanup/mitigation operations.  Screen saver files, which are binary executables and PDF documents, are common Numbered Panda weaponization tactics.  One of the most interesting techniques that Numbered Panda likes to use is to dynamically calculate the Command and Control (C2) port by resolving a DNS.  This effectively helps Numbered Panda bypass egress filtering implemented to prevent unauthorized communications on some enterprises.  The malware will typically use two DNS names for communication: one is used for command and control; the other is used with an algorithm to calculate the port to communicate to.

## Motivation
- Information theft and espionage

## Known Tools
- [AUMLIB](../tools/aumlib.md) (used by 1 threat actors)
- [ETUMBOT](../tools/etumbot.md) (used by 1 threat actors)
- [IHEATE](../tools/iheate.md) (used by 1 threat actors)
- [IXESHE](../tools/ixeshe.md) (used by 1 threat actors)
- [RapidStealer](../tools/rapidstealer.md) (used by 1 threat actors)
- [THREEBYTE](../tools/threebyte.md) (used by 1 threat actors)
- [WaterSpout](../tools/waterspout.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[AUMLIB](../tools/aumlib.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ETUMBOT](../tools/etumbot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[IHEATE](../tools/iheate.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[IXESHE](../tools/ixeshe.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[RapidStealer](../tools/rapidstealer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[THREEBYTE](../tools/threebyte.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[WaterSpout](../tools/waterspout.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2009-07', 'activity': '“IXESHE” campaign\nTarget: East Asian governments, Taiwanese electronics manufacturers and a telecommunications company.\nhttp://www.trendmicro.com/cloud-content/us/pdfs/security-intelligence/white-papers/wp_ixeshe.pdf'}
- {'date': '2011-05', 'activity': '“AUMLIB” campaign\nhttps://www.fireeye.com/blog/threat-research/2013/08/survival-of-the-fittest-new-york-times-attackers-evolve-quickly.html'}
- {'date': '2011', 'activity': '“ETUMBOT” campaign\nTarget: Taiwan\nOnce the malicious file was downloaded and extracted by the victim, Etumbot uses a right-to-left override exploit to trick the victim to download the malware installer. According to Arbor Security, the “technique is a simple way for malware writers to disguise names of malicious files. A hidden Unicode character in the filename will reverse the order of the characters that follow it, so that a .scr binary file appears to be a .xls document, for example.”\nhttps://www.arbornetworks.com/blog/asert/wp-content/uploads/2014/06/ASERT-Threat-Intelligence-Brief-2014-07-Illuminating-Etumbot-APT.pdf'}
- {'date': '2012-10', 'activity': 'Breach of The New York Times\n“For the last four months, Chinese hackers have persistently attacked The New York Times, infiltrating its computer systems and getting passwords for its reporters and other employees.”\nThe attack occurred after the New York Times published a story about how the relatives of Wen Jiabao, the sixth Premier of the State Council of the People’s Republic of China, “accumulated a fortune worth several billion dollars through business dealings.” The computers used to launch the attack are believed to be the same university computers used by the Chinese military to attack United States military contractors.\nhttps://www.nytimes.com/2013/01/31/technology/chinese-hackers-infiltrate-new-york-times-computers.html?pagewanted=all'}
- {'date': '2012-10', 'activity': '“RIPTIDE” campaign\nSpear-phishing on Taiwanese Government'}
- {'date': '2014-08', 'activity': '“HIGHTIDE” campaign\nSpear-phishing on Taiwanese Government\nUses an updated version of ETUMBOT.'}
- {'date': '2014-08', 'activity': '“THREEBYTE” campaign\nSpear-phishing on Taiwanese Government'}
- {'date': '2014-08', 'activity': '“WATERSPOUT” campaign\nSpear-phishing on Taiwanese Government'}
- {'date': '2016-01', 'activity': 'IXESHE Derivative IHEATE Targets Users in America\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/ixeshe-derivative-iheate-targets-users-america/'}
- {'date': '2016-11', 'activity': '“CNACOM” campaign\nOn November 7, we spotted a malicious injection on the registration page of a major Taiwanese public service website. An iframe was injected into the footer of the page, which then loaded a unique landing page containing the CVE-2016-0189 exploit code.\nhttps://www.zscaler.com/blogs/research/cnacom-open-source-exploitation-strategic-web-compromise'}

## Countries
- China

## Sectors
- Defense
- Government
- High-Tech
- Media
- Telecommunications
- Electronics and journalists

## References
- https://www.crowdstrike.com/blog/whois-numbered-panda/
- https://www.fireeye.com/blog/threat-research/2014/09/darwins-favorite-apt-group-2.html
- https://en.wikipedia.org/wiki/Numbered_Panda

## Graph Relationships
- USES -> tool: `aumlib`
- USES -> tool: `etumbot`
- USES -> tool: `iheate`
- USES -> tool: `ixeshe`
- USES -> tool: `rapidstealer`
- USES -> tool: `threebyte`
- USES -> tool: `waterspout`
- RELATED_TO -> operation: `date-2009-07-activity-ixeshe-campaign-ntarget-east-asian-governments-taiwanese-elec-690c40d2abb4`
- RELATED_TO -> operation: `date-2011-05-activity-aumlib-campaign-nhttps-www-fireeye-com-blog-threat-research-2-b35eec9aff13`
- RELATED_TO -> operation: `date-2011-activity-etumbot-campaign-ntarget-taiwan-nonce-the-malicious-file-was-dow-82c1feaefb5b`
- RELATED_TO -> operation: `date-2012-10-activity-breach-of-the-new-york-times-n-for-the-last-four-months-chine-aa07bcbd6605`
- RELATED_TO -> operation: `date-2012-10-activity-riptide-campaign-nspear-phishing-on-taiwanese-government`
- RELATED_TO -> operation: `date-2014-08-activity-hightide-campaign-nspear-phishing-on-taiwanese-government-nus-14af917ce8fa`
- RELATED_TO -> operation: `date-2014-08-activity-threebyte-campaign-nspear-phishing-on-taiwanese-government`
- RELATED_TO -> operation: `date-2014-08-activity-waterspout-campaign-nspear-phishing-on-taiwanese-government`
- RELATED_TO -> operation: `date-2016-01-activity-ixeshe-derivative-iheate-targets-users-in-america-nhttps-blog-30f5a5d0a672`
- RELATED_TO -> operation: `date-2016-11-activity-cnacom-campaign-non-november-7-we-spotted-a-malicious-injecti-583a7e2a7e67`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- TARGETS -> sector: `high-tech`
- TARGETS -> sector: `media`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `electronics-and-journalists`
- OPERATES_IN -> country: `china`

