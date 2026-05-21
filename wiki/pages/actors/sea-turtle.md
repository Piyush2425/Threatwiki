# Sea Turtle

## Aliases
- Silicon
- UNC1326
- Marbled Dust
- Teal Kurma
- Cosmic Wolf

## Description
(Talos) Cisco Talos has discovered a new cyber threat campaign that we are calling “Sea Turtle,” which is targeting public and private entities, including national security organizations, located primarily in the Middle East and North Africa. The ongoing operation likely began as early as January 2017 and has continued through the first quarter of 2019. Our investigation revealed that at least 40 different organizations across 13 different countries were compromised during this campaign. We assess with high confidence that this activity is being carried out by an advanced, state-sponsored actor that seeks to obtain persistent access to sensitive networks and systems.

The actors behind this campaign have focused on using DNS hijacking as a mechanism for achieving their ultimate objectives. DNS hijacking occurs when the actor can illicitly modify DNS name records to point users to actor-controlled servers. The Department of Homeland Security (DHS) issued an alert about this activity on Jan. 24 2019, warning that an attacker could redirect user traffic and obtain valid encryption certificates for an organization’s domain names.

## Motivation
- Information theft and espionage

## Known Tools
- [dns-hijacking](../tools/dns-hijacking.md) (used by 1 threat actors)
- [Drupalgeddon](../tools/drupalgeddon.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[dns-hijacking](../tools/dns-hijacking.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Drupalgeddon](../tools/drupalgeddon.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2018-01', 'activity': 'Talos now has moderate confidence that the threat actors behind Sea Turtle have been using another DNS hijacking technique. This new technique has been used very sparingly, and thus far have only identified two entities that were targeted in 2018, though we believe there are likely more.'}
- {'date': '2019-04', 'activity': 'The Institute of Computer Science of the Foundation for Research and Technology – Hellas (ICS-Forth), the ccTLD for Greece, acknowledged on its public website that its network had been compromised on April 19, 2019. Based on Cisco telemetry, we determined that the actors behind the Sea Turtle campaign had access to the ICS-Forth network.\nhttps://blog.talosintelligence.com/2019/07/sea-turtle-keeps-on-swimming.html'}
- {'date': '2021', 'activity': 'Turkish espionage campaigns in the Netherlands\nhttps://www.huntandhackett.com/blog/turkish-espionage-campaigns'}

## Countries
- Turkey

## Sectors
- Aerospace
- Defense
- Energy
- Government
- NGOs
- Telecommunications
- Think Tanks
- Intelligence agencies

## References
- https://blog.talosintelligence.com/2019/04/seaturtle.html
- https://www.pwc.com/gx/en/issues/cybersecurity/cyber-threat-intelligence/tortoise-and-malwahare.html
- https://blog.strikeready.com/blog/pivoting-through-a-sea-of-indicators-to-spot-turtles/

## Graph Relationships
- USES -> tool: `drupalgeddon`
- USES -> tool: `dns-hijacking`
- RELATED_TO -> operation: `date-2018-01-activity-talos-now-has-moderate-confidence-that-the-threat-actors-behi-82c9bfb48f83`
- RELATED_TO -> operation: `date-2019-04-activity-the-institute-of-computer-science-of-the-foundation-for-resea-e599d492a39b`
- RELATED_TO -> operation: `date-2021-activity-turkish-espionage-campaigns-in-the-netherlands-nhttps-www-huntan-6e1a7b690b83`
- TARGETS -> sector: `aerospace`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `government`
- TARGETS -> sector: `ngos`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `think-tanks`
- TARGETS -> sector: `intelligence-agencies`
- OPERATES_IN -> country: `turkey`

