# FormerFirstRAT

## Aliases
- FF-RAT
- ffrat

## Description
(Palo Alto) This remote administration tool (RAT) is referred to as “FormerFirstRAT” by its authors. FormerFirstRAT communicates using unencrypted HTTP over port 443; the use of mismatching ports and communication protocols is not uncommon in targeted attack campaigns. In addition, port / protocol mis-match traffic can be an indicator of bad activity.

The remote server has the ability to respond and provide instructions to the RAT. We have identified the following functionalities:
• Modify sleep timer between requests
• Execute a command and return the command output
• Browse the file system
• Download files
• Delete files
• Exfiltrate victim information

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
- https://unit42.paloaltonetworks.com/unit-42-identifies-new-dragonok-backdoor-malware-deployed-against-japanese-targets/

## Graph Relationships
- None

## Used By Threat Actors (5)
- [Bookworm](../actors/bookworm.md)
- [DragonOK](../actors/dragonok.md)
- [RedAlpha](../actors/redalpha.md)
- [Samurai Panda](../actors/samurai-panda.md)
- [Turbine Panda, APT 26, Shell Crew, WebMasters, KungFu Kittens](../actors/turbine-panda-apt-26-shell-crew-webmasters-kungfu-kittens.md)
