# sctrls

## Aliases
- None

## Description
(Trend Micro) The sctrls backdoor has these functions:
• Compute the unique identifier (hash) from the username and computer name.
• Register a new user on the C&C server; this registration creates a new folder with hash name (<some_name>.php?b=<hash>).
• Read contents of the folder with the hash name from the C&C server, then download and run executables from that particular folder.

The malware operators can then upload binaries of shells or file stealers that will be executed into the respective folders. The directories of their C&C server were unsecured, and we were able to access all their registered victims (hashes) - numbering around 50 - as well as the other backdoors and file stealers in their employ.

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
- https://documents.trendmicro.com/assets/research-deciphering-confucius-cyberespionage-operations.pdf

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Confucius](../actors/confucius.md)
