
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

