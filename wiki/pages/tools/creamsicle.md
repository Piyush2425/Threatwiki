# Creamsicle

## Aliases
- None

## Description
(FireEye) CREAMSICLE attempts to download an encoded executable from a specified location.

The downloaded file is decoded, written to disk as %APPDATA%\Norton360\Engine\5.1.0.29\ccSvcHst.exe, and padded with 51,200,000 null bytes. CREAMSICLE does not appear to execute the downloaded file, presumably relying on Windows to do so (using the shortcut file in the user’s Startup folder) the next time the user logs in.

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
- https://media.kasperskycontenthub.com/wp-content/uploads/sites/43/2015/05/20081935/rpt-apt30.pdf

## Graph Relationships
- None

## Used By Threat Actors (2)
- [APT 30, Override Panda](../actors/apt-30-override-panda.md)
- [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
