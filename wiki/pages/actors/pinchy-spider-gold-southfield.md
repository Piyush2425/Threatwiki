# Pinchy Spider, Gold Southfield

## Aliases
- Pinchy Spider
- Gold Southfield
- Gold Garden
- G0115

## Description
(CrowdStrike) CrowdStrike Intelligence has recently observed Pinchy Spider affiliates deploying GandCrab ransomware in enterprise environments, using lateral movement techniques and tooling commonly associated with nation-state adversary groups and penetration testing teams. This change in tactics makes Pinchy Spider and its affiliates the latest eCrime adversaries to join the growing trend of targeted, low-volume/high-return ransomware deployments known as “big game hunting.”

Pinchy Spider is the criminal group behind the development of the ransomware most commonly known as GandCrab, which has been active since January 2018. Pinchy Spider sells access to use GandCrab ransomware under a partnership program with a limited number of accounts. The program is operated with a 60-40 split in profits (60 percent to the customer), as is common among eCrime actors, but Pinchy Spider is also willing to negotiate up to a 70-30 split for “sophisticated” customers.

GandCrab and Sodinokibi have been observed to be distributed by DanaBot (operated by {{Scully Spider, TA547}}) and Taurus Loader (operated by {{Venom Spider, Golden Chickens}}).

## Motivation
- Financial gain

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [certutil](../tools/certutil.md) (used by 9 threat actors)
- [VIDAR](../tools/vidar.md) (used by 3 threat actors)
- [GandCrab](../tools/gandcrab.md) (used by 1 threat actors)
- [Sodinokibi](../tools/sodinokibi.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Cobalt Strike](../tools/cobalt-strike.md)**: used by **67** threat actors.
  Other groups using this tool:
  - [ALTDOS, Desorden](../actors/altdos-desorden.md)
  - [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Barium](../actors/barium.md)
  - [Bronze Highland](../actors/bronze-highland.md)
  - +58 more groups
- **[certutil](../tools/certutil.md)**: used by **9** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
  - [Rancor](../actors/rancor.md)
  - [Salt Typhoon, GhostEmperor](../actors/salt-typhoon-ghostemperor.md)
  - [Sofacy, APT 28, Fancy Bear, Sednit](../actors/sofacy-apt-28-fancy-bear-sednit.md)
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
  - [UNC215](../actors/unc215.md)
