# Scotch

## Aliases
- None

## Description
(Citizen Lab) The ultimate spyware tool deployed by {{MOONSHINE}}, Scotch, is a modular Java application which uses the WebSocket protocol to communicate with its C2 server. The Scotch payload itself has limited espionage features, such as obtaining device information and uploading files from the infected device. However, as part of its initial contact with the C2, Scotch downloads additional plugins. During our analysis, we were able to acquire two plugin packages, named “{{Bourbon}}.jar” and “{{IceCube}}.jar” which added functionality including exfiltrating SMS text messages, address books, and call logs, and spying on the target through their phone’s camera, microphone, and GPS.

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
- https://citizenlab.ca/2019/09/poison-carp-tibetan-groups-targeted-with-1-click-mobile-exploits/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Poison Carp, Evil Eye](../actors/poison-carp-evil-eye.md)
