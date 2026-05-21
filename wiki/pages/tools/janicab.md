# Janicab

## Aliases
- None

## Description
(F-Secure) For Windows OS, this malware was delivered via a document that exploited CVE-2012-0158. In addition, we've also seen it delivered in a form of a Microsoft Shell Link (.lnk) file that drops an embedded encoded VBScript, sometime from 2013 until recently.

There are several tricks the dropper uses for obfuscating its purpose:

- Filename with double extension (Example: .jpg.lnk or .doc.lnk)
- Using the icon of notepad.exe (instead of the default, cmd.exe)
- Possibly sensitive data zeroed out, for example, machine identifier and relative path

But the most interesting part is the use of an undocumented method for hiding the command line argument string from Windows explorer. Typically, the target and its arguments are visible in Windows explorer as a single string in the shortcut properties, when the user right-clicks on the shortcut icon. However, the command line argument is not visible in this scenario.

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
- https://archive.f-secure.com/weblog/archives/00002803.html
- https://archive.f-secure.com/weblog/archives/00002576.html
- https://securelist.com/deathstalker-mercenary-triumvirate/98177/
- https://www.macmark.de/blog/osx_blog_2013-08-a.php
- https://sec0wn.blogspot.com/2018/12/powersing-from-lnk-files-to-janicab.html

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Deceptikons, DeathStalker](../actors/deceptikons-deathstalker.md)
