# SierraCharlie

## Aliases
- None

## Description
(Novetta) SierraCharlie is a spreader that appears to target RDP as its vector for propagation. Novetta has not spent a significant amount of time investigating the SierraCharlie family before publication, but the following characteristics of the malware family are known:
1. The random IP generation code found in both SierraJuliett-MikeOne and SierraBravo can be found within SierraCharlie
2. SierraCharlie, structurally speaking, is heavily object oriented (C++)
3. The suicide script within SierraCharlie is consistent with other Lazarus Group malware families
4. The propagation mechanism appears to focus on RDP
5. At least one sample identifies the malware’s program name as “RDPBForce”
6. At least two samples have two distinct version information entries with in the resource section with one entry in English and the other in Korean.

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
- https://www.operationblockbuster.com/wp-content/uploads/2016/02/Operation-Blockbuster-RAT-and-Staging-Report.pdf

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Lazarus Group, Hidden Cobra, Labyrinth Chollima](../actors/lazarus-group-hidden-cobra-labyrinth-chollima.md)
