# TheWizards

## Aliases
- None

## Description
(ESET) In 2022, we discovered the activity of a China-aligned APT group that we have named TheWizards. We analyzed the custom malware and tools developed and used by TheWizards: the IPv6 AitM tool we’ve named Spellbinder, which allows the attackers to redirect the update protocols of legitimate Chinese software to malicious servers, where the software is tricked into downloading and executing fake updates on victims’ machines, and the malicious components that launch the backdoor that we have named WizardNet.

ESET continues tracking TheWizards independently of {{Earth Minotaur}}. While both threat actors use DarkNights/DarkNimbus, according to ESET telemetry TheWizards has focused on different targets and uses infrastructure and additional tools (for example, Spellbinder and WizardNet) not observed to be used by Earth Minotaur.

## Motivation
- Information theft and espionage

## Known Tools
- [Spellbinder](../tools/spellbinder.md) (used by 1 threat actors)
- [WizardNet](../tools/wizardnet.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Spellbinder](../tools/spellbinder.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[WizardNet](../tools/wizardnet.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- None

## References
- https://www.welivesecurity.com/en/eset-research/thewizards-apt-group-slaac-spoofing-adversary-in-the-middle-attacks/

## Graph Relationships
- USES -> tool: `spellbinder`
- USES -> tool: `wizardnet`
- OPERATES_IN -> country: `china`

