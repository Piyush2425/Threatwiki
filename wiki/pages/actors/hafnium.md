# Hafnium

## Aliases
- Silk Typhoon
- Red Dev 13
- Murky Panda
- G0125

## Description
(Microsoft) HAFNIUM primarily targets entities in the United States across a number of industry sectors, including infectious disease researchers, law firms, higher education institutions, defense contractors, policy think tanks, and NGOs.

HAFNIUM has previously compromised victims by exploiting vulnerabilities in internet-facing servers, and has used legitimate open-source frameworks, like Covenant, for command and control. Once they’ve gained access to a victim network, HAFNIUM typically exfiltrates data to file sharing sites like MEGA.

In campaigns unrelated to these vulnerabilities, Microsoft has observed HAFNIUM interacting with victim Office 365 tenants. While they are often unsuccessful in compromising customer accounts, this reconnaissance activity helps the adversary identify more details about their targets’ environments.

HAFNIUM operates primarily from leased virtual private servers (VPS) in the United States.

(Recorded Future) Coalition officials pinned the attacks on groups tracked as {{APT 31, Judgment Panda, Zirconium}} and {{Leviathan, APT 40, TEMP.Periscope}} by cybersecurity experts, according to a press release from the UK National Cyber Security Centre. Supporting statements were also issued by NATO, the UK government, the European Union Council, Australia, Japan, Canada, Latvia, Lithuania, Estonia, Slovenia, Finland, and Denmark.

## Motivation
- Information theft and espionage

## Known Tools
- [4-ms-exchange-0-days](../tools/4-ms-exchange-0-days.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[4-ms-exchange-0-days](../tools/4-ms-exchange-0-days.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2021-12', 'activity': 'Log4Shell attacks expand to nation-state groups from China, Iran, North Korea, and Turkey\nhttps://therecord.media/log4shell-attacks-expand-to-nation-state-groups-from-china-iran-north-korea-and-turkey/'}
- {'date': '2024 Late', 'activity': 'Silk Typhoon targeting IT supply chain\nhttps://www.microsoft.com/en-us/security/blog/2025/03/05/silk-typhoon-targeting-it-supply-chain/'}
- {'date': '2024-12', 'activity': 'US Treasury Department breached through remote support platform\nhttps://www.bleepingcomputer.com/news/security/us-treasury-department-breached-through-remote-support-platform/\nhttps://www.bleepingcomputer.com/news/security/us-treasury-hack-linked-to-silk-typhoon-chinese-state-hackers/'}
- {'date': '2025-01', 'activity': 'Treasury hackers also breached US foreign investments review office\nhttps://www.bleepingcomputer.com/news/security/treasury-hackers-also-breached-us-foreign-investments-review-office/'}

## Countries
- China

## Sectors
- None

## References
- https://www.microsoft.com/security/blog/2021/03/02/hafnium-targeting-exchange-servers/
- https://therecord.media/white-house-formally-blames-chinas-ministry-of-state-security-for-microsoft-exchange-hack/
- https://www.dropbox.com/s/dwiygk49pos4vqx/Whitepaper%204%20MS%20Exchange%200-days.pdf?dl=0
- https://www.sentinelone.com/labs/chinas-covert-capabilities-silk-spun-from-hafnium/

## Graph Relationships
- USES -> tool: `4-ms-exchange-0-days`
- RELATED_TO -> operation: `date-2021-12-activity-log4shell-attacks-expand-to-nation-state-groups-from-china-ir-45f78d4e9ed7`
- RELATED_TO -> operation: `date-2024-late-activity-silk-typhoon-targeting-it-supply-chain-nhttps-www-microsoft-8816cadc4d24`
- RELATED_TO -> operation: `date-2024-12-activity-us-treasury-department-breached-through-remote-support-platfo-013c6363664f`
- RELATED_TO -> operation: `date-2025-01-activity-treasury-hackers-also-breached-us-foreign-investments-review-b5870f122d0f`
- OPERATES_IN -> country: `china`

