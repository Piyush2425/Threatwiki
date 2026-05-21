# TeamSpy Crew

## Aliases
- SIG39
- Iron Lyric
- Team Bear
- Anger Bear

## Description
(Kaspersky) Researchers have uncovered a long-term cyber-espionage campaign that used a combination of legitimate software packages and commodity malware tools to target a variety of heavy industry, government intelligence agencies and political activists. Known as the TeamSpy crew because of its affinity for using the legitimate TeamViewer application as part of its toolset, the attackers may have been active for as long as 10 years, researchers say.

The attack appears to be a years-long espionage campaign, but experts who have analyzed the victim profile, malware components and command-and-control infrastructure say that it’s not entirely clear what kind of data the attackers are going after. What is clear, though, is that the attackers have been at this for a long time and that they have specific people in mind as targets.

Researchers at the CrySyS Lab in Hungary were alerted by the Hungarian National Security Authority to an attack against a high-profile target in the country and began looking into the campaign. They quickly discovered that some of the infrastructure being used in the attack had been in use for some time and that the target they were investigating was by no means the only one.

## Motivation
- Information theft and espionage

## Known Tools
- [TeamViewer](../tools/teamviewer.md) (used by 4 threat actors)
- [TeamSpy](../tools/teamspy.md) (used by 2 threat actors)
- [java-rats](../tools/java-rats.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[TeamViewer](../tools/teamviewer.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
- **[TeamSpy](../tools/teamspy.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TA530](../actors/ta530.md)
- **[java-rats](../tools/java-rats.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2017-02', 'activity': 'A new spam campaign emerged over the weekend, carrying the TeamSpy data-stealing malware, which can give cybercriminals full access to a compromised computer.\nhttps://heimdalsecurity.com/blog/security-alert-teamspy-turn-teamviewer-into-spying-tool/'}

## Countries
- Russia

## Sectors
- Education
- Government
- Industrial
- Electronics and high-profile targets

## References
- https://www.crysys.hu/publications/files/teamspy.pdf
- https://d2538mqrb7brka.cloudfront.net/wp-content/uploads/sites/43/2018/03/20134928/theteamspystory_final_t2.pdf

## Graph Relationships
- USES -> tool: `teamspy`
- USES -> tool: `teamviewer`
- USES -> tool: `java-rats`
- RELATED_TO -> operation: `date-2017-02-activity-a-new-spam-campaign-emerged-over-the-weekend-carrying-the-tea-6f5e0a67e67d`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- TARGETS -> sector: `industrial`
- TARGETS -> sector: `electronics-and-high-profile-targets`
- OPERATES_IN -> country: `russia`

