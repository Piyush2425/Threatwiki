# MechaFlounder

## Aliases
- None

## Description
(Palo Alto) MechaFlounder begins by entering a loop that will continuously attempt to communicate with its C2 server. The Trojan will use HTTP to send an outbound beacon to its C2 server that contains the user’s account name and hostname in the URL. The code builds the URL by concatenating the username and hostname with two dashes “–” between the two strings. The code then creates the URL string by using the username and hostname string twice with the back-slash “\” character between the two and by appending the string “-sample.html”.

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
- https://unit42.paloaltonetworks.com/new-python-based-payload-mechaflounder-used-by-chafer/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Chafer, APT 39](../actors/chafer-apt-39.md)
