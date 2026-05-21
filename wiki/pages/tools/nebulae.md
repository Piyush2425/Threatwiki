# Nebulae

## Aliases
- None

## Description
(Bitdefender) The analysis of the most recent samples showed that the backdoor is capable of:
• Getting LogicalDrive information (Drive type, FreeSpace, VolumeInformation)
• Listing, moving and deleting files and directories
• Executing a process using CreateProcess or through a CMD shell
• Listing and terminating processes
• Downloading and uploading files from and to C&C

Communication with the C&C is realized by sending and receiving packets of a fixed form through a TCP connection. The format of packets can be visualized on the diagram below and represent an array of bytes of dynamic length with a 77 bytes header that stores the RC4 key used for payload encryption (the key is created by concatenating each fourth byte)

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
- https://www.bitdefender.com/files/News/CaseStudies/study/396/Bitdefender-PR-Whitepaper-NAIKON-creat5397-en-EN.pdf
- https://www.cybereason.com/blog/deadringer-exposing-chinese-threat-actors-targeting-major-telcos

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
