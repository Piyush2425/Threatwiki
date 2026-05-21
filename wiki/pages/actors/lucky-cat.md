# Lucky Cat

## Aliases
- None

## Description
(Symantec) A series of attacks, targeting both Indian military research and south Asian shipping organizations, demonstrate the minimum level of effort required to successfully compromise a target and steal sensitive information. The attackers use very simple malware, which required little development time or skills, in conjunction with freely available Web hosting, to implement a highly effective attack. It is a case of the attackers obtaining a maximum return on their investment. The attack shows how an intelligent attacker does not need to be particularly technically skilled in order to steal the information they are after. The attack begins, as is often the case, with an email sent to the victim. A malicious document is attached to the email, which, when loaded, activates the malware.  The attackers use tailored emails to encourage the victim to open the email. For example, one email sent to an academic claimed to be a call for papers for a conference (CFP).

The vast majority of the victims were based in India, with some in Malaysia. The victim industry was mostly military research and also shipping based in the Arabian and South China seas. In some instances the attackers appeared to have a clear goal, whereby specific files were retrieved from certain compromised computers. In other cases, the attackers used more of a ‘shotgun’ like approach, copying every file from a computer. Military technologies were obviously the focus of one particular attack with what appeared to be source code stolen. 45 different attacker IP addresses were observed. Out of those, 43 were within the same IP address range based in Sichuan province, China. The remaining two were based in South Korea. The pattern of attacker connections implies that the IP addresses are being used as a VPN, probably in an attempt to render the attackers anonymous.

The attacks have been active from at least April 2011 up to February 2012. The attackers are intelligent and focused, employing the minimum amount of work necessary for the maximum gain. They do not use zero day exploits or complicated threats, instead they rely on effective social engineering and lax security measures on the part of the victims.

## Motivation
- Information theft and espionage

## Known Tools
- [Comfoo](../tools/comfoo.md) (used by 2 threat actors)
- [WMI Ghost](../tools/wmi-ghost.md) (used by 2 threat actors)
- [Lucky Cat](../tools/lucky-cat.md) (used by 1 threat actors)
- [Sojax](../tools/sojax.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Comfoo](../tools/comfoo.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
- **[WMI Ghost](../tools/wmi-ghost.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Lotus Blossom, Spring Dragon, Thrip](../actors/lotus-blossom-spring-dragon-thrip.md)
- **[Lucky Cat](../tools/lucky-cat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Sojax](../tools/sojax.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Aerospace
- Defense
- Engineering
- Shipping and Logistics
- Tibetan activists

## References
- https://www.symantec.com/content/en/us/enterprise/media/security_response/whitepapers/the_luckycat_hackers.pdf
- https://www.trendmicro.de/cloud-content/us/pdfs/security-intelligence/white-papers/wp_luckycat_redux.pdf

## Graph Relationships
- USES -> tool: `comfoo`
- USES -> tool: `lucky-cat`
- USES -> tool: `sojax`
- USES -> tool: `wmi-ghost`
- TARGETS -> sector: `aerospace`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `engineering`
- TARGETS -> sector: `shipping-and-logistics`
- TARGETS -> sector: `tibetan-activists`
- OPERATES_IN -> country: `china`

