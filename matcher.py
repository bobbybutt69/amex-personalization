import sqlite3
import math

def distance_km(lat1, lon1, lat2, lon2):
    """Calculate distance between two coordinates"""
    R = 6371
    lat1_rad = math.radians(lat1)
    lat2_rad = math.radians(lat2)
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    
    a = math.sin(dlat/2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    return R * c

def get_category_insights(cardmember_id, category):
    """Get spending info for a category"""
    conn = sqlite3.connect('amex.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT AVG(amount), COUNT(*), SUM(amount)
        FROM transactions 
        WHERE cardmember_id = ? AND category = ?
    ''', (cardmember_id, category))
    
    result = cursor.fetchone()
    conn.close()
    
    avg_spend = result[0] if result[0] else 0
    count = result[1] if result[1] else 0
    total_spend = result[2] if result[2] else 0
    
    return avg_spend, count, total_spend

def get_location_bonus(cardmember_id, category):
    """Give bonus if offer matches their lifestyle"""
    conn = sqlite3.connect('amex.db')
    cursor = conn.cursor()
    
    # Get cardmember home location
    cursor.execute('SELECT lat, lon FROM cardmembers WHERE id = ?', (cardmember_id,))
    home = cursor.fetchone()
    
    # Get average transaction distance
    cursor.execute('''
        SELECT AVG(
            CASE 
                WHEN lat IS NOT NULL AND lon IS NOT NULL 
                THEN 1 ELSE 0 
            END
        ) as avg_dist_factor
        FROM transactions
        WHERE cardmember_id = ?
    ''', (cardmember_id,))
    
    result = cursor.fetchone()
    conn.close()
    
    # Travelers get bonus on travel, locals get bonus on dining/grocery
    bonus = 0
    if category == 'Travel':
        bonus = 15
    elif category in ['Dining', 'Grocery']:
        bonus = 10
    
    return bonus

def get_lifetime_value(cardmember_id):
    """Get customer lifetime value"""
    conn = sqlite3.connect('amex.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT annual_spend FROM cardmembers WHERE id = ?', (cardmember_id,))
    result = cursor.fetchone()
    conn.close()
    
    return result[0] if result[0] else 0

def match_offers():
    conn = sqlite3.connect('amex.db')
    cursor = conn.cursor()
    
    # Get all cardmembers
    cursor.execute('SELECT id, name FROM cardmembers')
    cardmembers = cursor.fetchall()
    
    # Get all offers
    cursor.execute('SELECT id, name, category, points, min_spend, max_spend FROM offers')
    offers = cursor.fetchall()
    
    # Clear old matches
    cursor.execute('DELETE FROM matches')
    
    print("=" * 60)
    print("PERSONALIZED OFFER MATCHING")
    print("=" * 60)
    
    for member_id, member_name in cardmembers:
        print(f"\n{member_name}")
        
        ltv = get_lifetime_value(member_id)
        print(f"  Lifetime Value: ${ltv:,.0f}\n")
        
        matches_for_member = []
        
        for offer_id, offer_name, category, points, min_spend, max_spend in offers:
            avg_spend, count, total_spend = get_category_insights(member_id, category)
            
            # Skip if they don't spend in this category
            if count == 0:
                continue
            
            # Skip if their average spend is outside the offer range
            if avg_spend < min_spend or avg_spend > max_spend:
                continue
            
            # Calculate base score (frequency × points)
            base_score = count * points
            
            # Add location/lifestyle bonus
            location_bonus = get_location_bonus(member_id, category)
            
            # Add spending tier bonus (high spenders get better offers)
            tier_bonus = 0
            if ltv > 20000:
                tier_bonus = 20  # Platinum tier
            elif ltv > 12000:
                tier_bonus = 10  # Gold tier
            
            total_score = base_score + location_bonus + tier_bonus
            
            reason = f"You've spent {count}x in {category} (avg ${avg_spend:.0f})"
            if tier_bonus > 0:
                reason += f" • VIP bonus"
            
            matches_for_member.append((total_score, offer_id, reason))
        
        # Sort by score and take top 3
        matches_for_member.sort(reverse=True)
        top_matches = matches_for_member[:3]
        
        # Save matches
        for i, (score, offer_id, reason) in enumerate(top_matches, 1):
            cursor.execute('''
                INSERT INTO matches (cardmember_id, offer_id, score, reason)
                VALUES (?, ?, ?, ?)
            ''', (member_id, offer_id, score, reason))
            
            # Get offer name
            cursor.execute('SELECT name FROM offers WHERE id = ?', (offer_id,))
            offer_name = cursor.fetchone()[0]
            
            print(f"  {i}. {offer_name}")
            print(f"     Score: {int(score)} • {reason}")
    
    conn.commit()
    conn.close()
    
    print("\n" + "=" * 60)
    print("Matching complete!\n")

if __name__ == '__main__':
    match_offers()