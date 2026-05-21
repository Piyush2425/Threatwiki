# DILLJUICE

## Aliases
- FYAnti

## Description
(Cylance) {{QuasarRAT}} is a lightweight remote administration tool written in C#. It can collect system information, download and execute applications, upload files, log keystrokes, grab screenshots/camera captures, retrieve system passwords and run shell commands. The remote access Trojan (RAT) is loaded by a bespoke loader (a.k.a. {{DILLWEED}}). The encrypted QuasarRAT payload is stored in the Microsoft.NET directory, decrypted into memory, and instantiated using a CLR host application. In later variants an additional component is also used to install the RAT as a service (a.k.a DILLJUICE).

The following technical analysis focuses on the bespoke QuasarRAT loader developed by MenuPass and modifications made to the QuasarRAT backdoor.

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
- https://threatvector.cylance.com/en_us/home/threat-spotlight-menupass-quasarrat-backdoor.html

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
