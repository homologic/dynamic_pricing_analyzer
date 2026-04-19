#!/usr/bin/python3

## Analyze market data and compare it with wien energie quarter hourly dumps

import csv
import glob
import sys



def markupfunction(market_price) :
    # Parameters from Optima Voll Aktiv
    return (market_price * 1.07 + 1.42) * 1.2 * 1.07

class HourReport(object) :
    def __init__(self, market_price) :
        self.kwh = 0
        self.market_price = market_price

    def get_market_price(self):
        return self.market_price * self.kwh
    def get_markup_price(self):
        return markupfunction(self.market_price) * self.kwh

def read_market_data() :
    market_prices = {}
    for path in glob.glob("market/*.csv") :
        with open(path, "r", newline='') as csvfile :
            contents = csv.reader(csvfile, delimiter=";")
            next(contents,None)
            for row in contents :
                market_prices[row[0].split(":")[0]] = float(row[2])
    return market_prices

def analyze(market_prices, quarter_csv) :
    report = {}
    with open(quarter_csv, "r", newline='') as csvfile :
        contents = csv.reader(csvfile, delimiter=";")
        next(contents, None)
        for row in contents :
            if row[3] == '' :
                continue
            hour = f"{row[0]} {row[1].split(':')[0]}"
            if not hour in report:
                report[hour] = HourReport(market_prices[hour])
            report[hour].kwh += float(row[3].replace(",","."))
            print(hour, report[hour].kwh, report[hour].get_market_price(), report[hour].get_markup_price(), market_prices[hour], markupfunction(market_prices[hour]))
    return report
            

try: 
    CURRENT_PRICE = float(sys.argv[2])
except:
    print(f"""{sys.argv[0]} - analyze electricity prices
Usage: {sys.argv[0]} CSV CURRENT_PRICE
 CSV must be a quarter-hourly CSV provided from Wiener Netze
 CURRENT_PRICE must be the price of the current fixed plan in cents""")
    exit(1)
market_prices = read_market_data()
report = analyze(market_prices, sys.argv[1])
kwh = sum([k.kwh for k in report.values()])

print(f"{kwh:.2f} kWh, Market Price: {sum([k.get_market_price() for k in report.values()]):.2f}, Markup Price: {sum([k.get_markup_price() for k in report.values()]):.2f}, current price: {CURRENT_PRICE*kwh:.2f}")
