# Neuron

## Aliases
- None

## Description
Neuron consists of both client and server components. The Neuron client and Neuron service are written using the .NET framework with some codebase overlaps. The Neuron client is used to infect victim endpoints and extract sensitive information from local client machines. The Neuron server is used to infect network infrastructure such as mail and web servers, and acts as local Command & Control (C2) for the client component. Establishing a local C2 limits interaction with the target network and remote hosts. It also reduces the log footprint of actor infrastructure and enables client interaction to appear more convincing as the traffic is contained within the target network.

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
- https://threatpost.com/turla-compromises-iranian-apt/149375/
- https://www.ncsc.gov.uk/alerts/turla-group-malware

## Graph Relationships
- None

## Used By Threat Actors (2)
- [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
- [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
