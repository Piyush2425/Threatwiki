# MoneyTaker

## Aliases
- None

## Description
(Group-IB) In an attack on a Russian bank through the AWS CBR, hackers used a tool called MoneyTaker v5.0, which the group has been named after. Each component of this modular program performs a certain action: searches for payment orders and modifies them, replaces original payment details with fraudulent ones, and then erases traces. The success of replacement is due to the fact that at this stage the payment order has not yet been signed, which will occur after payment details are replaced. In addition to hiding the tracks, the concealment module again substitutes the fraudulent payment details in a debit advice after the transaction back with the original ones. This means that the payment order is sent and accepted for execution with the fraudulent payment details, and the responses come as if the payment details were the initial ones. This gives cybercriminals extra time to mule funds before the theft is detected.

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
- https://www.group-ib.com/blog/moneytaker

## Graph Relationships
- USES -> tool: `citadel`
- USES -> tool: `kronos`
- USES -> tool: `metasploit`
- USES -> tool: `moneytaker`
- USES -> tool: `screenshotter`
- TARGETS -> sector: `financial`
- OPERATES_IN -> country: `russia`

## Used By Threat Actors (1)
- [MoneyTaker](../actors/moneytaker.md)
