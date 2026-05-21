# Rdasrv

## Aliases
- None

## Description
(Trend Micro) Rdasrv—one of the earliest PoS RAM scrapers—was first discovered at the end of 2011. It has no specific family name so it is called by the service name that it installs—rdasrv.

When first executed, the malware is installed as a service called “rdasrv.” Name variations exist but rdasrv is most commonly used. The sample analyzed installed a service called “rdpclip.” The installer script executes the malware using the /install parameter. The malware then passes function cc_data_scraper_main to StartServiceCtrlDispatcher. The cc_data_scraper_main function registers itself to handle service control requests using RegisterServiceCtrlHandler. The malware is now installed and ready to scrape the process memory for Tracks 1 and 2 credit card data.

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
- https://www.trendmicro.de/cloud-content/us/pdfs/security-intelligence/white-papers/wp-pos-ram-scraper-malware.pdf
- https://www.wired.com/wp-content/uploads/2014/09/wp-pos-ram-scraper-malware.pdf

## Graph Relationships
- None

## Used By Threat Actors (0)
- None
