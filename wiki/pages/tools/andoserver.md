# AndoServer

## Aliases
- None

## Description
(Lookout) Some AndoServer samples are purely surveillanceware that do not even pretend to be anything else, while others, like this sample here, contain legitimate applications inside the malware, with the benign APK hidden in the res/raw folder.

AndoServer samples receive commands, and are capable of:

• Taking a screenshot
• Getting battery levels and if the device is plugged in
• Reporting location (latitude and longitude)
• Getting a list of installed applications
• Launching an application specified by the malicious actor
• Checking the number of cameras on a device
• Choosing a specific camera to access
• Creating a specific pop-up message (toast)
• Recording audio
• Creating a file on external storage
• Exfiltrating call logs
• Listing files contained in a specified directory
• Calling a phone number
• Exfiltrating SMS messages
• Sending SMS to a phone number
• Exfiltrating the contact list
• Playing a ringtone and then sleeping

AndoServer malware has its C2 domain or IP address hard coded into the source code. Each sample also has its own unique identifier string at the start of its communication with C2 servers, that appears to be for the actor to monitor which application in their arsenal is responsible for the compromise, as they can see the unique application installed by the specific victim. While not always the case, some unique identifiers are similar to the name of the C2 domain, while other times they refer to the title of the application, highlighting another level of customization of this malware.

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
- https://blog.lookout.com/nation-state-mobile-malware-targets-syrians-with-covid-19-lures

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Syrian Electronic Army (SEA), Deadeye Jackal](../actors/syrian-electronic-army-sea-deadeye-jackal.md)
