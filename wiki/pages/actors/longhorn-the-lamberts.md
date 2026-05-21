# Longhorn, The Lamberts

## Aliases
- Longhorn
- The Lamberts
- Platinum Terminal
- APT-C-39

## Description
A subgroup of the {{CIA}}.

Some operations and tooling used by this group were exposed in the {{[Vault 7/8]}} leaks on WikiLeaks in 2017.

(Symantec) Longhorn has been active since at least 2011. It has used a range of back door Trojans in addition to zero-day vulnerabilities to compromise its targets. Longhorn has infiltrated governments and internationally operating organizations, in addition to targets in the financial, telecoms, energy, aerospace, information technology, education, and natural resources sectors. All of the organizations targeted would be of interest to a nation-state attacker.

Longhorn has infected 40 targets in at least 16 countries across the Middle East, Europe, Asia, and Africa. On one occasion a computer in the United States was compromised but, following infection, an uninstaller was launched within hours, which may indicate this victim was infected unintentionally.

Longhorn’s malware appears to be specifically built for espionage-type operations, with detailed system fingerprinting, discovery, and exfiltration capabilities. The malware uses a high degree of operational security, communicating externally at only select times, with upload limits on exfiltrated data, and randomization of communication intervals—all attempts to stay under the radar during intrusions.

For C&C servers, Longhorn typically configures a specific domain and IP address combination per target. The domains appear to be registered by the attackers; however they use privacy services to hide their real identity. The IP addresses are typically owned by legitimate companies offering virtual private server (VPS) or webhosting services. The malware communicates with C&C servers over HTTPS using a custom underlying cryptographic protocol to protect communications from identification.

## Motivation
- Information theft and espionage

## Known Tools
- [Lambert](../tools/lambert.md) (used by 2 threat actors)
- [Black Lambert](../tools/black-lambert.md) (used by 1 threat actors)
- [Blue Lambert](../tools/blue-lambert.md) (used by 1 threat actors)
- [Corentry](../tools/corentry.md) (used by 1 threat actors)
- [Cyan Lambert](../tools/cyan-lambert.md) (used by 1 threat actors)
- [everything-in-the-vault-7-8-archives](../tools/everything-in-the-vault-7-8-archives.md) (used by 1 threat actors)
- [Gray Lambert](../tools/gray-lambert.md) (used by 1 threat actors)
- [Green Lambert](../tools/green-lambert.md) (used by 1 threat actors)
- [Magenta Lambert](../tools/magenta-lambert.md) (used by 1 threat actors)
- [Pink Lambert](../tools/pink-lambert.md) (used by 1 threat actors)
- [Purple Lambert](../tools/purple-lambert.md) (used by 1 threat actors)
- [Silver Lambert](../tools/silver-lambert.md) (used by 1 threat actors)
- [Violet Lambert](../tools/violet-lambert.md) (used by 1 threat actors)
- [White Lambert](../tools/white-lambert.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Lambert](../tools/lambert.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Equation Group](../actors/equation-group.md)
- **[Black Lambert](../tools/black-lambert.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Blue Lambert](../tools/blue-lambert.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Corentry](../tools/corentry.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Cyan Lambert](../tools/cyan-lambert.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[everything-in-the-vault-7-8-archives](../tools/everything-in-the-vault-7-8-archives.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Gray Lambert](../tools/gray-lambert.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Green Lambert](../tools/green-lambert.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Magenta Lambert](../tools/magenta-lambert.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Pink Lambert](../tools/pink-lambert.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Purple Lambert](../tools/purple-lambert.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Silver Lambert](../tools/silver-lambert.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Violet Lambert](../tools/violet-lambert.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[White Lambert](../tools/white-lambert.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- USA

## Sectors
- Aerospace
- Aviation
- Education
- Energy
- Financial
- Government
- IT
- Oil and gas
- Research
- Telecommunications

## References
- https://www.symantec.com/connect/blogs/longhorn-tools-used-cyberespionage-group-linked-vault-7
- https://securelist.com/unraveling-the-lamberts-toolkit/77990/
- http://blogs.360.cn/post/APT-C-39_CIA_EN.html
- https://github.com/RedDrip7/APT_Digital_Weapon/tree/master/Lamberts

## Graph Relationships
- USES -> tool: `black-lambert`
- USES -> tool: `blue-lambert`
- USES -> tool: `corentry`
- USES -> tool: `cyan-lambert`
- USES -> tool: `gray-lambert`
- USES -> tool: `green-lambert`
- USES -> tool: `lambert`
- USES -> tool: `magenta-lambert`
- USES -> tool: `pink-lambert`
- USES -> tool: `purple-lambert`
- USES -> tool: `silver-lambert`
- USES -> tool: `violet-lambert`
- USES -> tool: `white-lambert`
- USES -> tool: `everything-in-the-vault-7-8-archives`
- TARGETS -> sector: `aerospace`
- TARGETS -> sector: `aviation`
- TARGETS -> sector: `education`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `it`
- TARGETS -> sector: `oil-and-gas`
- TARGETS -> sector: `research`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `usa`

