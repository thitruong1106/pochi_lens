from match import top_matches
import logging 

APPROVE_SCORE = 80
APPROVE_MARGIN = 25


logging.basicConfig(
    filename = 'pochi_lens.log', #Where the files write 
    filemode = 'a', #appends, not w 
    format="%(asctime)s %(levelname)s %(message)s", 
    level=logging.INFO, 

)


def route(listing, cards): #take one listing, and a list of cards 
    """
    return one of four routes: 

    handle a catagloue with only one card 
    
    approved - Score = 100, second best is 30 
    needs_review - both top 2 score is a tie 
    rejected - Nothing matches 
    couldnt_determine - no listing 
    needs_review - 50 points, second is 20. But the score is still under 50 

    Add fail-open batch processing with per-route counts
    """


    #check if its an empty listing first 
    if listing is None: 
        return {'route': 'couldnt_determine', 'top':None, 'candidates': []} # empty candidates because result is none 
    #lets obtain the list of candiates to score against our listing 
    candidates = top_matches(listing, cards)
    #now we need the second score, but if our candidates only has 1 top mathces 
    if len(candidates) > 1: 
        second_score = candidates[1]['score'] #remember from top_match it return {card, score} so we want the second row and its score 
    else: 
        second_score = 0 #fall back method, in case second candidate doesnt exisits 
    #we need the top score too 
    first_score = candidates[0]['score']
    margin = first_score - second_score #gives us the gap between the two score 
    if first_score == 0: #rejected route 
        return {'route': 'rejected', 'top': None, 'candidates': candidates}
    elif first_score >= APPROVE_SCORE and margin >= APPROVE_MARGIN: 
        return {'route': 'approved', 'top': candidates[0], 'candidates': candidates}
    else: 
        return {'route': 'needs_review', 'top': candidates[0], 'candidates': candidates}



def process_batch(listings, cards):
    """
    Fail open 

    Count all routes, one broken listing gets caught and counted instea dof crashing the whole run 
    """
    counts = {}
    logging.info(f"Starting batch of {len(listings)} listings")

    for listing in listings: #loop over lsiting, Aand call route on each 
        try: 
            result = route(listing, cards) #get the route dictonary for the listing, compare against each cards 
            route_name = result['route']
        except Exception as e: 
            logging.warning(f"Failed on {listing}: {type(e).__name__}: {e}")
            route_name = "couldnt_determine"
        #if outcome such as approved is already in our coutns dictionary, add 1 
        if route_name in counts:
            counts[route_name] += 1
        else: 
            counts[route_name] = 1
    logging.info(f"Batch finished: {counts}")
    return counts

catalogue = [
    {"name": "Charizard ex", "set": "Obsidian Flames", "number": "125/197"},
    {"name": "Charizard ex", "set": "151", "number": "006/165"},
    {"name": "Squirtle", "set": "151", "number": "007/165"},
    {"name": "Squirtle", "set": "Scarlet & Violet"},
    {"name": "Pikachu ex", "set": "Surging Sparks", "number": "057/191"},
    {"name": "Umbreon ex", "set": "Prismatic Evolutions", "number": "060/131"},
]

listing_a = {"card_name": "Charizard ex", "set_name": "151", "card_number": "006/165"}
listing_b = {"card_name": "SQUIRTLE", "set_name": None, "card_number": None}
listing_f = {"card_name": "pikachu  EX", "set_name": "Surging Sparks", "card_number": "057/191"}

batch = [
    listing_a,
    listing_b,
    None,
    {"card_name": None, "set_name": "151", "card_number": None},
    {"set_name": "151", "card_number": "006/165"},
    listing_f,
]

print(process_batch(batch, catalogue))
