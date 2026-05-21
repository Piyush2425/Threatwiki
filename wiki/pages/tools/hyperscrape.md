# HYPERSCRAPE

## Aliases
- None

## Description
(Google) HYPERSCRAPE requires the victim’s account credentials to run using a valid, authenticated user session the attacker has hijacked, or credentials the attacker has already acquired. It spoofs the user agent to look like an outdated browser, which enables the basic HTML view in Gmail. Once logged in, the tool changes the account’s language settings to English and iterates through the contents of the mailbox, individually downloading messages as .eml files and marking them unread. After the program has finished downloading the inbox, it reverts the language back to its original settings and deletes any security emails from Google. Earlier versions contained the option to request data from Google Takeout, a feature which allows users to export their data to a downloadable archive file.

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
- https://blog.google/threat-analysis-group/new-iranian-apt-data-extraction-tool/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
