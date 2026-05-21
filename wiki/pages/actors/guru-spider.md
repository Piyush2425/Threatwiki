# Guru Spider

## Aliases
- None

## Description
(Forcepoint) Quant is not new or a very novel piece of malware: we covered the basics of it last year when it was first advertised by its creator, MrRaiX, and began to emerge in the wild. However, analysis of the newly obtained samples quickly revealed some differences to the previously documented Quant-based Locky and Pony campaigns. Further, these newest samples all appeared to attempt to download the same payload files from the C2 server after their initial connection.

## Motivation
- Financial gain

## Known Tools
- [Madness PRO DDoS](../tools/madness-pro-ddos.md) (used by 1 threat actors)
- [MBS BTC Stealer](../tools/mbs-btc-stealer.md) (used by 1 threat actors)
- [MKL Pro Keylogger](../tools/mkl-pro-keylogger.md) (used by 1 threat actors)
- [Quant Loader](../tools/quant-loader.md) (used by 1 threat actors)
- [Z*Stealer](../tools/z-stealer.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Madness PRO DDoS](../tools/madness-pro-ddos.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MBS BTC Stealer](../tools/mbs-btc-stealer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MKL Pro Keylogger](../tools/mkl-pro-keylogger.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Quant Loader](../tools/quant-loader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Z*Stealer](../tools/z-stealer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2016-09', 'activity': "On September 1, 2016 a new trojan downloader became available to purchase on various Russian underground forums. Named 'Quant Loader' by its creator, the downloader has already been used to distribute the Locky Zepto crypto-ransomware, and Pony (aka Fareit) malware families.\nhttps://www.forcepoint.com/blog/x-labs/locky-distributor-uses-newly-released-quant-loader-sold-russian-underground"}
- {'date': '2018-03', 'activity': 'QuantLoader is a Trojan downloader that has been available for sale on underground forums for quite some time now. It has been used in campaigns serving a range of malware, including ransomware, Banking Trojans, and RATs. The campaign that we are going to analyze is serving a BackDoor.\nhttps://blog.malwarebytes.com/threat-analysis/2018/03/an-in-depth-malware-analysis-of-quantloader/'}
- {'date': '2018-03', 'activity': 'Barracuda Threat Spotlight: New URL File Outbreak Could be a Ransomware Attempt\nhttps://blog.barracuda.com/2018/04/10/barracuda-threat-spotlight-new-url-file-outbreak-could-be-a-ransomware-attempt/'}

## Countries
- Russia

## Sectors
- None

## References
- https://www.forcepoint.com/blog/x-labs/locky-distributor-uses-newly-released-quant-loader-sold-russian-underground
- https://www.forcepoint.com/zh-hant/blog/security-labs/quantize-or-capitalize

## Graph Relationships
- USES -> tool: `madness-pro-ddos`
- USES -> tool: `mbs-btc-stealer`
- USES -> tool: `mkl-pro-keylogger`
- USES -> tool: `quant-loader`
- USES -> tool: `z-stealer`
- RELATED_TO -> operation: `date-2016-09-activity-on-september-1-2016-a-new-trojan-downloader-became-available-f010b4ef5bb0`
- RELATED_TO -> operation: `date-2018-03-activity-quantloader-is-a-trojan-downloader-that-has-been-available-fo-dee8b81c9d3a`
- RELATED_TO -> operation: `date-2018-03-activity-barracuda-threat-spotlight-new-url-file-outbreak-could-be-a-r-2846271051e8`
- OPERATES_IN -> country: `russia`

