# GOGGLES

## Aliases
- TROJAN.FOXY

## Description
(Citizen Lab) a simple downloader that is controlled via encoded markers in files accessed over HTTP.

The C2 communication method, commands, and particularly the data encoding method in GOGGLES are very similar to the sample we analyzed. The connection was initially noticed due to a shared string used in decoding methods, and the presence of the same two commands for each program. Follow-up code analysis confirmed that these programs share much of the same code, and use the same C2 server. It is very likely that GOGGLES is a later version of {{GLASSES}}.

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
- https://citizenlab.ca/2013/02/apt1s-glasses-watching-a-human-rights-organization/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
