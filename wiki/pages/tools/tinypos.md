# TinyPOS

## Aliases
- None

## Description
(Forcepoint) It all starts with the delivery of a small loader called {{TinyLoader}}, an obfuscated executable withsimple -yet powerful- downloader functionality. Upon execution, it will first brute force its own decryption key (a 32-bit value, meaning this takes a fraction of second on modern PCs) before using this to decrypt the main program code.

Code-wise the POS component is very similar to the loader, except there is no additional encryption, as whenever it is delivered the operators are almost certain -due to the pre-filtering above- that a valuable target has been identified.
This component works like any other POS memory scraper: opening processes based on either a predefined black or whitelist of process names, creating a new thread for each matching one and scanning their full memory range for Track 1 and Track 2 credit card data. If such data is found, first it will be verified by the Luhn algorithm for integrity, then it will be encrypted by a pre-defined key (another 32 or 64-bit value stored in the POS binary itself) and either sent to yet another C2 identified, again, by IP/port combination or it will be saved locally.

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
- https://www.forcepoint.com/sites/default/files/resources/files/report-tinypos-analysis-en.pdf
- https://blog.talosintelligence.com/2019/11/c2-with-it-all.html
- https://www.carbonblack.com/2020/05/21/tau-technical-report-new-attack-combines-tinypos-with-living-off-the-land-techniques-for-scraping-credit-card-data/
- https://github.com/carbonblack/tau-tools/tree/master/malware_specific/TinyPOS

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Tiny Spider](../actors/tiny-spider.md)
