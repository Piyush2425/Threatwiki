# Comet

## Aliases
- Meteor
- Stardust

## Description
(Check Point) The wiping procedure itself is pretty simple. First, the malware goes over the files and directories from the paths_to_wipe config, fills them with zero-bytes instead of their real content, and then deletes them.
After the wiping procedure, the malware tries to delete the shadow copies by running the following commands: vssadmin.exe delete shadows /all /quiet **and **C:\\Windows\\system32\\wbem\\wmic.exe shadowcopy delete. Finally, the malware enters an infinite loop where it sleeps based on the is_alive_loop_interval value from the configuration file and writes 'Meteor is still alive.' to the log in every iteration.
If all this rings familiar to you, it should; it’s all straight out from the ransomware playbook — except this isn’t ransomware, which requires delicate orchestration of public-key and private-key cryptography to make the machine ultimately recoverable; this is Nuke-it-From-Orbit-ware. It’s a one-way trip.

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
- https://research.checkpoint.com/2021/indra-hackers-behind-recent-attacks-on-iran/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Indra](../actors/indra.md)
