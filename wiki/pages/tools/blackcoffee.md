# BlackCoffee

## Aliases
- PNGRAT
- ZoxPNG
- gresim

## Description
(Novetta) ZoxPNG is a very simple RAT that uses the PNG image file format as the carrier for data going to and from the C2 server. ZoxPNG supports 13 commands natively. In addition, ZoxPNG has the ability to load and execute arbitrary code from the C2 server providing an almost unlimited feature set. For instance, ZoxPNG provides no functionality for key logging, screen grabbing or file execution. If an attacker required such functionality, the attacker would construct a simple shell-code binary which the ZoxPNG binary could execute thereby expanding the feature set of the Trojan.
ZoxPNG does not contain any configuration information. The attacker using ZoxPNG must specify the C2 server address as a command line argument.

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
- https://www.novetta.com/wp-content/uploads/2014/11/ZoxPNG.pdf
- https://www.fireeye.com/current-threats/apt-groups/rpt-apt17.html
- https://www.zdnet.com/article/fireeye-microsoft-wipe-technet-clean-of-malware-hidden-by-hackers/
- http://malware-log.hatenablog.com/entry/2015/05/18/000000_1

## Graph Relationships
- None

## Used By Threat Actors (5)
- [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
- [APT 41](../actors/apt-41.md)
- [Axiom, Group 72](../actors/axiom-group-72.md)
- [Hidden Lynx, Aurora Panda](../actors/hidden-lynx-aurora-panda.md)
- [Leviathan, APT 40, TEMP.Periscope](../actors/leviathan-apt-40-temp-periscope.md)
