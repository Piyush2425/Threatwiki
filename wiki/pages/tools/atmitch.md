# ATMitch

## Aliases
- None

## Description
(Kaspersky) The malware, which we have dubbed ATMitch, is fairly straightforward. Once remotely installed and executed via Remote Desktop Connection (RDP) access to the ATM from within the bank, the malware looks for the “command.txt” file that should be located in the same directory as the malware and created by the attacker.

After execution, ATMitch writes the results of this command to the log file and removes “command.txt” from the ATM’s hard drive.

The malware uses the standard XFS library to control the ATM. It should be noted that it works on every ATM that supports the XFS library (which is the vast majority).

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
- https://securelist.com/atmitch-remote-administration-of-atms/77918/
- https://blog.yoroi.company/research/atmitch-new-evidence-spotted-in-the-wild/
- https://documents.trendmicro.com/assets/white_papers/wp-cashing-in-on-atm-malware.pdf

## Graph Relationships
- None

## Used By Threat Actors (0)
- None
