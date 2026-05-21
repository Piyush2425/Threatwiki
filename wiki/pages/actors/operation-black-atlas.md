# Operation Black Atlas

## Aliases
- None

## Description
(Trend Micro) With the coming holidays also come news of various credit card breaches that endanger the data of many industries and their customers. High-profile breaches, such as that of the Hilton Hotel and other similar establishments, were accomplished using point-of-sale (PoS) malware, leading many to fear digital threats on brick-and-mortar retailers this Thanksgiving, Black Friday, Cyber Monday, and the rest of the holiday season. Researchers also found a broad campaign that uses the modular ModPOS malware to steal payment card data from retailers in the US.

However, from what we have seen, it is not only retailers in the US that are at risk of breaches. Our researchers recently found an early version of a potentially powerful, adaptable, and invisible botnet that seeks out PoS systems within networks. It has already extended its reach to small and medium sized business networks all over the world, including a healthcare organization in the US. We are calling this operation Black Atlas, in reference to BlackPOS, the malware primarily used in this operation.

Operation Black Atlas has been around since September 2015, just in time to plant its seeds before the holiday season. Its targets include businesses in the healthcare, retail, and more industries which rely on card payment systems.

## Motivation
- Financial crime

## Known Tools
- [BlackPOS](../tools/blackpos.md) (used by 2 threat actors)
- [Alina POS](../tools/alina-pos.md) (used by 1 threat actors)
- [Gorynych](../tools/gorynych.md) (used by 1 threat actors)
- [ModPOS](../tools/modpos.md) (used by 1 threat actors)
- [NewPosThings](../tools/newposthings.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[BlackPOS](../tools/blackpos.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
- **[Alina POS](../tools/alina-pos.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Gorynych](../tools/gorynych.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ModPOS](../tools/modpos.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[NewPosThings](../tools/newposthings.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Financial
- Healthcare
- Hospitality
- Manufacturing
- Retail

## References
- https://blog.trendmicro.com/trendlabs-security-intelligence/operation-black-atlas-endangers-in-store-card-payments-and-smbs-worldwide-switches-between-blackpos-and-other-tools/
- https://blog.trendmicro.com/trendlabs-security-intelligence/operation-black-atlas-part-2-tools-and-malware-used-and-how-to-detect-them/

## Graph Relationships
- USES -> tool: `alina-pos`
- USES -> tool: `blackpos`
- USES -> tool: `gorynych`
- USES -> tool: `modpos`
- USES -> tool: `newposthings`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `hospitality`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `retail`
- OPERATES_IN -> country: `unknown`

