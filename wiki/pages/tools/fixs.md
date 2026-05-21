# FiXS

## Aliases
- None

## Description
(Metabase Q) Metabase Q recently identified a new malware that is currently affecting Mexican banks. Due to it’s code name in the binary, we dubbed it FiXS.

It is not clear yet what the vector for the initial infection is. However, since FiXS utilizes an external keyboard (similar to Ploutus), we anticipate that it follows a similar methodology. In the case of Ploutus, a person with access to these teller machines physically connects an external keyboard to to the ATM for the attack to commence.

So far, we have identified some key relevant characteristics of FiXS malware:
• It instructs the ATM to dispense money 30 minutes after the last ATM reboot
• It is hidden inside another not-malicious-looking program
• It is vendor-agnostic targeting any ATM that supports CEN XFS
• It interacts with the crooks via external keyboard
• It waits for the Cassettes to be loaded to start dispensing
• It contains Russian metadata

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
- https://www.metabaseq.com/fixs-atms-malware/

## Graph Relationships
- None

## Used By Threat Actors (0)
- None
