# KOMPROGO

## Aliases
- Splinter RAT

## Description
(Cylance) Splinter arrives as an MSBuild project file containing a Base64 encoded PowerShell script generated using the MSFvenom psh-reflection module. As in the case of Remy, it utilizes on-the-fly C# compilation and strips off several PowerShell wrappers before the shellcode that calls the final payload is invoked. The backdoor itself is a Win32 PE EXE file and has the capability to collect information, download and execute payloads, run WMI queries, and manipulate files, processes, and registry entries. The overall functionality of Splinter appears pretty much in line with the “KOMPROGO” malware (as described in the FireEye APT32 report).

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
- https://www.cylance.com/content/dam/cylance-web/en-us/resources/knowledge-center/resource-library/reports/SpyRATsofOceanLotusMalwareWhitePaper.pdf
- https://www.fireeye.com/blog/threat-research/2017/05/cyber-espionage-apt32.html

## Graph Relationships
- None

## Used By Threat Actors (2)
- [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
- [FIN10](../actors/fin10.md)
