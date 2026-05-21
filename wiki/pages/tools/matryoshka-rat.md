# Matryoshka RAT

## Aliases
- Matryoshka

## Description
(ClearSky) The Matryoshka infection framework is built of three parts:

• Dropper
o Obfuscating code and signaling to the C2 that the file has been executed
o Launching the loader and using it to execute functions.
o Comparing anti-analysis logic and reporting it back to C2
• Reflective Loader
o Employing anti-debugging and anti-sandboxing techniques
o Runtime API Address resolver
o Covert DLL injection of the RAT library
o Persistence file on disk
• RAT component
o Configuring the Reflective Loader to survive reboots and process exits
o DNS Command and Control communication
o Common RAT functionalities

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
- https://s3-eu-west-1.amazonaws.com/minervaresearchpublic/CopyKittens/CopyKittens.pdf

## Graph Relationships
- None

## Used By Threat Actors (2)
- [CopyKittens, Slayer Kitten](../actors/copykittens-slayer-kitten.md)
- [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
