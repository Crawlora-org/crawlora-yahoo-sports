import os

from crawlora_yahoo_sports import YahooSportsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with YahooSportsClient(api_key=api_key) as client:
    dropdown_catalog = client.dropdown_catalog()
    print('dropdown_catalog', dropdown_catalog)
    game = client.game(league='nfl')
    print('game', game)
