# Operation Domino, Operation Kremlin

## Aliases
- Operation Domino
- Operation Kremlin

## Description
(Clearsky) ClearSky researchers identified a malicious “.docx” file that was uploaded to VirusTotal from Russia in mid-December. The file contains an obfuscated URL to a remote template which contains malicious VBA, eventually leading to the execution of VBS on the infected machine. The attack’s purpose is to stealthily exfiltrate information without running any external executables on the system.

Notably, the process is escalated on a certain day of the week, suggesting a possible familiarity with the intended victim or victims.

We estimate with medium confidence that the same threat actor responsible for the attacks described in this paper also conducted an attack named “Operation Domino” that occurred earlier in 2020.

We decided to name the operation “Kremlin” due to the use of a parameter named “kreml” in the “poslai” (meaning send in Russian) function that exfiltrates the data.

## Motivation
- Information theft and espionage

## Known Tools
- None

## Threat Actor Interconnection Index
- None

## Related Groups
- None

## Operations
- {'date': '2020-09', 'activity': 'Operation “Domino”\nhttps://ti.dbappsecurity.com.cn/blog/index.php/2020/09/18/operation-domino/'}
- {'date': '2020-12', 'activity': 'Operation “Kremlin”\nhttps://www.clearskysec.com/operation-kremlin/'}

## Countries
- Russia

## Sectors
- None

## References
- https://www.clearskysec.com/operation-kremlin/

## Graph Relationships
- RELATED_TO -> operation: `date-2020-09-activity-operation-domino-nhttps-ti-dbappsecurity-com-cn-blog-index-ph-7864cd523d33`
- RELATED_TO -> operation: `date-2020-12-activity-operation-kremlin-nhttps-www-clearskysec-com-operation-kremlin`
- OPERATES_IN -> country: `russia`

