# updater.mod

## Aliases
- None

## Description
(Kaspersky) This module is implemented as a dynamic-link library with only one exported function, called callme@16. This module is responsible for such tasks as providing communication with the C2 server, providing the malware integrity and persistence mechanism and managing other malware modules.

The persistence mechanism is provided by a link file, which is placed by updater.mod into the startup folder, ensuring malware execution after a reboot. If the link file becomes corrupted, the updater.mod module restores it.

In this campaign the C2 servers were mostly based on cloud storage at mydrive.ch. For every victim, the operators created a new account there and uploaded additional malware modules and a configuration file with commands to execute it. Once executed, the updater.mod module connected to the C2 and performed the following actions:
• downloaded the command file to the working directory;
• uploaded files collected and prepared by additional malicious modules (if any) to the C2. These files were located in a directory called ‘queue’ or ‘ntfsrecover’ in the working directory. Files in this directory could have one of two extensions: .d or .upd depending on whether they had already been uploaded to the server or not.
• downloaded additional malware modules:
o {{dfrgntfs5.sqt}} – a module for executing commands from the C2;
o {{msvcrt58.sqt}} – a module for stealing mail credentials and emails;
o {{zl4vq.sqt}} – legitimate zlib library used by dfrgntfs5;
o %victim_ID%.upe – optional plug-in for dfrgntfs5. Unfortunately, we were unable to obtain this file.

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
- https://securelist.com/darkuniverse-the-mysterious-apt-framework-27/94897/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [DarkUniverse](../actors/darkuniverse.md)
