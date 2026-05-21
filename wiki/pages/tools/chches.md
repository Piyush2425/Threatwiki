# ChChes

## Aliases
- HAYMAKER
- Ham Backdoor
- Scorpion

## Description
(Palo Alto) In addition to using {{PlugX}} and {{Poison Ivy}} (PIVY), both known to be used by the group, they also used a new Trojan called “ChChes” by the Japan Computer Emergency Response Team Coordination Center (JPCERT).  In contrast to PlugX and PIVY, which are used by multiple campaigns, ChChes appears to be unique to this group. An analysis of the malware family can be found later in this blog.

Interestingly, the ChChes samples we observed were digitally signed using a certificate originally used by HackingTeam and later part of the data leaked when they were themselves hacked. Wapack labs also observed a similar sample targeting Japan in November. It’s not clear why the attackers chose to use this certificate, as it was old, had been leaked online, and had already been revoked by the time they used it. Digital certificates are typically used because they afford an air of legitimacy, which this one definitely does not.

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
- https://unit42.paloaltonetworks.com/unit42-menupass-returns-new-malware-new-attacks-japanese-academics-organizations/
- https://www.cylance.com/en_us/blog/the-deception-project-a-new-japanese-centric-threat.html
- https://www.jpcert.or.jp/magazine/acreport-ChChes_ps1.html
- https://www.jpcert.or.jp/magazine/acreport-ChChes.html
- https://www.pwc.co.uk/cyber-security/pdf/cloud-hopper-annex-b-final.pdf

## Graph Relationships
- None

## Used By Threat Actors (2)
- [Snake Wine](../actors/snake-wine.md)
- [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
