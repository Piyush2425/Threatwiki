# TESDAT

## Aliases
- None

## Description
(Trend Micro) The newer loader we later found is called TESDAT. It always loads a payload file with a “.dat” extension (like “mns.dat”). Instead of using common APIs like CreateThread to execute the decoded shellcode, it always calls an API called “SwitchToFiber,” which we think is an attempt to avoid detection. Our analysis showed two variants for TESDAT loaders. It can be either an EXE file or a DLL file with an export function called “Init.”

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
- https://www.trendmicro.com/en_us/research/25/d/earth-kurma-apt-campaign.html

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Earth Kurma](../actors/earth-kurma.md)
