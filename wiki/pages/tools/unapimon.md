# UNAPIMON

## Aliases
- None

## Description
(Trend Micro) Looking at the behavior of UNAPIMON and how it was used in the attack, we can infer that its primary purpose is to unhook critical API functions in any child process. For environments that implement API monitoring through hooking such as sandboxing systems, UNAPIMON will prevent child processes from being monitored. Thus, this malware can allow any malicious child process to be executed with its behavior undetected.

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
- https://www.trendmicro.com/en_us/research/24/d/earth-freybug.html

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Earth Freybug](../actors/earth-freybug.md)
