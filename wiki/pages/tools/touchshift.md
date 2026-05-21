# TOUCHSHIFT

## Aliases
- None

## Description
(Mandiant) TOUCHSHIFT is a malicious dropper that masquerades as mscoree.dll or netplwix.dll. TOUCHSHIFT is typically created in the same directory and simultaneously as a legitimate copy of a Windows binary. TOUCHSHIFT leverages DLL Search Order Hijacking to use the legitimate file to load and execute itself. TOUCHSHIFT has been observed containing one to two various payloads which it executes in-memory. Payloads that have been seen include {{TOUCHSHOT}}, {{TOUCHKEY}}, {{HOOKSHOT}}, {{TOUCHMOVE}}, and {{SIDESHOW}}.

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
- https://www.mandiant.com/resources/blog/lightshow-north-korea-unc2970

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Lazarus Group, Hidden Cobra, Labyrinth Chollima](../actors/lazarus-group-hidden-cobra-labyrinth-chollima.md)
