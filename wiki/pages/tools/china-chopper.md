# China Chopper

## Aliases
- CHINACHOPPER
- SinoChopper

## Description
(Talos) China Chopper is a tool that allows attackers to remotely control the target system that needs to be running a web server application before it can be targeted by the tool. The web shell works on different platforms, but in this case, we focused only on compromised Windows hosts. China Chopper is a tool that has been used by some state-sponsored actors such as Leviathan and Threat Group-3390, but during our investigation we've seen actors with varying skill levels.

In our research, we discovered both Internet Information Services (IIS) and Apache web servers compromised with China Chopper web shells. We do not have additional data about how the web shell was installed, but there are several web application frameworks such as older versions of Oracle WebLogic or WordPress that may have been targeted with known remote code execution or file inclusion exploits.

China Chopper provides the actor with a simple GUI that allows them to configure servers to connect to and generate server-side code that must be added to the targeted website code in order to communicate.

The server-side code is extremely simple and contains, depending on the application platform, just a single line of code. The backdoor supports .NET Active Server Pages or PHP.

We cannot be sure if the simplicity of the server code was a deliberate decision on the part of the China Chopper developers to make detection more difficult, but using pattern matching on such as short snippet may produce some false positive detections.

The China Chopper client communicates with affected servers using HTTP POST requests. The only function of the server-side code is to evaluate the request parameter specified during the configuration of the server code in the client GUI. In our example, the expected parameter name is 'test.' The communication over HTTP can be easily spotted in the network packet captures.

China Chopper contains a remote shell (Virtual Terminal) function that has a first suggested command of 'netstat an|find 'ESTABLISHED.'' and it is very likely that this command will be seen in process creation logs on affected systems.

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
- https://blog.talosintelligence.com/2019/08/china-chopper-still-active-9-years-later.html
- https://informationonsecurity.blogspot.com/2012/11/china-chopper-webshell.html
- https://www.fireeye.com/blog/threat-research/2013/08/breaking-down-the-china-chopper-web-shell-part-i.html
- https://www.fireeye.com/blog/threat-research/2018/03/suspected-chinese-espionage-group-targeting-maritime-and-engineering-industries.html
- https://en.wikipedia.org/wiki/China_Chopper

## Graph Relationships
- None

## Used By Threat Actors (20)
- [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
- [APT 41](../actors/apt-41.md)
- [Dalbit](../actors/dalbit.md)
- [DragonSpark](../actors/dragonspark.md)
- [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
- [Flax Typhoon](../actors/flax-typhoon.md)
- [Gallium](../actors/gallium.md)
- [Gelsemium](../actors/gelsemium.md)
- [Hurricane Panda](../actors/hurricane-panda.md)
- [Iridium](../actors/iridium.md)
- [Leviathan, APT 40, TEMP.Periscope](../actors/leviathan-apt-40-temp-periscope.md)
- [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
- [Operation Diplomatic Specter](../actors/operation-diplomatic-specter.md)
- [ShaggyPanther](../actors/shaggypanther.md)
- [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
- [Storm-0558](../actors/storm-0558.md)
- [ToddyCat](../actors/toddycat.md)
- [Tortilla](../actors/tortilla.md)
- [Tropic Trooper, Pirate Panda, APT 23, KeyBoy](../actors/tropic-trooper-pirate-panda-apt-23-keyboy.md)
- [UNC215](../actors/unc215.md)
