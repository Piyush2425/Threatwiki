# PinchDuke

## Aliases
- None

## Description
(F-Secure) The PinchDuke toolset consists of multiple loaders and a core information stealer trojan. The loaders associated with the PinchDuke toolset have also been observed being used with {{CosmicDuke}}.

The PinchDuke information stealer gathers system configuration information, steals user credentials, and collects user files from the compromised host transferring these via HTTP(S) to a C&C server. We believe PinchDuke’s credential stealing functionality is based on the source code of the Pinch credential stealing malware (also known as LdPinch) that was developed in the early 2000s and has later been openly distributed on underground forums.

Credentials targeted by PinchDuke include ones associated with the following software or services:
• The Bat!
• Yahoo!
• Mail.ru
• Passport.Net
• Google Talk
• Netscape Navigator
• Mozilla Firefox
• Mozilla Thunderbird
• Internet Explorer
• Microsoft Outlook
• WinInet Credential Cache
• Lightweight Directory Access Protocol (LDAP)

PinchDuke will also search for files that have been created within a predefined timeframe and whose file extension is present in a predefined list.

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
- https://blog-assets.f-secure.com/wp-content/uploads/2020/03/18122307/F-Secure_Dukes_Whitepaper.pdf

## Graph Relationships
- None

## Used By Threat Actors (1)
- [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
