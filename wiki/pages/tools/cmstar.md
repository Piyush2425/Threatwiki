# Cmstar

## Aliases
- meciv

## Description
(Palo Alto) This specific downloader, Cmstar, is associated with the Lurid downloader also known as ‘{{Enfal}}’. Cmstar was named for the log message ‘CM**’ used by the downloader.

The Cmstar downloader starts by manually building its import address table (IAT), much like shellcode would; however, it uses a rather unique technique. Instead of finding API function names based on their hashed values, this malware enumerates libraries’ export address table (EAT) and searches for the name of the API function the payload needs to load by using a character to offset array. The payload pairs several comma-separated lists of characters with comma-separated lists of numbers. Each list of characters consists of the set found within the API function name the payload seeks to add to its IAT, while the corresponding list of numbers specifies the offset in the function name where those characters should be placed.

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
- https://unit42.paloaltonetworks.com/cmstar-downloader-lurid-and-enfals-new-cousin/
- https://researchcenter.paloaltonetworks.com/2016/03/digital-quartermaster-scenario-demonstrated-in-attacks-against-the-mongolian-government/
- https://researchcenter.paloaltonetworks.com/2017/09/unit42-threat-actors-target-government-belarus-using-cmstar-trojan
- https://www.votiro.com/single-post/2018/02/13/New-campaign-targeting-Ukrainians-holds-secrets-in-documents-properties

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Vicious Panda](../actors/vicious-panda.md)
