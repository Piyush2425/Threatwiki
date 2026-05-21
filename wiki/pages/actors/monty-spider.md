# Monty Spider

## Aliases
- Gold Riverview

## Description
(IBM) Necurs emerged in 2012 as an infector and rootkit, and quickly partnered with elite cybercrime gangs to become part of the top spamming and infection forces in the malware realm. Unlike most botnets, Necurs stands out due to its technical complexity, partnership diversity and continued evolution in an era when even the most complex malicious infrastructures can no longer withstand disruption.

In the past year alone, we have seen Necurs take on various roles. Linked with the spam distribution of the Dridex gang, it is used to spread one of the world’s most nefarious banking Trojans. It also moved to mass distributing Locky, Dridex’s ransomware child, then added distributed denial-of-service (DDoS) attacks. Most recently, Necurs moved to pump-and-dump stock scam distribution before returning to spreading millions of Dridex-laden spam emails a day.

Necurs has been observed to distribute Dridex ({{Indrik Spider}}) Locky ({{Dungeon Spider}}), TrickBot ({{Wizard Spider, Gold Blackburn}}) and much of the malware from {{TA505, Graceful Spider, Gold Evergreen}}.

## Motivation
- Financial gain

## Known Tools
- [Necurs](../tools/necurs.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Necurs](../tools/necurs.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2016-02', 'activity': 'Necurs.P2P – A New Hybrid Peer-to-Peer Botnet\nhttps://www.malwaretech.com/2016/02/necursp2p-hybrid-peer-to-peer-necurs.html'}
- {'date': '2017-01', 'activity': "From the start, it became apparent that Locky's growth was powered by Necurs, a huge botnet of infected devices used to send email spam.\nhttps://www.bleepingcomputer.com/news/security/numbers-show-locky-ransomware-is-slowly-fading-away/"}
- {'date': '2017-03', 'activity': 'Spam Sent by Necurs Botnet Is Trying & Succeeding in Altering Stock Market Prices\nhttps://www.bleepingcomputer.com/news/security/spam-sent-by-necurs-botnet-is-trying-andamp-succeeding-in-altering-stock-market-prices/'}
- {'date': '2017-10', 'activity': 'Necurs Malware Will Now Take a Screenshot of Your Screen, Report Runtime Errors\nhttps://www.bleepingcomputer.com/news/security/necurs-malware-will-now-take-a-screenshot-of-your-screen-report-runtime-errors/'}
- {'date': '2017-11', 'activity': 'During the month of November, the Necurs botnet has returned to Check Point’s Global Threat Index’s top ten most prevalent malware.\nhttps://blog.checkpoint.com/2017/12/11/novembers-wanted-malware-return-necurs-botnet-brings-new-ransomware-threat/'}
- {'date': '2018-01', 'activity': "World's Largest Spam Botnet Is Pumping and Dumping an Obscure Cryptocurrency\nhttps://www.bleepingcomputer.com/news/cryptocurrency/worlds-largest-spam-botnet-is-pumping-and-dumping-an-obscure-cryptocurrency/"}
- {'date': '2018-04', 'activity': "World's Largest Spam Botnet Finds a New Way to Avoid Detection... For Now\nhttps://www.bleepingcomputer.com/news/security/worlds-largest-spam-botnet-finds-a-new-way-to-avoid-detection-for-now/"}
- {'date': '2018-06', 'activity': 'Necurs Poses a New Challenge Using Internet Query File\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/necurs-poses-a-new-challenge-using-internet-query-file/'}
- {'date': '2018-08', 'activity': 'Necurs Targeting Banks with PUB File that Drops FlawedAmmyy\nhttps://cofense.com/necurs-targeting-banks-pub-file-drops-flawedammyy/'}
- {'date': '2019-06', 'activity': 'Necurs Spam uses DNS TXT Records for Redirection\nhttps://www.trustwave.com/en-us/resources/blogs/spiderlabs-blog/necurs-spam-uses-dns-txt-records-for-redirection/'}
- {'date': '2020-01', 'activity': 'Has Necurs Fallen From (Cybercrime) Grace? Elite Malware Botnet Now Distributes Clunky Scams\nhttps://securityintelligence.com/posts/has-necurs-fallen-from-cybercrime-grace-elite-malware-botnet-now-distributes-clunky-scams/'}

## Countries
- Russia

## Sectors
- None

## References
- https://securityintelligence.com/the-necurs-botnet-a-pandoras-box-of-malicious-spam/
- https://www.netformation.com/our-pov/casting-light-on-the-necurs-shadow/
- https://blog.talosintelligence.com/2018/01/the-many-tentacles-of-necurs-botnet.html
- https://www.cert.pl/en/news/single/necurs-hybrid-spam-botnet/

## Graph Relationships
- USES -> tool: `necurs`
- RELATED_TO -> operation: `date-2016-02-activity-necurs-p2p-a-new-hybrid-peer-to-peer-botnet-nhttps-www-malwar-77563e7a3264`
- RELATED_TO -> operation: `date-2017-01-activity-from-the-start-it-became-apparent-that-locky-s-growth-was-pow-e981394f3ccd`
- RELATED_TO -> operation: `date-2017-03-activity-spam-sent-by-necurs-botnet-is-trying-succeeding-in-altering-s-f4de86a70d58`
- RELATED_TO -> operation: `date-2017-10-activity-necurs-malware-will-now-take-a-screenshot-of-your-screen-repo-b9dc880f804d`
- RELATED_TO -> operation: `date-2017-11-activity-during-the-month-of-november-the-necurs-botnet-has-returned-t-fabd585a344e`
- RELATED_TO -> operation: `date-2018-01-activity-world-s-largest-spam-botnet-is-pumping-and-dumping-an-obscure-0e0316e52d5d`
- RELATED_TO -> operation: `date-2018-04-activity-world-s-largest-spam-botnet-finds-a-new-way-to-avoid-detectio-0b15ba63010b`
- RELATED_TO -> operation: `date-2018-06-activity-necurs-poses-a-new-challenge-using-internet-query-file-nhttps-694baa3eb6ed`
- RELATED_TO -> operation: `date-2018-08-activity-necurs-targeting-banks-with-pub-file-that-drops-flawedammyy-n-406107a724d9`
- RELATED_TO -> operation: `date-2019-06-activity-necurs-spam-uses-dns-txt-records-for-redirection-nhttps-www-t-c5be23b79ba9`
- RELATED_TO -> operation: `date-2020-01-activity-has-necurs-fallen-from-cybercrime-grace-elite-malware-botnet-c06db72e507f`
- OPERATES_IN -> country: `russia`

