

from match import normalise, score_match, top_matches

catalogue = [
    {"name": "Charizard VMAX", "set": "Darkness Ablaze", "number": "020/189", "language": "EN"},
    {"name": "Umbreon VMAX", "set": "Evolving Skies", "number": "215/203", "language": "EN"},
    {"name": "Umbreon V", "set": "Evolving Skies", "number": "189/203", "language": "EN"},
    {"name": "Pikachu VMAX", "set": "Vivid Voltage"},
    {"name": "Charizard V", "set": "Darkness Ablaze", "number": "019/189", "language": "JP"},
    {"name": "Sylveon VMAX", "set": "Evolving Skies", "number": "212/203", "language": "EN"},
]

tiny_catalogue = [
    {"name": "Charizard VMAX", "set": "Darkness Ablaze", "number": "020/189", "language": "EN"},
]

listing_a = {"card_name": "charizard  VMAX", "set_name": "Darkness Ablaze", "card_number": "020/189"}
listing_b = {"card_name": "Umbreon VMAX", "set_name": "Evolving Skies", "card_number": None}
listing_c = {"card_name": "Blastoise", "set_name": None, "card_number": None}
listing_d = {"card_name": "Charizard V", "set_name": "Darkness Ablaze", "card_number": "019/189"}

APPROVE_SCORE = 80 
APPROVE_MARGIN = 25 

def route(listing, cards): 
    if listing is None: 
        return {'route': 'couldnt_determine', 'top': None, 'candidates': []}
    #get top 3 matches, using top_matches 
    candidates = top_matches(listing, cards) 
    if len(candidates) > 1: 
        second_score = candidates[1]['score']
    else: 
        second_score = 0 #no second candidates was found, so second score is 0 
    top_score = candidates[0]['score']
    #get the second score 
    margin = top_score-second_score

    if top_score == 0: 
        return  {"route": "rejected", "top": None, "candidates": candidates}
    elif top_score >= APPROVE_SCORE and margin >= APPROVE_MARGIN: 
        return {"route": "approved", "top": candidates[0], "candidates": candidates}
    else: 
        return {"route": "needs_review", "top": None, "candidates": candidates}

print(route(listing_a, catalogue)["route"])
print(route(listing_b, catalogue)["route"])
print(route(listing_c, catalogue)["route"])
print(route(None, catalogue)["route"])
print(route(listing_d, catalogue)["route"])
print(route(listing_a, tiny_catalogue)["route"])
result = route(listing_a, catalogue)
print(result["route"], result["top"]["card"]["name"])
