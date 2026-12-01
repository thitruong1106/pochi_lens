
APPROVE_SCORE = 80 
APPROVE_MARGIN = 25 

def normalise(name): 
    name = name.lower() 
    name = name.replace('-', '')
    name = ' '.join(name.split())
    return name 

#take two dictionary 
def score_match(listing, card): 
    #card number + 50 points 
    #set name + 30 points 
    #card name = 20 points 
    score = 0 #intalise a score of 0 
    #normalise names and compare both dictionary if name match 
    #check if not none first 
    if listing['card_name'] is not None and normalise(listing['card_name']) == normalise(card['name']): 
        score += 20 
    if listing['set_name'] is not None and  listing['set_name'] == card.get('set'): 
        score += 30 
    if listing['card_number'] is not None and listing['card_number'] == card.get('number'): 
        score += 50
    return score 


def top_matches(listing, cards, n=3): #take two dictionary and n is the top 3 or whatever the user wants 
    #build a list to store the card: card and score: 72 etc 
    results = [] 

    for card in cards: 
        score = score_match(listing, card) #give each listing a score based on the card 
        results.append({'card': card, 'score': score}) #append result in our result dict 
    results.sort(key=lambda result: result['score'], reverse=True)
    return results[:n]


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

"""
    The top scores returns how well the best candidate match. High means most the field line up 
    The margin - The gap between first and second place, how distinctive that win was. 
    70 points is decisive, 20 points is noise

    approved - confident, list it. Who acts - Nobody, automatic 
    needs_review - probably right, but check the card. Who acts - Human looks at the top 3 
    rejected - Nothing in the catalogue fits. Who checks ? a human, or it gets binned 
    couldnt determine - something broke. Who fix it ? an engieer  (extraction returned None)

    So you need two numbers, not one.

    Worked example with thresholds of 80 to approve and a 25-point margin required:

Listing A → top 100, second 0, margin 100. Score clears 80, margin clears 25 → approved.

Listing B → top 50, second 30, margin 20. Score fails 80, and the margin fails too → needs_review, with all three candidates shown.

Listing C (Blastoise) → top 0. Nothing matched at all → rejected.

Extraction returned None → no scoring even happened → couldnt_determine.

"""