# APT 5, Keyhole Panda

## Aliases
- APT 5
- Keyhole Panda
- TEMP.Bottle
- Bronze Fleetwood
- TG-2754
- Poisoned Flight
- Manganese
- Mulberry Typhoon

## Description
(FireEye) We have observed one APT group, which we call APT5, particularly focused on telecommunications and technology companies. More than half of the organizations we have observed being targeted or breached by APT5 operate in these sectors. Several times, APT5 has targeted organizations and personnel based in Southeast Asia.

APT5 has been active since at least 2007. It appears to be a large threat group that consists of several subgroups, often with distinct tactics and infrastructure. APT5 has targeted or breached organizations across multiple industries, but its focus appears to be on telecommunications and technology companies, especially information about satellite communications.

APT5 targeted the network of an electronics firm that sells products for both industrial and military applications. The group subsequently stole communications related to the firm’s business relationship with a national military, including inventories and memoranda about specific products they provided.

In one case in late 2014, APT5 breached the network of an international telecommunications company. The group used malware with keylogging capabilities to monitor the computer of an executive who manages the company’s relationships with other telecommunications companies.

There is some overlap with {{PittyTiger, Pitty Panda}}.

## Motivation
- Information theft and espionage

## Known Tools
- [LEOUNCIA](../tools/leouncia.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[LEOUNCIA](../tools/leouncia.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2019-08', 'activity': 'A group of Chinese state-sponsored hackers is targeting enterprise VPN servers from Fortinet and Pulse Secure after details about security flaws in both products became public knowledge last month.\nhttps://www.zdnet.com/article/a-chinese-apt-is-now-going-after-pulse-secure-and-fortinet-vpn-servers/'}

## Countries
- China

## Sectors
- Defense
- High-Tech
- Industrial
- Technology
- Telecommunications

## References
- https://www.fireeye.com/content/dam/fireeye-www/current-threats/pdfs/rpt-southeast-asia-threat-landscape.pdf

## Graph Relationships
- USES -> tool: `leouncia`
- RELATED_TO -> operation: `date-2019-08-activity-a-group-of-chinese-state-sponsored-hackers-is-targeting-enter-25ac1647089d`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `high-tech`
- TARGETS -> sector: `industrial`
- TARGETS -> sector: `technology`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

