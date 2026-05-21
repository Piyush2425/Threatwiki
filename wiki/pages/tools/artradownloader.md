# ArtraDownloader

## Aliases
- Artra Downloader

## Description
(Palo Alto) Overall, the ArtraDownloader malware family is not sophisticated, leveraging simple registry keys for persistence and HTTP requests to download and execute a remote file. Important strings within these samples are obfuscated by adding or subtracting from each byte within a string. This same obfuscation routine is used when sending data via HTTP.

This downloader has frequently been observed downloading the Remote Access Trojan (RAT) {{BitterRAT}} which is associated with BITTER threat operations.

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
- https://unit42.paloaltonetworks.com/multiple-artradownloader-variants-used-by-bitter-to-target-pakistan/

## Graph Relationships
- None

## Used By Threat Actors (2)
- [Bitter](../actors/bitter.md)
- [Patchwork, Dropping Elephant](../actors/patchwork-dropping-elephant.md)
