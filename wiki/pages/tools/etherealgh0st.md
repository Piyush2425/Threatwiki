# EtherealGh0st

## Aliases
- None

## Description
(Bitdefender) A variant of {{Gh0st RAT}}, evolved from {{TranslucentGh0st}}. The execution of the EthrealGh0st agent starts with the decryption of c2 addresses and ports, which are base64 encoded strings.
After decoding, a SUB 6 operation is performed on the resulting buffer, and the c2 and port are passed down to establish the connection. Although the port is also encoded, it always has the same value, “Ojo5,” which corresponds to 443 after decryption.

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
- https://blogapp.bitdefender.com/labs/content/files/2024/05/Bitdefender-Report-DeepDive-creat7721-en_EN.pdf

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Unfading Sea Haze](../actors/unfading-sea-haze.md)
