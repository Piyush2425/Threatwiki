# Derusbi

## Aliases
- PHOTO

## Description
(Palo Alto) Derusbi is a backdoor Trojan believed to be used among a small group of attackers, which includes the Rancor group. This particular sample is a loader that loads an encrypted payload for its functionality. This DLL requires the loading executable to include a 32-byte key on the command line to be able to decrypt the embedded payload, which unfortunately we do not have. Even though we don’t have the decryption key or loader, we have uncovered some interesting artifacts.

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
- https://unit42.paloaltonetworks.com/rancor-cyber-espionage-group-uses-new-custom-malware-to-attack-southeast-asia/
- http://www.novetta.com/wp-content/uploads/2014/11/Derusbi.pdf
- https://www.threatconnect.com/the-anthem-hack-all-roads-lead-to-china/

## Graph Relationships
- None

## Used By Threat Actors (7)
- [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
- [APT 41](../actors/apt-41.md)
- [Axiom, Group 72](../actors/axiom-group-72.md)
- [Leviathan, APT 40, TEMP.Periscope](../actors/leviathan-apt-40-temp-periscope.md)
- [Rancor](../actors/rancor.md)
- [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
- [Turbine Panda, APT 26, Shell Crew, WebMasters, KungFu Kittens](../actors/turbine-panda-apt-26-shell-crew-webmasters-kungfu-kittens.md)
