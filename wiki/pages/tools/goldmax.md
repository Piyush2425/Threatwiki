# GoldMax

## Aliases
- SUNSHUTTLE

## Description
(Microsoft) The GoldMax malware was discovered persisting on networks as a scheduled task impersonating systems management software. In the instances it was encountered, the scheduled task was named after software that existed in the environment, and pointed to a subfolder in ProgramData named after that software, with a similar executable name. The executable, however, was the GoldMax implant.

Written in Go, GoldMax acts as command-and-control backdoor for the actor. It uses several different techniques to obfuscate its actions and evade detection. The malware writes an encrypted configuration file to disk, where the file name and AES-256 cipher keys are unique per implant and based on environmental variables and information about the network where it is running.

## Motivation
- Unknown

## Known Tools
- None


## Related Groups
- None

## Operations
- None

## Countries
- Unknown

## Sectors
- None

## References
- https://www.microsoft.com/security/blog/2021/03/04/goldmax-goldfinder-sibot-analyzing-nobelium-malware/
- https://www.fireeye.com/blog/threat-research/2021/03/sunshuttle-second-stage-backdoor-targeting-us-based-entity.html
- https://us-cert.cisa.gov/ncas/analysis-reports/ar21-105a
- https://x0r19x91.gitlab.io/post/malware-analysis/sunshuttle/
- https://www.crowdstrike.com/blog/observations-from-the-stellarparticle-campaign/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
