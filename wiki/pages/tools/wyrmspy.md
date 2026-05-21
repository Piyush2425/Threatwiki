# WyrmSpy

## Aliases
- AndroidControl

## Description
(Lookout) After it’s installed and launched, WyrmSpy uses known rooting tools to gain escalated privileges to the device and perform surveillance activities specified by commands received from its C2 servers. These commands include instructing the malware to upload log files, photos stored on the device, and acquire device location using the Baidu Location library.

Although we were not able to acquire additional modules from the C2 infrastructure at the time of discovery, we assess with high confidence that a secondary payload is used by the malware to perform additional surveillance functionality. This is based on the permissions that WyrmSpy obtains but does not use in the code contained in the app, which indicates abilities to exfiltrate additional data, such as SMS and audio recordings.

Configuration files used by the malware to execute instructions received by the C2 further support this hypothesis, with references to “AudioRecord” and “Files” set to true or false based on received commands.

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
- https://www.lookout.com/threat-intelligence/article/wyrmspy-dragonegg-surveillanceware-apt41

## Graph Relationships
- None

## Used By Threat Actors (1)
- [APT 41](../actors/apt-41.md)
