# OnionDuke

## Aliases
- None

## Description
(F-Secure) The OnionDuke toolset includes at least a dropper, a loader, an information stealer trojan and multiple modular variants with associated modules.

OnionDuke first caught our attention because it was being spread via a malicious Tor exit node. The Tor node would intercept any unencrypted executable files being downloaded and modify those executables by adding a malicious wrapper contained an embedded OnionDuke. Once the victim finished downloading the file and executed it, the wrapper would infect the victim’s computer with OnionDuke before executing the original legitimate executable.

The same wrapper has also been used to wrap legitimate executable files, which were then made available for users to download from torrent sites. Again, if a victim downloaded a torrent containing a wrapped executable, they would get infected with OnionDuke.

Finally, we have also observed victims being infected with OnionDuke after they were already infected with {{CozyDuke}}. In these cases, CozyDuke was instructed by its C&C server to download and execute OnionDuke toolset.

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
- https://blog-assets.f-secure.com/wp-content/uploads/2020/03/18122307/F-Secure_Dukes_Whitepaper.pdf
- http://contagiodump.blogspot.com/2014/11/onionduke-samples.html

## Graph Relationships
- None

## Used By Threat Actors (1)
- [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
