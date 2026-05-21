# Cold River

## Aliases
- Nahr el bared
- Nahr Elbard
- Cobalt Edgewater
- TA446
- Seaborgium
- TAG-53
- BlueCharlie
- Blue Callisto
- Calisto
- Star Blizzard
- UNC4057
- IRON FRONTIER
- Grey Pro
- Mythic Ursa
- Gossamer Bear

## Description
(Lastline) While reviewing some network anomalies, we recently uncovered Cold River, a sophisticated threat actor making malicious use of DNS tunneling for command and control activities. We have been able to decode the raw traffic in command and control, find sophisticated lure documents used in the campaign, connect other previously unknown samples, and associate a number of legitimate organizations whose infrastructure is referenced and used in the campaign.

The campaign targets Middle Eastern organizations largely from the Lebanon and United Arab Emirates, though, Indian and Canadian companies with interests in those Middle Eastern countries are also targeted. There are new TTPs used in this attack – for example Agent_Drable is leveraging the Django python framework for command and control infrastructure, the technical details of which are outlined later in the blog.

## Motivation
- Information theft and espionage

## Known Tools
- [DNSpionage](../tools/dnspionage.md) (used by 3 threat actors)
- [LOSTKEYS](../tools/lostkeys.md) (used by 1 threat actors)
- [SPICA](../tools/spica.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[DNSpionage](../tools/dnspionage.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [DNSpionage](../actors/dnspionage.md)
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
- **[LOSTKEYS](../tools/lostkeys.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SPICA](../tools/spica.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2022-02', 'activity': 'Blue Callisto orbits around US Laboratories in 2022\nhttps://www.pwc.com/gx/en/issues/cybersecurity/cyber-threat-intelligence/blue-callisto-orbits-around-us.html'}
- {'date': '2022-03', 'activity': 'COLDRIVER, a Russian-based threat actor sometimes referred to as Calisto, has launched credential phishing campaigns, targeting several US based NGOs and think tanks, the military of a Balkans country, and a Ukraine based defense contractor. However, for the first time, TAG has observed COLDRIVER campaigns targeting the military of multiple Eastern European countries, as well as a NATO Centre of Excellence.\nhttps://blog.google/threat-analysis-group/tracking-cyber-activity-eastern-europe/'}
- {'date': '2022-04', 'activity': 'COLDRIVER, a Russian-based threat actor sometimes referred to as Callisto, continues to use Gmail accounts to send credential phishing emails to a variety of Google and non-Google accounts.\nhttps://blog.google/threat-analysis-group/update-on-cyber-activity-in-eastern-europe/'}
- {'date': '2022-07', 'activity': 'Exposing TAG- 53’s Credential Harvesting Infrastructure Used for Russia-Aligned Espionage Operations\nhttps://go.recordedfuture.com/hubfs/reports/cta-2022-1205.pdf'}
- {'date': '2022-08', 'activity': 'Russian hackers targeted U.S. nuclear scientists\nhttps://www.reuters.com/world/europe/russian-hackers-targeted-us-nuclear-scientists-2023-01-06/'}
- {'date': '2022-11', 'activity': 'Russian threat group COLDRIVER expands its targeting of Western officials to include the use of malware\nhttps://blog.google/threat-analysis-group/google-tag-coldriver-russian-phishing-malware/'}
- {'date': '2023-03', 'activity': 'BlueCharlie, Previously Tracked as TAG 53, Continues to Deploy New Infrastructure in 2023\nhttps://go.recordedfuture.com/hubfs/reports/cta-2023-0802.pdf'}
- {'date': '2024-09', 'activity': 'Russian pro-democracy nonprofit investigates alleged data breach by Kremlin-backed hackers\nhttps://therecord.media/free-russia-foundation-data-breach'}
- {'date': '2024-11', 'activity': 'New Star Blizzard spear-phishing campaign targets WhatsApp accounts\nhttps://www.microsoft.com/en-us/security/blog/2025/01/16/new-star-blizzard-spear-phishing-campaign-targets-whatsapp-accounts/'}
- {'date': '2025-01', 'activity': 'COLDRIVER Using New Malware To Steal Documents From Western Targets and NGOs\nhttps://cloud.google.com/blog/topics/threat-intelligence/coldriver-steal-documents-western-targets-ngos'}

## Countries
- Russia

## Sectors
- Defense
- NGOs
- Think Tanks

## References
- https://www.lastline.com/labsblog/threat-actor-cold-river-network-traffic-analysis-and-a-deep-dive-on-agent-drable/
- https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-341a

## Graph Relationships
- USES -> tool: `dnspionage`
- USES -> tool: `lostkeys`
- USES -> tool: `spica`
- RELATED_TO -> operation: `date-2022-02-activity-blue-callisto-orbits-around-us-laboratories-in-2022-nhttps-ww-b7f777b7bc4f`
- RELATED_TO -> operation: `date-2022-03-activity-coldriver-a-russian-based-threat-actor-sometimes-referred-to-9edae2e64301`
- RELATED_TO -> operation: `date-2022-04-activity-coldriver-a-russian-based-threat-actor-sometimes-referred-to-ea8695e57f3f`
- RELATED_TO -> operation: `date-2022-07-activity-exposing-tag-53-s-credential-harvesting-infrastructure-used-f-e0f0e0d3c6aa`
- RELATED_TO -> operation: `date-2022-08-activity-russian-hackers-targeted-u-s-nuclear-scientists-nhttps-www-re-bd7395993619`
- RELATED_TO -> operation: `date-2022-11-activity-russian-threat-group-coldriver-expands-its-targeting-of-weste-2033853506c1`
- RELATED_TO -> operation: `date-2023-03-activity-bluecharlie-previously-tracked-as-tag-53-continues-to-deploy-1c34507f1e67`
- RELATED_TO -> operation: `date-2024-09-activity-russian-pro-democracy-nonprofit-investigates-alleged-data-bre-9eef7b233d62`
- RELATED_TO -> operation: `date-2024-11-activity-new-star-blizzard-spear-phishing-campaign-targets-whatsapp-ac-e8ef9259d607`
- RELATED_TO -> operation: `date-2025-01-activity-coldriver-using-new-malware-to-steal-documents-from-western-t-d9a315e84ca4`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `ngos`
- TARGETS -> sector: `think-tanks`
- OPERATES_IN -> country: `russia`

