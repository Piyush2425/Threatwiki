# XDUpload

## Aliases
- None

## Description
(ESET) Like {{XDMonitor}}, XDUpload monitors removable drives and takes regular screenshots. The additional feature is that it will collect a list of files that are hard coded in the binary, as shown in Figure 11, and then upload the list to the C&C server. It uses %TEMP%\fl637136486220077590.data to keep track of how many files from the static list have been uploaded.
We believe that the operators are checking the list of files from the C: drive, sent by {{XDList}}, and then selecting the ones that seem most interesting to them for exfiltration. What is surprising is that the paths are directly hard coded in the samples and not retrieved dynamically by a request to the C&C server. Thus, to collect additional files, the operators need to modify their source code, recompile and drop a new version of the plug-in on the victim’s machine.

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
- https://vblocalhost.com/uploads/VB2020-Faou-Labelle.pdf

## Graph Relationships
- None

## Used By Threat Actors (1)
- [XDSpy](../actors/xdspy.md)
