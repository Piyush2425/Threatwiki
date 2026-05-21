# InvisiMole

## Aliases
- UAC-0035

## Description
(ESET) This is the modus operandi of the two malicious components of InvisiMole. They turn the affected computer into a video camera, letting the attackers see and hear what’s going on in the victim’s office or wherever their device may be. Uninvited, InvisiMole’s operators access the system, closely monitoring the victim’s activities and stealing the victim’s secrets.

Our telemetry indicates that the malicious actors behind this malware have been active at least since 2013, yet the cyber-espionage tool was never analyzed nor detected until discovered by ESET products on compromised computers in Ukraine and Russia.

The campaign is highly targeted – no wonder the malware has a low infection ratio, with only a few dozen computers being affected.

ESET also found that InvisiMole targeted computers already compromised by {{Gamaredon Group}}.

## Motivation
- Information theft and espionage

## Known Tools
- [InvisiMole](../tools/invisimole.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[InvisiMole](../tools/invisimole.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2019 Late', 'activity': 'ESET researchers reveal the modus operandi of the elusive InvisiMole group, including newly discovered ties with the Gamaredon group\nhttps://www.welivesecurity.com/2020/06/18/digging-up-invisimole-hidden-arsenal/'}
- {'date': '2022-03', 'activity': 'Ukraine warns of InvisiMole attacks tied to state-sponsored Russian hackers\nhttps://www.zdnet.com/article/ukraine-warns-of-invisimole-attacks-tied-to-state-sponsored-russian-hackers/'}

## Countries
- Russia

## Sectors
- Defense
- Government

## References
- https://www.welivesecurity.com/2018/06/07/invisimole-equipped-spyware-undercover/

## Graph Relationships
- USES -> tool: `invisimole`
- RELATED_TO -> operation: `date-2019-late-activity-eset-researchers-reveal-the-modus-operandi-of-the-elusive-i-c28a0acf0618`
- RELATED_TO -> operation: `date-2022-03-activity-ukraine-warns-of-invisimole-attacks-tied-to-state-sponsored-r-9cb7bd30ec2e`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `russia`

