# Naikon

## Aliases
- XsFunction
- Sacto

## Description
(Kaspersky) The Naikon tool of choice generates a special, small, encrypted file which is 8,000 bytes in size, containing code to be injected into the browser along with configuration data. With the help of a start-up module, this whole file is injected into the browser memory and decrypts the configuration block containing the following:

• C&C server
• Ports and path to the server
• User-agent string
• Filenames and paths to its components
• Hash sums of the user API functions

The same code then downloads its main body from the C&C server using the SSL protocol, loads it independently from the operating system functions and, without saving it to the hard drive, hands over control to the XS02 function. All functionality is handled in memory.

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
- https://securelist.com/the-naikon-apt/69953/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
