inventory = [
    {"name": "Card Sleeves", "stock": {"on_hand": 6}, "sales": {"last_7_days": 12}},
    {"name": "Toploaders", "stock": {"on_hand": 4}, "sales": {"last_7_days": 8}},
    {"name": "Bubble Mailers", "stock": {"on_hand": 9}, "sales": {"last_7_days": 21}},
    {"name": "Team Bags", "stock": {}, "sales": {"last_7_days": 7}},
    {"name": "Binders", "stock": {"on_hand": 3}},
    {"name": "Deck Boxes", "stock": {"on_hand": 12}, "sales": {"last_7_days": 7}},
]

"""
    Read the stock count and weekly sales from nested dictionary 

    Missing on_hand counts as 0 

    Missing sales or last_7_days count as 0 
"""

stock_count = inventory['stock']['on_hand']

print(stock_count)
