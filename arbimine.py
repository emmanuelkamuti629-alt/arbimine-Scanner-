#!/usr/bin/env python3
import asyncio
import ccxt.async_support as ccxt_async
from datetime import datetime

class ArbiHunt:
    def __init__(self):
        self.exchanges = ['binance', 'kucoin', 'bybit', 'okx', 'gateio', 'mexc', 'huobi']
    
    async def scan(self):
        print(f"\n🔍 Scanning at {datetime.now().strftime('%H:%M:%S')}")
        opportunities = []
        
        for ex_id in self.exchanges:
            try:
                ex = getattr(ccxt_async, ex_id)({'enableRateLimit': True})
                tickers = await ex.fetch_tickers()
                
                for symbol, data in tickers.items():
                    if symbol.endswith('/USDT') and data.get('bid') and data.get('ask'):
                        profit = ((data['bid'] - data['ask']) / data['ask']) * 100
                        if profit > 0.3:
                            opportunities.append({
                                'coin': symbol,
                                'exchange': ex_id,
                                'profit': round(profit, 2)
                            })
                await ex.close()
            except:
                pass
        
        if opportunities:
            print(f"🎯 Found {len(opportunities)} opportunities!")
            for opp in opportunities[:5]:
                print(f"  {opp['coin']} on {opp['exchange']}: {opp['profit']}%")
        else:
            print("❌ No opportunities found")
        
        return opportunities

async def main():
    scanner = ArbiHunt()
    await scanner.scan()

if __name__ == "__main__":
    asyncio.run(main())
