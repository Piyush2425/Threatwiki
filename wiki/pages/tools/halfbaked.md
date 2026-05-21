# HALFBAKED

## Aliases
- VB Flash

## Description
(FireEye) The HALFBAKED malware family consists of multiple components designed to establish and maintain a foothold in victim networks, with the ultimate goal of gaining access to sensitive financial information. This version of HALFBAKED connects to the following C2 server:

hxxp://198[.]100.119.6:80/cd
hxxp://198[.]100.119.6:443/cd
hxxp://198[.]100.119.6:8080/cd

This version of HALFBAKED listens for the following commands from the C2 server:

• info: Sends victim machine information (OS, Processor, BIOS and running processes) using WMI queries
• processList: Send list of process running
• screenshot: Takes screen shot of victim machine (using 58d2a83f777688.78384945.ps1)
• runvbs: Executes a VB script
• runexe: Executes EXE file
• runps1: Executes PowerShell script
• delete: Delete the specified file
• update: Update the specified file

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
- https://www.fireeye.com/blog/threat-research/2017/04/fin7-phishing-lnk.html

## Graph Relationships
- None

## Used By Threat Actors (2)
- [Carbanak, Anunak](../actors/carbanak-anunak.md)
- [FIN7](../actors/fin7.md)
