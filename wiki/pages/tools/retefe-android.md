# Retefe (Android)

## Aliases
- None

## Description
(GovCERT.ch) Recently, some anti-virus companies and newspapers reported that Retefe is distributing the Signal App (a secure messenger). Rumours say that the threat actor may use the Signal App as a communication channel with the victim. This is not the case. As a matter of fact, the Signal App is just decoy that the Retefe Gang serves to IP addresses who are not geo located in Switzerland and whose user agent does not correspond to an Android device. If the accessing IP address uses an Android user agent and is geographically located in Switzerland, the APK server will serve an Android trojan that the Retefe gang use to commit e-banking fraud.

The trojan is an SMS stealer which allows the threat actor to steal text messages sent by the bank to the customer for two factor authentication (2FA) and transaction signing (so called mobile TAN or mTAN). To have the victim install the android trojan, the Retefe gang uses social engineering to convince the victim to either enter his mobile phone number where he then receives an SMS from the threat actor with a link to the Android APK, or to scan a QR code displayed by the threat actor in the fake e-banking portal, which also leads to the Android APK. But the Android trojan is more than just an SMS stealer. It is also able to send text messages to other victim’s and uses a sophisticated anti VM detection technique. Unlike Retefe itself, which doesn’t have any botnet C&C channel, the SMS stealer has such one. It uses two hard coded botnet C&Cs which are usually hosted on compromised websites.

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
- https://www.govcert.ch/blog/the-retefe-saga/
- http://blog.angelalonso.es/2015/10/reversing-c2c-http-emmental.html
- http://blog.angelalonso.es/2017/02/hunting-retefe-with-splunk-some24.html
- http://maldr0id.blogspot.ch/2014/09/android-malware-based-on-sms-encryption.html
- http://blog.angelalonso.es/2015/11/reversing-sms-c-protocol-of-emmental.html
- http://blog.dornea.nu/2014/07/07/disect-android-apks-like-a-pro-static-code-analysis/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Retefe Gang, Operation Emmental](../actors/retefe-gang-operation-emmental.md)
