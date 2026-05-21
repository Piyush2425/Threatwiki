# Snowglobe, Animal Farm

## Aliases
- Snowglobe
- Animal Farm
- SIG20
- ATK 8

## Description
(GData) The revelation about the existence of yet another potentially nation-state driven spyware occurred in March 2014 when Le Monde first published information about top secret slides originating from 2011 and part of their content. But the slides Le Monde published revealed only a small part of the picture – several slides were cut out, some information was redacted. Germany’s Der Spiegel re-published the slide set with far less deletions recently, in January 2015, and therefore gave a deeper insight about what CSEC actually says they have tracked down.

The newly published documents reveal: the so called operation SNOWGLOBE, was discovered in 2009 (slide 9) and consists of three different “implants”, two were dubbed snowballs and one “more sophisticated implant, discovered in mid-2010” is tagged as snowman (slide 7). According to slide 22, “CSEC assesses, with moderate certainty, SNOWGLOBE to be a state-sponsored CNO [Cyber Network Operation] effort, put forth by a French intelligence agency.” The information given dates back to 2011 and nothing else has been published since. Now that specific Babar samples have been identified and analyzed, there might be new information, also with regards to similarities or differences between the two Remote Administration Tools (RATs) EvilBunny and Babar.

## Motivation
- Information theft and espionage

## Known Tools
- [Babar](../tools/babar.md) (used by 1 threat actors)
- [Casper](../tools/casper.md) (used by 1 threat actors)
- [Chocopop](../tools/chocopop.md) (used by 1 threat actors)
- [Dino](../tools/dino.md) (used by 1 threat actors)
- [EvilBunny](../tools/evilbunny.md) (used by 1 threat actors)
- [Nbot](../tools/nbot.md) (used by 1 threat actors)
- [Tafacalou](../tools/tafacalou.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Babar](../tools/babar.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Casper](../tools/casper.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Chocopop](../tools/chocopop.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Dino](../tools/dino.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[EvilBunny](../tools/evilbunny.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Nbot](../tools/nbot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Tafacalou](../tools/tafacalou.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- France

## Sectors
- Defense
- Government
- Media
- private sectors

## References
- https://www.gdatasoftware.com/blog/2015/02/24270-babar-espionage-software-finally-found-and-put-under-the-microscope
- https://resources.infosecinstitute.com/animal-farm-apt-and-the-shadow-of-france-intelligence/
- https://www.welivesecurity.com/2015/06/30/dino-spying-malware-analyzed/

## Graph Relationships
- USES -> tool: `babar`
- USES -> tool: `casper`
- USES -> tool: `dino`
- USES -> tool: `evilbunny`
- USES -> tool: `tafacalou`
- USES -> tool: `nbot`
- USES -> tool: `chocopop`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- TARGETS -> sector: `media`
- TARGETS -> sector: `private-sectors`
- OPERATES_IN -> country: `france`

