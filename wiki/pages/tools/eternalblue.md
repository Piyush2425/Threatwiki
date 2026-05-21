# EternalBlue

## Aliases
- None

## Description
(Check Point) The EternalBlue exploitation tool was leaked by “The Shadow Brokers” group on April 14, 2017, in their fifth leak, “Lost in Translation.”  The leak included many exploitation tools like EternalBlue that are based on multiple vulnerabilities in the Windows implementation of SMB protocol.

EternalBlue works on all Windows versions prior to Windows 8. These versions contain an interprocess communication share (IPC$) that allows a null session. This means that the connection is established via anonymous login and null session is allowed by default. Null session allows the client to send different commands to the server.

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
- https://research.checkpoint.com/2017/eternalblue-everything-know/
- https://cybernews.com/security/eternalblue-vulnerability-exploit-explained/

## Graph Relationships
- None

## Used By Threat Actors (7)
- [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
- [Calypso](../actors/calypso.md)
- [Chafer, APT 39](../actors/chafer-apt-39.md)
- [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
- [Lazarus Group, Hidden Cobra, Labyrinth Chollima](../actors/lazarus-group-hidden-cobra-labyrinth-chollima.md)
- [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
- [Wicked Spider, APT 22](../actors/wicked-spider-apt-22.md)
