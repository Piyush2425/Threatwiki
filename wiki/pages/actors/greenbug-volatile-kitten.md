# Greenbug, Volatile Kitten

## Aliases
- Greenbug
- Volatile Kitten

## Description
A subgroup of {{OilRig, APT 34, Helix Kitten, Chrysene}}.

(Symantec) Symantec discovered the Greenbug cyberespionage group during its investigation into previous attacks involving W32.Disttrack.B (aka Shamoon). Shamoon (W32.Disttrack) first made headlines in 2012 when it was used in attacks against energy companies in Saudi Arabia. It recently resurfaced in November 2016 (W32.Disttrack.B), again attacking targets in Saudi Arabia. While these attacks were covered extensively in the media, how the attackers stole these credentials and introduced W32.Disttrack on targeted organizations’ networks remains a mystery.

Could Greenbug be responsible for getting Shamoon those stolen credentials?

Although there is no definitive link between Greenbug and Shamoon, the group compromised at least one administrator computer within a Shamoon-targeted organization’s network prior to W32.Disttrack.B being deployed on November 17, 2016.

## Motivation
- Information theft and espionage

## Known Tools
- None

## Threat Actor Interconnection Index
- None

## Related Groups
- None

## Operations
- {'date': '2016-11', 'activity': 'Greenbug cyberespionage group targeting Middle East, possible links to Shamoon\nhttps://www.symantec.com/connect/blogs/greenbug-cyberespionage-group-targeting-middle-east-possible-links-shamoon'}
- {'date': '2017-05', 'activity': 'Researchers have identified a possible new collaborator in the continued Shamoon attacks against Saudi organizations. Called Greenbug, this group is believed to be instrumental in helping Shamoon steal user credentials of targets ahead of Shamoon’s destructive attacks.\nhttps://threatpost.com/shamoon-collaborator-greenbug-adopts-new-communication-tool/125383/'}
- {'date': '2017-07', 'activity': 'OilRig Uses ISMDoor Variant; Possibly Linked to Greenbug Threat Group\nIn July 2017, we observed an attack on a Middle Eastern technology organization that was also targeted by the OilRig campaign in August 2016. Initial inspection of this attack suggested this was again the OilRig campaign using their existing toolset, but further examination revealed not only new variants of the delivery document we named Clayslide, but also a different payload embedded inside it.\nhttps://unit42.paloaltonetworks.com/unit42-oilrig-uses-ismdoor-variant-possibly-linked-greenbug-threat-group/'}
- {'date': '2017-10', 'activity': 'Iranian Threat Agent Greenbug has been registering domains similar to those of Israeli High-Tech and Cyber Security Companies.\nOn 15 October 2017 a sample of ISMdoor was submitted to VirusTotal from Iraq.\nhttps://www.clearskysec.com/greenbug/'}

## Countries
- Iran

## Sectors
- None

## References
- None

## Graph Relationships
- RELATED_TO -> operation: `date-2016-11-activity-greenbug-cyberespionage-group-targeting-middle-east-possible-4069bbe0e271`
- RELATED_TO -> operation: `date-2017-05-activity-researchers-have-identified-a-possible-new-collaborator-in-th-3087384c96ab`
- RELATED_TO -> operation: `date-2017-07-activity-oilrig-uses-ismdoor-variant-possibly-linked-to-greenbug-threa-ea625f5074e3`
- RELATED_TO -> operation: `date-2017-10-activity-iranian-threat-agent-greenbug-has-been-registering-domains-si-f7a12c09b7fb`
- OPERATES_IN -> country: `iran`

