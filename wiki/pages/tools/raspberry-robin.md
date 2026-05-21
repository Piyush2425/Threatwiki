# Raspberry Robin

## Aliases
- RaspberryRobin
- LINK_MSIEXEC
- QNAP-Worm

## Description
(Red Canary) “Raspberry Robin” is Red Canary’s name for a cluster of activity we first observed in September 2021 involving a worm that is often installed via USB drive. This activity cluster relies on msiexec.exe to call out to its infrastructure, often compromised QNAP devices, using HTTP requests that contain a victim’s user and device names. We also observed Raspberry Robin use TOR exit nodes as additional command and control (C2) infrastructure.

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
- https://redcanary.com/blog/raspberry-robin/
- https://blogs.cisco.com/security/raspberry-robin-highly-evasive-worm-spreads-over-external-disks
- https://securityintelligence.com/posts/raspberry-robin-worm-dridex-malware/
- https://www.bleepingcomputer.com/news/security/microsoft-links-raspberry-robin-malware-to-evil-corp-attacks/
- https://www.microsoft.com/en-us/security/blog/2022/10/27/raspberry-robin-worm-part-of-larger-ecosystem-facilitating-pre-ransomware-activity/
- https://www.trendmicro.com/en_us/research/22/l/raspberry-robin-malware-targets-telecom-governments.html
- https://blog.checkpoint.com/security/raspberry-robin-evolving-cyber-threat-with-advanced-exploits-and-stealth-tactics/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Indrik Spider](../actors/indrik-spider.md)
