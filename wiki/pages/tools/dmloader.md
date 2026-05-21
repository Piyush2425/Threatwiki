# DMLOADER

## Aliases
- None

## Description
(Trend Micro) More recently, we observed a new loader, DMLOADER, was implanted. Instead of loading an additional payload file, it loads the embedded payload and decodes it as an in-memory PE buffer. This loader usually has an export function called “DoMain” or “StartProtect.” In the decoded PE payload, it should have an export function called “MThread.”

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