- **[VIDAR](../tools/vidar.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [FIN11](../actors/fin11.md)
  - [Scattered Spider](../actors/scattered-spider.md)
- **[GandCrab](../tools/gandcrab.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Sodinokibi](../tools/sodinokibi.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2019-04', 'activity': 'Sodinokibi ransomware exploits WebLogic Server vulnerability\nhttps://blog.talosintelligence.com/2019/04/sodinokibi-ransomware-exploits-weblogic.html'}
- {'date': '2019-06', 'activity': 'Yesterday night, a source in the malware community has told ZDNet that the GandCrab RaaS operator formally announced plans to shut down their service within a month.\nThe announcement was made in an official thread on a well-known hacking forum, where the GandCrab RaaS has advertised its service since January 2018, when it formally launched.\nhttps://www.zdnet.com/article/gandcrab-ransomware-operation-says-its-shutting-down/'}
- {'date': '2019-08', 'activity': "Over 20 Texas local governments hit in 'coordinated ransomware attack'\nhttps://www.zdnet.com/article/at-least-20-texas-local-governments-hit-in-coordinated-ransomware-attack/"}
- {'date': '2019-12', 'activity': 'CyrusOne, one of the biggest data center providers in the US, has suffered a ransomware attack, ZDNet has learned.\nhttps://www.zdnet.com/article/ransomware-attack-hits-major-us-data-center-provider/'}
- {'date': '2019-12', 'activity': 'Sodinokibi Ransomware Behind Travelex Fiasco: Report\nhttps://threatpost.com/sodinokibi-ransomware-travelex-fiasco/151600/'}
- {'date': '2019-12', 'activity': "A crypto virus that attacked the Albany County Airport Authority's computer management provider during the Christmas holiday period ended up infecting the authority's servers as well, encrypting files and demanding a ransom payment.\nhttps://www.timesunion.com/business/article/Ransomware-attack-cripples-airport-authority-s-14963401.php"}
- {'date': '2020-01', 'activity': 'New Jersey Synagogue Suffers Sodinokibi Ransomware Attack\nhttps://www.bleepingcomputer.com/news/security/new-jersey-synagogue-suffers-sodinokibi-ransomware-attack/'}
- {'date': '2020-01', 'activity': "Sodinokibi Ransomware Publishes Stolen Data for the First Time\nThey claim this data belongs to Artech Information Systems, who describe themselves as a 'minority- and women-owned diversity supplier and one of the largest IT staffing companies in the U.S', and that they will release more if a ransom is not paid.\nhttps://www.bleepingcomputer.com/news/security/sodinokibi-ransomware-publishes-stolen-data-for-the-first-time/"}
- {'date': '2020-02', 'activity': "The operators of the Sodinokibi Ransomware (REvil) have started urging affiliates to copy their victim's data before encrypting computers so it can be used as leverage on a new data leak site that is being launched soon.\nhttps://www.bleepingcomputer.com/news/security/sodinokibi-ransomware-may-tip-nasdaq-on-attacks-to-hurt-stock-prices/"}
- {'date': '2020-02', 'activity': "The operators behind Sodinokibi Ransomware published download links to files containing what they claim is financial and work documents, as well as customers' personal data stolen from giant U.S. fashion house Kenneth Cole Productions.\nhttps://www.bleepingcomputer.com/news/security/sodinokibi-ransomware-posts-alleged-data-of-kenneth-cole-fashion-giant/"}
- {'date': '2020-03', 'activity': "The operators of the Sodinokibi Ransomware are threatening to publicly share a company's 'dirty' financial secrets because they refused to pay the demanded ransom.\nAs organizations decide to restore their data manually or via backups instead of paying ransoms, ransomware operators are escalating their attacks.\nhttps://www.bleepingcomputer.com/news/security/ransomware-threatens-to-reveal-companys-dirty-secrets/"}
- {'date': '2020-03', 'activity': 'Recently, the Sodinokibi Ransomware operators published over 12 GB of stolen data allegedly belonging to a company named Brooks International for not paying the ransom.\nhttps://www.bleepingcomputer.com/news/security/sodinokibi-ransomware-data-leaks-now-sold-on-hacker-forums/'}
- {'date': '2020-04', 'activity': 'Sodinokibi Ransomware to stop taking Bitcoin to hide money trail\nhttps://www.bleepingcomputer.com/news/security/sodinokibi-ransomware-to-stop-taking-bitcoin-to-hide-money-trail/'}
- {'date': '2020-04', 'activity': 'SeaChange video platform allegedly hit by Sodinokibi ransomware\nhttps://www.bleepingcomputer.com/news/security/seachange-video-platform-allegedly-hit-by-sodinokibi-ransomware/'}
- {'date': '2020-05', 'activity': "REvil ransomware threatens to leak A-list celebrities' legal docs\nhttps://www.bleepingcomputer.com/news/security/revil-ransomware-threatens-to-leak-a-list-celebrities-legal-docs/"}
- {'date': '2020-05', 'activity': "REvil ransomware gang publishes 'Elexon staff's passports' after UK electrical middleman shrugs off attack\nhttps://www.theregister.com/2020/06/01/elexon_ransomware_was_revil_sodinokibi/"}
- {'date': '2020-05', 'activity': 'Here come REvil ransomware operators with another massive data leak. In this instance, they leaked the confidential data of Agromart Group, well-known crop production partners.\nhttps://cybleinc.com/2020/06/02/times-up-for-agromart-group-and-their-data-got-leaked-by-revil-ransomware-operators/'}
- {'date': '2020-06', 'activity': 'REvil ransomware creates eBay-like auction site for stolen data\nhttps://www.bleepingcomputer.com/news/security/revil-ransomware-creates-ebay-like-auction-site-for-stolen-data/'}
- {'date': '2020-06', 'activity': "REvil ransomware operators have been observed while scanning one of their victim's network for Point of Sale (PoS) servers by researchers with Symantec's Threat Intelligence team.\nhttps://www.bleepingcomputer.com/news/security/revil-ransomware-scans-victims-network-for-point-of-sale-systems/"}
- {'date': '2020-06', 'activity': 'The threat actor behind the Sodinokibi (REvil) ransomware is demanding a $14 million ransom from Brazilian-based electrical energy company Light S.A.\nhttps://www.securityweek.com/ransomware-operators-demand-14-million-power-company'}
- {'date': '2020-07', 'activity': "A ransomware gang has infected the internal network of Telecom Argentina, one of the country's largest internet service providers, and is now asking for a $7.5 million ransom demand to unlock encrypted files.\nhttps://www.zdnet.com/article/ransomware-gang-demands-7-5-million-from-argentinian-isp/"}
- {'date': '2020-07', 'activity': 'Administrador de Infraestructuras Ferroviarias (ADIF), a Spanish state-owned railway infrastructure manager was hit by REVil ransomware operators.\nhttps://securityaffairs.co/wordpress/106304/cyber-crime/adif-revil-ransomware-attack.html'}
- {'date': '2020-08', 'activity': 'Brown-Forman, one of the largest U.S. companies in the spirits and wine business, suffered a cyber attack. The intruders allegedly copied 1TB of confidential data.\nhttps://www.bleepingcomputer.com/news/security/us-spirits-and-wine-giant-hit-by-cyberattack-1tb-of-data-stolen/'}
- {'date': '2020-09', 'activity': 'REvil ransomware deposits $1 million in hacker recruitment drive\nhttps://www.bleepingcomputer.com/news/security/revil-ransomware-deposits-1-million-in-hacker-recruitment-drive/'}
- {'date': '2020-10', 'activity': 'REvil ransomware gang claims over $100 million profit in a year\nhttps://www.bleepingcomputer.com/news/security/revil-ransomware-gang-claims-over-100-million-profit-in-a-year/'}
- {'date': '2020-10', 'activity': 'Today, the threat actors added GPI (Gaming Partners International) to their dedicated leak site. GPI describes itself as a leading provider of casino currency and table game equipment worldwide.\nhttps://www.databreaches.net/revil-ransomware-threat-actors-reveal-their-gaming-company-victim/'}
- {'date': '2020-11', 'activity': "Flagship Group revealed last night that its systems were compromised by a 'cyberattack' on Sunday, 1 November.\nhttps://www.theregister.com/2020/11/06/revil_sodinokibi_ransomware_gang_flagship_group_housing/"}
- {'date': '2020-11', 'activity': "REvil ransomware gang 'acquires' KPOT malware\nhttps://www.zdnet.com/article/revil-ransomware-gang-acquires-kpot-malware/"}
- {'date': '2020-11', 'activity': 'Managed web hosting provider Managed.com has taken their servers and web hosting systems offline as they struggle to recover from a weekend REvil ransomware attack.\nhttps://www.bleepingcomputer.com/news/security/revil-ransomware-hits-managedcom-hosting-provider-500k-ransom/'}
- {'date': '2021-01', 'activity': 'Pan-Asian retail giant Dairy Farm suffers REvil ransomware attack\nhttps://www.bleepingcomputer.com/news/security/pan-asian-retail-giant-dairy-farm-suffers-revil-ransomware-attack/'}
- {'date': '2021-03', 'activity': "Ransomware gang plans to call victim's business partners about attacks\nhttps://www.bleepingcomputer.com/news/security/ransomware-gang-plans-to-call-victims-business-partners-about-attacks/"}
- {'date': '2021-03', 'activity': 'Computer giant Acer hit by $50 million ransomware attack\nhttps://www.bleepingcomputer.com/news/security/computer-giant-acer-hit-by-50-million-ransomware-attack/'}
- {'date': '2021-03', 'activity': 'REvil ransomware has a new ‘Windows Safe Mode’ encryption mode\nhttps://www.bleepingcomputer.com/news/security/revil-ransomware-has-a-new-windows-safe-mode-encryption-mode/'}
- {'date': '2021-03', 'activity': 'REvil ransomware can now reboot infected devices\nhttps://www.bankinfosecurity.com/revil-ransomware-now-reboot-infected-devices-a-16259'}
- {'date': '2021-04', 'activity': 'Asteelflash electronics maker hit by REvil ransomware attack\nhttps://www.bleepingcomputer.com/news/security/asteelflash-electronics-maker-hit-by-revil-ransomware-attack/'}
- {'date': '2021-04', 'activity': 'REvil ransomware now changes password to auto-login in Safe Mode\nhttps://www.bleepingcomputer.com/news/security/revil-ransomware-now-changes-password-to-auto-login-in-safe-mode/'}
- {'date': '2021-04', 'activity': 'Leading cosmetics group Pierre Fabre hit with $25 million ransomware attack\nhttps://www.bleepingcomputer.com/news/security/leading-cosmetics-group-pierre-fabre-hit-with-25-million-ransomware-attack/'}
- {'date': '2021-04', 'activity': 'REvil gang tries to extort Apple, threatens to sell stolen blueprints\nhttps://www.bleepingcomputer.com/news/security/revil-gang-tries-to-extort-apple-threatens-to-sell-stolen-blueprints/'}
- {'date': '2021-04', 'activity': "Brazil's Rio Grande do Sul court system hit by REvil ransomware\nhttps://www.bleepingcomputer.com/news/security/brazils-rio-grande-do-sul-court-system-hit-by-revil-ransomware/"}
- {'date': '2021-05', 'activity': 'FBI: JBS ransomware attack was carried out by REvil\nhttps://therecord.media/fbi-jbs-ransomware-attack-was-carried-out-by-revil/'}
- {'date': '2021-06', 'activity': 'Fujifilm confirms ransomware attack disrupted business operations\nhttps://www.bleepingcomputer.com/news/security/fujifilm-confirms-ransomware-attack-disrupted-business-operations/'}
- {'date': '2021-06', 'activity': 'US nuclear weapons contractor Sol Oriens has suffered a cyberattack allegedly at the hands of the REvil ransomware gang, which claims to be auctioning data stolen during the attack.\nhttps://www.bleepingcomputer.com/news/security/revil-ransomware-hits-us-nuclear-weapons-contractor/'}
- {'date': '2021-06', 'activity': 'Relentless REvil, revealed: RaaS as variable as the criminals who use it\nhttps://news.sophos.com/en-us/2021/06/11/relentless-revil-revealed/'}
- {'date': '2021-06', 'activity': 'Healthcare giant Grupo Fleury hit by REvil ransomware attack\nhttps://www.bleepingcomputer.com/news/security/healthcare-giant-grupo-fleury-hit-by-revil-ransomware-attack/'}
- {'date': '2021-06', 'activity': "Fashion titan French Connection says 'FCUK' as REvil-linked ransomware makes off with data\nhttps://www.theregister.com/2021/06/24/french_connection_says_fcuk_as/"}
- {'date': '2021-07', 'activity': 'Spanish telecom giant MasMovil hit by Revil ransomware gang\nhttps://www.hackread.com/revil-ransomware-gang-hits-masmovil-telecom/'}
- {'date': '2021-07', 'activity': 'Kaseya hijacked, thousands attacked by REvil, fix delayed again\nhttps://blog.malwarebytes.com/cybercrime/2021/07/shutdown-kaseya-vsa-servers-now-amidst-cascading-revil-attack-against-msps-clients/'}
- {'date': '2021-07', 'activity': "REvil ransomware gang's web sites mysteriously shut down\nhttps://www.bleepingcomputer.com/news/security/revil-ransomware-gangs-web-sites-mysteriously-shut-down/"}
- {'date': '2021-09', 'activity': "UK VoIP telco receives 'colossal ransom demand', reveals REvil cybercrooks suspected of 'organised' DDoS attacks on UK VoIP companies\nhttps://www.theregister.com/2021/09/02/uk_voip_telcos_revil_ransom/"}
- {'date': '2021-09', 'activity': 'REvil ransomware group returns following Kaseya attack\nhttps://therecord.media/revil-ransomware-group-returns-following-kaseya-attack/'}
- {'date': '2021-09', 'activity': 'REvil ransomware is back in full attack mode and leaking data\nhttps://www.bleepingcomputer.com/news/security/revil-ransomware-is-back-in-full-attack-mode-and-leaking-data/'}
- {'date': '2021-09', 'activity': 'REvil ransomware devs added a backdoor to cheat affiliates\nhttps://www.bleepingcomputer.com/news/security/revil-ransomware-devs-added-a-backdoor-to-cheat-affiliates/'}
- {'date': '2021-10', 'activity': 'Hong Kong marketing firm Fimmick has been hit with a ransomware attack, according to a British cybersecurity firm monitoring the situation.\nhttps://www.zdnet.com/article/hong-kong-firm-becomes-latest-marketing-company-hit-with-revil-ransomware/'}
- {'date': '2022-01', 'activity': 'After Russian Arrests, REvil Implants Persist\nhttps://blog.reversinglabs.com/blog/after-russian-arrests-revil-rolls-on'}
- {'date': '2022-04', 'activity': "REvil's TOR sites come alive to redirect to new ransomware operation\nhttps://www.bleepingcomputer.com/news/security/revils-tor-sites-come-alive-to-redirect-to-new-ransomware-operation/"}
- {'date': '2022-05', 'activity': 'REvil ransomware returns: New malware sample confirms gang is back\nhttps://www.bleepingcomputer.com/news/security/revil-ransomware-returns-new-malware-sample-confirms-gang-is-back/'}
- {'date': '2022-05', 'activity': 'REvil Resurgence? Or a Copycat?\nhttps://www.akamai.com/blog/security/revil-resurgence-or-copycat'}

## Countries
- Russia

## Sectors
- None

## References
- https://www.crowdstrike.com/blog/pinchy-spider-adopts-big-game-hunting/
- https://krebsonsecurity.com/2019/07/whos-behind-the-gandcrab-ransomware/
- https://www.secureworks.com/blog/revil-the-gandcrab-connection
- https://blog.morphisec.com/threat-profile-gandcrab-ransomware
- https://www.kpn.com/security-blogs/Tracking-REvil.htm
- https://www.cybereason.com/blog/the-sodinokibi-ransomware-attack
- https://securityintelligence.com/posts/sodinokibi-revil-ransomware-disrupt-trade-secrets/
- https://threatpost.com/revil-spill-details-us-attacks/166669/
- https://news.sophos.com/en-us/2021/06/11/relentless-revil-revealed/
- https://unit42.paloaltonetworks.com/revil-threat-actors/
- https://www.bankinfosecurity.com/revils-cybercrime-reputation-in-tatters-will-reboot-a-17802
- https://therecord.media/how-a-texas-hack-changed-the-ransomware-business-forever/
- https://www.darkreading.com/cyberattacks-data-breaches/revil-actor-russia-planning-2021-kaseya-attack

## Graph Relationships
- USES -> tool: `certutil`
- USES -> tool: `cobalt-strike`
- USES -> tool: `gandcrab`
- USES -> tool: `sodinokibi`
- USES -> tool: `vidar`
- RELATED_TO -> operation: `date-2019-04-activity-sodinokibi-ransomware-exploits-weblogic-server-vulnerability-26ceb15701dc`
- RELATED_TO -> operation: `date-2019-06-activity-yesterday-night-a-source-in-the-malware-community-has-told-zd-6006d67f466f`
- RELATED_TO -> operation: `date-2019-08-activity-over-20-texas-local-governments-hit-in-coordinated-ransomware-f01dc725b027`
- RELATED_TO -> operation: `date-2019-12-activity-cyrusone-one-of-the-biggest-data-center-providers-in-the-us-h-7f1b6d5bf51c`
- RELATED_TO -> operation: `date-2019-12-activity-sodinokibi-ransomware-behind-travelex-fiasco-report-nhttps-th-8aafc0fb3ff3`
- RELATED_TO -> operation: `date-2019-12-activity-a-crypto-virus-that-attacked-the-albany-county-airport-author-dc626c4487b2`
- RELATED_TO -> operation: `date-2020-01-activity-new-jersey-synagogue-suffers-sodinokibi-ransomware-attack-nht-0b35369ec97f`
- RELATED_TO -> operation: `date-2020-01-activity-sodinokibi-ransomware-publishes-stolen-data-for-the-first-tim-fd25defbfb83`
- RELATED_TO -> operation: `date-2020-02-activity-the-operators-of-the-sodinokibi-ransomware-revil-have-started-b36bc7a0559a`
- RELATED_TO -> operation: `date-2020-02-activity-the-operators-behind-sodinokibi-ransomware-published-download-dd744a04c904`
- RELATED_TO -> operation: `date-2020-03-activity-the-operators-of-the-sodinokibi-ransomware-are-threatening-to-6e0a011e467b`
- RELATED_TO -> operation: `date-2020-03-activity-recently-the-sodinokibi-ransomware-operators-published-over-1-1530c025eafa`
- RELATED_TO -> operation: `date-2020-04-activity-sodinokibi-ransomware-to-stop-taking-bitcoin-to-hide-money-tr-0a4864ee1289`
- RELATED_TO -> operation: `date-2020-04-activity-seachange-video-platform-allegedly-hit-by-sodinokibi-ransomwa-910d46fbabe1`
- RELATED_TO -> operation: `date-2020-05-activity-revil-ransomware-threatens-to-leak-a-list-celebrities-legal-d-23bd09bbe2ea`
- RELATED_TO -> operation: `date-2020-05-activity-revil-ransomware-gang-publishes-elexon-staff-s-passports-afte-8c34fa1aab98`
- RELATED_TO -> operation: `date-2020-05-activity-here-come-revil-ransomware-operators-with-another-massive-dat-dc44dcf35d84`
- RELATED_TO -> operation: `date-2020-06-activity-revil-ransomware-creates-ebay-like-auction-site-for-stolen-da-a223793569af`
- RELATED_TO -> operation: `date-2020-06-activity-revil-ransomware-operators-have-been-observed-while-scanning-8cfdf9c327be`
- RELATED_TO -> operation: `date-2020-06-activity-the-threat-actor-behind-the-sodinokibi-revil-ransomware-is-de-d4a788a907c3`
- RELATED_TO -> operation: `date-2020-07-activity-a-ransomware-gang-has-infected-the-internal-network-of-teleco-348c54065d8d`
- RELATED_TO -> operation: `date-2020-07-activity-administrador-de-infraestructuras-ferroviarias-adif-a-spanish-d2de6b3a07f4`
- RELATED_TO -> operation: `date-2020-08-activity-brown-forman-one-of-the-largest-u-s-companies-in-the-spirits-f1d7e7b003f4`
- RELATED_TO -> operation: `date-2020-09-activity-revil-ransomware-deposits-1-million-in-hacker-recruitment-dri-08e254949f4b`
- RELATED_TO -> operation: `date-2020-10-activity-revil-ransomware-gang-claims-over-100-million-profit-in-a-yea-d8ca358a2986`
- RELATED_TO -> operation: `date-2020-10-activity-today-the-threat-actors-added-gpi-gaming-partners-internation-be5b48f7ffdb`
- RELATED_TO -> operation: `date-2020-11-activity-flagship-group-revealed-last-night-that-its-systems-were-comp-d76302e58ce5`
- RELATED_TO -> operation: `date-2020-11-activity-revil-ransomware-gang-acquires-kpot-malware-nhttps-www-zdnet-fefc76737feb`
- RELATED_TO -> operation: `date-2020-11-activity-managed-web-hosting-provider-managed-com-has-taken-their-serv-129dd417972a`
- RELATED_TO -> operation: `date-2021-01-activity-pan-asian-retail-giant-dairy-farm-suffers-revil-ransomware-at-8820ccc6367f`
- RELATED_TO -> operation: `date-2021-03-activity-ransomware-gang-plans-to-call-victim-s-business-partners-abou-48e0093d6821`
- RELATED_TO -> operation: `date-2021-03-activity-computer-giant-acer-hit-by-50-million-ransomware-attack-nhttp-2a27cd0694d4`
- RELATED_TO -> operation: `date-2021-03-activity-revil-ransomware-has-a-new-windows-safe-mode-encryption-mode-3f6229c05767`
- RELATED_TO -> operation: `date-2021-03-activity-revil-ransomware-can-now-reboot-infected-devices-nhttps-www-b-3145ff18b176`
- RELATED_TO -> operation: `date-2021-04-activity-asteelflash-electronics-maker-hit-by-revil-ransomware-attack-272dd220dc9c`
- RELATED_TO -> operation: `date-2021-04-activity-revil-ransomware-now-changes-password-to-auto-login-in-safe-m-8ee5ee81cf76`
- RELATED_TO -> operation: `date-2021-04-activity-leading-cosmetics-group-pierre-fabre-hit-with-25-million-rans-5e47dd949a42`
- RELATED_TO -> operation: `date-2021-04-activity-revil-gang-tries-to-extort-apple-threatens-to-sell-stolen-blu-6ee4dd49cd94`
- RELATED_TO -> operation: `date-2021-04-activity-brazil-s-rio-grande-do-sul-court-system-hit-by-revil-ransomwa-0677e39eafbc`
- RELATED_TO -> operation: `date-2021-05-activity-fbi-jbs-ransomware-attack-was-carried-out-by-revil-nhttps-the-9e334fbe6f09`
- RELATED_TO -> operation: `date-2021-06-activity-fujifilm-confirms-ransomware-attack-disrupted-business-operat-0ed80e2028ca`
- RELATED_TO -> operation: `date-2021-06-activity-us-nuclear-weapons-contractor-sol-oriens-has-suffered-a-cyber-abe83b2dcb53`
- RELATED_TO -> operation: `date-2021-06-activity-relentless-revil-revealed-raas-as-variable-as-the-criminals-w-64f3b88940a1`
- RELATED_TO -> operation: `date-2021-06-activity-healthcare-giant-grupo-fleury-hit-by-revil-ransomware-attack-b11c57d2f6c5`
- RELATED_TO -> operation: `date-2021-06-activity-fashion-titan-french-connection-says-fcuk-as-revil-linked-ran-f0c41bb9f099`
- RELATED_TO -> operation: `date-2021-07-activity-spanish-telecom-giant-masmovil-hit-by-revil-ransomware-gang-n-c3d04a5117d3`
- RELATED_TO -> operation: `date-2021-07-activity-kaseya-hijacked-thousands-attacked-by-revil-fix-delayed-again-b00e67e27c25`
- RELATED_TO -> operation: `date-2021-07-activity-revil-ransomware-gang-s-web-sites-mysteriously-shut-down-nhtt-d9c3b69c0212`
- RELATED_TO -> operation: `date-2021-09-activity-uk-voip-telco-receives-colossal-ransom-demand-reveals-revil-c-a2258a2d8207`
- RELATED_TO -> operation: `date-2021-09-activity-revil-ransomware-group-returns-following-kaseya-attack-nhttps-4bfcd45d3607`
- RELATED_TO -> operation: `date-2021-09-activity-revil-ransomware-is-back-in-full-attack-mode-and-leaking-data-8c3c940dfe8d`
- RELATED_TO -> operation: `date-2021-09-activity-revil-ransomware-devs-added-a-backdoor-to-cheat-affiliates-nh-488effd3d5d9`
- RELATED_TO -> operation: `date-2021-10-activity-hong-kong-marketing-firm-fimmick-has-been-hit-with-a-ransomwa-fe923015e18c`
- RELATED_TO -> operation: `date-2022-01-activity-after-russian-arrests-revil-implants-persist-nhttps-blog-reve-ebf3b4d01d41`
- RELATED_TO -> operation: `date-2022-04-activity-revil-s-tor-sites-come-alive-to-redirect-to-new-ransomware-op-ee8a4361f9d9`
- RELATED_TO -> operation: `date-2022-05-activity-revil-ransomware-returns-new-malware-sample-confirms-gang-is-8b9071725ac8`
- RELATED_TO -> operation: `date-2022-05-activity-revil-resurgence-or-a-copycat-nhttps-www-akamai-com-blog-secu-628d24411f71`
- OPERATES_IN -> country: `russia`

