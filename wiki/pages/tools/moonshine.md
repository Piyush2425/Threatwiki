# MOONSHINE

## Aliases
- None

## Description
(Citizen Lab) MOONSHINE is designed for stealthy rootless operation, by exploiting popular legitimate Android apps with built-in browsers that request sensitive permissions. MOONSHINE obtains persistence by overwriting an infrequently used shared library (.so) file in one of these apps with itself. When a targeted user opens the legitimate app after exploitation, the app loads the shared library into memory, which causes the spyware to activate. While code in subsequent stages of MOONSHINE suggests that it can be deployed against four apps (Facebook, Facebook Messenger, WeChat, and QQ), the exploit site we tested against did not deliver any exploits for WeChat or QQ User-Agent headers.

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
- https://citizenlab.ca/2019/09/poison-carp-tibetan-groups-targeted-with-1-click-mobile-exploits/
- https://www.trendmicro.com/en_us/research/24/l/earth-minotaur.html

## Graph Relationships
- None

## Used By Threat Actors (2)
- [Earth Minotaur](../actors/earth-minotaur.md)
- [Poison Carp, Evil Eye](../actors/poison-carp-evil-eye.md)
