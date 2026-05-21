# GpUpdates.exe

## Aliases
- None

## Description
(Epic Turla) The droppers are misidentified as packed by Armadillo but in reality they’re built using now defunct Chilkat software, ‘Zip2Secure’ to create self-extracting executables. The packing alone has led the droppers to be detected under generic AV detections but the subcomponents have low-to-no detections at this time.

The Zip2Secure configuration entrusts the distribution of the files contained therein to ‘{{Distribute.exe}}’, which places the files and silently registers the subcomponents with regsvr32.exe.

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
- https://www.epicturla.com/blog/the-lost-nazar

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Nazar](../actors/nazar.md)
