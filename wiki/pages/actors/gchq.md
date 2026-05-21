# GCHQ

## Aliases
- Government Communications Headquarters

## Description
(Wikipedia) GCHQ gains its intelligence by monitoring a wide variety of communications and other electronic signals. For this, a number of stations have been established in the UK and overseas. The listening stations are at Cheltenham itself, Bude, Scarborough, Ascension Island, and with the United States at Menwith Hill. Ayios Nikolaos Station in Cyprus is run by the British Army for GCHQ.

As revealed by Edward Snowden in The Guardian, GCHQ spied on foreign politicians visiting the 2009 G-20 London Summit by eavesdropping phonecalls and emails and monitoring their computers, and in some cases even ongoing after the summit via keyloggers that had been installed during the summit.

Other publicly exposed major APT activities from GCHQ involve the wholesale worldwide spying from programs such as, together with {{Equation Group}}, INCENSER, where various international Internet trunks were tapped.

## Motivation
- Information theft and espionage

## Known Tools
- [Regin](../tools/regin.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[Regin](../tools/regin.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Equation Group](../actors/equation-group.md)

## Related Groups
- None

## Operations
- {'date': '2009', 'activity': "GCHQ intercepted foreign politicians' communications at G20 summits\nhttps://www.theguardian.com/uk/2013/jun/16/gchq-intercepted-communications-g20-summits"}
- {'date': '2010', 'activity': 'Operation Socialist\nBreach of the infrastructure of the Belgian telecommunications company Belgacom.\nhttps://theintercept.com/2014/12/13/belgacom-hack-gchq-inside-story/'}

## Countries
- UK

## Sectors
- Government
- Telecommunications

## References
- https://en.wikipedia.org/wiki/GCHQ
- https://www.electrospaces.net/2014/11/incenser-or-how-nsa-and-gchq-are.html

## Graph Relationships
- USES -> tool: `regin`
- RELATED_TO -> operation: `date-2009-activity-gchq-intercepted-foreign-politicians-communications-at-g20-summi-618781f73beb`
- RELATED_TO -> operation: `date-2010-activity-operation-socialist-nbreach-of-the-infrastructure-of-the-belgian-8cf0e6800570`
- TARGETS -> sector: `government`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `uk`

