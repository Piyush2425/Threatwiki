# Equation Group

## Aliases
- Tilded Team
- Platinum Colony
- APT-C-40
- G0020

## Description
(Ars Technica) Kaspersky researchers have documented 500 infections by Equation Group in at least 42 countries, with Iran, Russia, Pakistan, Afghanistan, India, Syria, and Mali topping the list. Because of a self-destruct mechanism built into the malware, the researchers suspect that this is just a tiny percentage of the total; the actual number of victims likely reaches into the tens of thousands.

A long list of almost superhuman technical feats illustrate Equation Group’s extraordinary skill, painstaking work, and unlimited resources. They include:
• The use of virtual file systems, a feature also found in the highly sophisticated Regin malware. Recently published documents provided by Ed Snowden indicate that the NSA used Regin to infect the partly state-owned Belgian firm Belgacom.
• The stashing of malicious files in multiple branches of an infected computer’s registry. By encrypting all malicious files and storing them in multiple branches of a computer’s Windows registry, the infection was impossible to detect using antivirus software.
• Redirects that sent iPhone users to unique exploit Web pages. In addition, infected machines reporting to Equation Group command servers identified themselves as Macs, an indication that the group successfully compromised both iOS and OS X devices.
• The use of more than 300 Internet domains and 100 servers to host a sprawling command and control infrastructure.
• USB stick-based reconnaissance malware to map air-gapped networks, which are so sensitive that they aren’t connected to the Internet. Both Stuxnet and the related Flame malware platform also had the ability to bridge airgaps.
• An unusual if not truly novel way of bypassing code-signing restrictions in modern versions of Windows, which require that all third-party software interfacing with the operating system kernel be digitally signed by a recognized certificate authority. To circumvent this restriction, Equation Group malware exploited a known vulnerability in an already signed driver for CloneCD to achieve kernel-level code execution.

Taken together, the accomplishments led Kaspersky researchers to conclude that Equation Group is probably the most sophisticated computer attack group in the world, with technical skill and resources that rival the groups that developed Stuxnet and the Flame espionage malware in {{Operation Olympic Games}}.

Other publicly exposed major APT activities from the NSA involve the wholesale worldwide spying from programs such as PRISM and, together with {{GCHQ}}, INCENSER, where various international Internet trunks were tapped.

China's Ministry of State Security (MSS) has accused the U.S. of breaking into Huawei's servers, stealing critical data, and implanting backdoors since 2009, amid mounting geopolitical tensions between the two countries.

## Motivation
- Information theft and espionage
- Sabotage and destruction

## Known Tools
- [DoublePulsar](../tools/doublepulsar.md) (used by 6 threat actors)
- [Lambert](../tools/lambert.md) (used by 2 threat actors)
- [Regin](../tools/regin.md) (used by 2 threat actors)
- [Bvp47](../tools/bvp47.md) (used by 1 threat actors)
- [DanderSpritz](../tools/danderspritz.md) (used by 1 threat actors)
- [DarkPulsar](../tools/darkpulsar.md) (used by 1 threat actors)
- [DOUBLEFANTASY](../tools/doublefantasy.md) (used by 1 threat actors)
- [DoubleFeature](../tools/doublefeature.md) (used by 1 threat actors)
- [Duqu](../tools/duqu.md) (used by 1 threat actors)
- [EQUATIONDRUG](../tools/equationdrug.md) (used by 1 threat actors)
- [EQUATIONLASER](../tools/equationlaser.md) (used by 1 threat actors)
- [FANNY](../tools/fanny.md) (used by 1 threat actors)
- [Flame](../tools/flame.md) (used by 1 threat actors)
- [GRAYFISH](../tools/grayfish.md) (used by 1 threat actors)
- [GROK](../tools/grok.md) (used by 1 threat actors)
- [many-others](../tools/many-others.md) (used by 1 threat actors)
- [OddJob](../tools/oddjob.md) (used by 1 threat actors)
- [TRIPLEFANTASY](../tools/triplefantasy.md) (used by 1 threat actors)
- [UNITEDRAKE](../tools/unitedrake.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[DoublePulsar](../tools/doublepulsar.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [Calypso](../actors/calypso.md)
  - [Lazarus Group, Hidden Cobra, Labyrinth Chollima](../actors/lazarus-group-hidden-cobra-labyrinth-chollima.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
  - [Wicked Spider, APT 22](../actors/wicked-spider-apt-22.md)
- **[Lambert](../tools/lambert.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Longhorn, The Lamberts](../actors/longhorn-the-lamberts.md)
- **[Regin](../tools/regin.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [GCHQ](../actors/gchq.md)
- **[Bvp47](../tools/bvp47.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DanderSpritz](../tools/danderspritz.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DarkPulsar](../tools/darkpulsar.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DOUBLEFANTASY](../tools/doublefantasy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DoubleFeature](../tools/doublefeature.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Duqu](../tools/duqu.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[EQUATIONDRUG](../tools/equationdrug.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[EQUATIONLASER](../tools/equationlaser.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[FANNY](../tools/fanny.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Flame](../tools/flame.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[GRAYFISH](../tools/grayfish.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[GROK](../tools/grok.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[many-others](../tools/many-others.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[OddJob](../tools/oddjob.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TRIPLEFANTASY](../tools/triplefantasy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[UNITEDRAKE](../tools/unitedrake.md)**: used by **1** threat actors.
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
- Defense
- Education
- Energy
- Government
- Media
- Oil and gas
- Telecommunications
- Transportation
- Nanotechnology, Nuclear research, Islamic activists and scholars, and companies developing cryptographic technologies

## References
- https://media.kasperskycontenthub.com/wp-content/uploads/sites/43/2018/03/08064459/Equation_group_questions_and_answers.pdf
- https://arstechnica.com/information-technology/2015/02/how-omnipotent-hackers-tied-to-the-nsa-hid-for-14-years-and-were-found-at-last/
- https://en.wikipedia.org/wiki/Equation_Group
- https://en.wikipedia.org/wiki/PRISM_(surveillance_program)
- https://www.electrospaces.net/2014/11/incenser-or-how-nsa-and-gchq-are.html
- https://www.inversecos.com/2025/02/an-inside-look-at-nsa-equation-group.html

## Graph Relationships
- USES -> tool: `bvp47`
- USES -> tool: `danderspritz`
- USES -> tool: `darkpulsar`
- USES -> tool: `doublefantasy`
- USES -> tool: `doublefeature`
- USES -> tool: `doublepulsar`
- USES -> tool: `duqu`
- USES -> tool: `equationdrug`
- USES -> tool: `equationlaser`
- USES -> tool: `fanny`
- USES -> tool: `flame`
- USES -> tool: `grayfish`
- USES -> tool: `grok`
- USES -> tool: `lambert`
- USES -> tool: `oddjob`
- USES -> tool: `regin`
- USES -> tool: `triplefantasy`
- USES -> tool: `unitedrake`
- USES -> tool: `many-others`
- TARGETS -> sector: `aerospace`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `education`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `government`
- TARGETS -> sector: `media`
- TARGETS -> sector: `oil-and-gas`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `transportation`
- TARGETS -> sector: `nanotechnology-nuclear-research-islamic-activists-and-scholars-and-companies-develo-1e1855dff0e2`
- OPERATES_IN -> country: `usa`

