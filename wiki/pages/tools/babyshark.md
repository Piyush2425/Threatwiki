# BabyShark

## Aliases
- LATEOP

## Description
BabyShark is Microsoft Visual Basic (VB) script-based malware family first seen in November 2018. The malware is launched by executing the first stage HTA from a remote location, thus it can be delivered via different file types including PE files as well as malicious documents. It exfiltrates system information to C2 server, maintains persistence on the system, and waits for further instruction from the operator.

(Palo Alto) Based on our research, it appears the malware author calls the encoded secondary payload “Cowboy” regardless of what malware family is delivered.

In our analysis, we found BabyShark attacks were using {{KimJongRAT}} and {{Gh0st RAT}} as the encoded secondary payload and thus were the “Cowboys”.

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
- https://unit42.paloaltonetworks.com/new-babyshark-malware-targets-u-s-national-security-think-tanks/
- https://unit42.paloaltonetworks.com/babyshark-malware-part-two-attacks-continue-using-kimjongrat-and-pcrat/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Kimsuky, Velvet Chollima](../actors/kimsuky-velvet-chollima.md)
