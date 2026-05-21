# Poison Carp, Evil Eye

## Aliases
- Poison Carp
- Evil Eye
- Earth Empusa
- Red Dev 16
- EvilBamboo
- Sentinel Taurus

## Description
(Citizen Lab)
• Between November 2018 and May 2019, senior members of Tibetan groups received malicious links in individually tailored WhatsApp text exchanges with operators posing as NGO workers, journalists, and other fake personas. The links led to code designed to exploit web browser vulnerabilities to install spyware on iOS and Android devices, and in some cases to OAuth phishing pages. This campaign was carried out by what appears to be a single operator that we call POISON CARP.
• We observed POISON CARP employing a total of eight Android browser exploits and one Android spyware kit, as well as one iOS exploit chain and iOS spyware. None of the exploits that we observed were zero days. POISON CARP overlaps with two recently reported campaigns against the Uyghur community. The iOS exploit and spyware we observed was used in watering hole attacks reported by Google Project Zero, and a website used to serve exploits by POISON CARP was also observed in a campaign called “Evil Eye” reported by Volexity. The Android malware used in the campaign is a fully featured spyware kit that has not been previously documented.
• POISON CARP appears to have used Android browser exploits from a variety of sources. In one case, POISON CARP used a working exploit publicly released by Exodus Intelligence for a Google Chrome bug that was fixed in source, but whose patch had not yet been distributed to Chrome users. In other cases, POISON CARP used lightly modified versions of Chrome exploit code published on the personal GitHub pages of a member of Qihoo 360’s Vulcan Team, a member of Tencent’s Xuanwu Lab, and by a Google Project Zero member on the Chrome Bug Tracker.
• This campaign is the first documented case of one-click mobile exploits used to target Tibetan groups, and reflects an escalation in the sophistication of digital espionage threats targeting the community.

## Motivation
- Information theft and espionage

## Known Tools
- [MOONSHINE](../tools/moonshine.md) (used by 2 threat actors)
- [ActionSpy](../tools/actionspy.md) (used by 1 threat actors)
- [BadBazaar](../tools/badbazaar.md) (used by 1 threat actors)
- [BADSIGNAL](../tools/badsignal.md) (used by 1 threat actors)
- [BADSOLAR](../tools/badsolar.md) (used by 1 threat actors)
- [Bourbon](../tools/bourbon.md) (used by 1 threat actors)
- [IceCube](../tools/icecube.md) (used by 1 threat actors)
- [IRONSQUIRREL](../tools/ironsquirrel.md) (used by 1 threat actors)
- [PoisonCarp](../tools/poisoncarp.md) (used by 1 threat actors)
- [Scotch](../tools/scotch.md) (used by 1 threat actors)
- [several-exploits-in-ios-android-and-google-chrome](../tools/several-exploits-in-ios-android-and-google-chrome.md) (used by 1 threat actors)
- [Whisky](../tools/whisky.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[MOONSHINE](../tools/moonshine.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Earth Minotaur](../actors/earth-minotaur.md)
- **[ActionSpy](../tools/actionspy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[BadBazaar](../tools/badbazaar.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[BADSIGNAL](../tools/badsignal.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[BADSOLAR](../tools/badsolar.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Bourbon](../tools/bourbon.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[IceCube](../tools/icecube.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[IRONSQUIRREL](../tools/ironsquirrel.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PoisonCarp](../tools/poisoncarp.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Scotch](../tools/scotch.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[several-exploits-in-ios-android-and-google-chrome](../tools/several-exploits-in-ios-android-and-google-chrome.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Whisky](../tools/whisky.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2018', 'activity': 'Digital Crackdown: Large-Scale Surveillance and Exploitation of Uyghurs\nhttps://www.volexity.com/blog/2019/09/02/digital-crackdown-large-scale-surveillance-and-exploitation-of-uyghurs/'}
- {'date': '2020-01', 'activity': 'Immediately after the publications from Google and Volexity, the Evil Eye threat actor went fairly quiet. They removed their malicious code from compromised websites, command and control (C2) servers were taken down, and various hostnames stopped resolving. This largely remained the case until early January 2020, when Volexity observed a series of new activity across multiple previously compromised Uyghur websites.\nhttps://www.volexity.com/blog/2020/04/21/evil-eye-threat-actor-resurfaces-with-ios-exploit-and-updated-implant/'}
- {'date': '2020 Early', 'activity': 'While tracking Earth Empura, also known as POISON CARP/Evil Eye, we identified an undocumented Android spyware we have named ActionSpy.\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/new-android-spyware-actionspy-revealed-via-phishing-attacks-from-earth-empusa/'}
- {'date': '2022', 'activity': 'Lookout Discovers Long-running Surveillance Campaigns Targeting Uyghurs\nhttps://www.lookout.com/blog/uyghur-surveillance-campaign-badbazaar-moonshine'}
- {'date': '2023-06', 'activity': 'EvilBamboo Targets Mobile Devices in Multi-year Campaign\nhttps://www.volexity.com/blog/2023/09/22/evilbamboo-targets-mobile-devices-in-multi-year-campaign/'}

## Countries
- China

## Sectors
- Tibetan and Uyghur activists as well as those who are interested in their causes

## References
- https://citizenlab.ca/2019/09/poison-carp-tibetan-groups-targeted-with-1-click-mobile-exploits/
- https://www.volexity.com/blog/2019/09/02/digital-crackdown-large-scale-surveillance-and-exploitation-of-uyghurs/
- https://googleprojectzero.blogspot.com/2019/08/a-very-deep-dive-into-ios-exploit.html

## Graph Relationships
- USES -> tool: `actionspy`
- USES -> tool: `badbazaar`
- USES -> tool: `badsignal`
- USES -> tool: `badsolar`
- USES -> tool: `bourbon`
- USES -> tool: `icecube`
- USES -> tool: `ironsquirrel`
- USES -> tool: `moonshine`
- USES -> tool: `poisoncarp`
- USES -> tool: `scotch`
- USES -> tool: `whisky`
- USES -> tool: `several-exploits-in-ios-android-and-google-chrome`
- RELATED_TO -> operation: `date-2018-activity-digital-crackdown-large-scale-surveillance-and-exploitation-of-u-61b60f618371`
- RELATED_TO -> operation: `date-2020-01-activity-immediately-after-the-publications-from-google-and-volexity-t-5586a869992d`
- RELATED_TO -> operation: `date-2020-early-activity-while-tracking-earth-empura-also-known-as-poison-carp-evil-966d3bd77df0`
- RELATED_TO -> operation: `date-2022-activity-lookout-discovers-long-running-surveillance-campaigns-targeting-b61a5de32934`
- RELATED_TO -> operation: `date-2023-06-activity-evilbamboo-targets-mobile-devices-in-multi-year-campaign-nhtt-22eedf5d2f8e`
- TARGETS -> sector: `tibetan-and-uyghur-activists-as-well-as-those-who-are-interested-in-their-causes`
- OPERATES_IN -> country: `china`

