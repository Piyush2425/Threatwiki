# LONGRUN

## Aliases
- None

## Description
LONGRUN is a backdoor designed to communicate with a hard-coded IP address and provide the attackers with a custom interactive shell.  It supports file uploads and downloads, and executing arbitrary commands on the compromised machine.  When LONGRUN executes, it first loads configuration data stored as an obfuscated string inside the PE resource section. The distinctive string thequickbrownfxjmpsvalzydg is used as part of the input to the decoding algorithm.  When the configuration data string is decoded it is parsed and treated as an IP and port number.  The malware then connects to the host and begins interacting with it over a custom protocol.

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
- http://contagiodump.blogspot.com/2013/03/mandiant-apt1-samples-categorized-by.html

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
