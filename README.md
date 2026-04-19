# Dynamic Pricing Analyzer for Wiener Netze

This software analyzes your consumption data, compares it to market
prices and analyzes whether dynamic pricing is worth it.

## How to use

1. Obtain Market Prices, can be downloaded at [the bottom of this page
   provided by AWWATAR](https://www.awattar.at/tariffs/hourly)
2. Create a directory called `market`, save the CSVs for the desired
   time period in this directory.
3. Obtain quarter-houry electricity consumption from the Wiener Netze
   smart meter page
4. Run script to compare your consumption data with the market prices
   and see whether dynamic pricing is worth it


## Notes
* Various dynamic pricing plans can be configured by altering the
`markupfunction` function in `analyze.py`.

* This script was written in less than an hour and quality
  expectations should be adjusted accordingly.

