import sqlite3
import webbrowser
import os

def get_card_tier_color(annual_spend):
    """Get color based on card tier"""
    if annual_spend > 20000:
        return '#FFD700'  # Gold - Platinum
    elif annual_spend > 12000:
        return '#C0C0C0'  # Silver - Gold
    else:
        return '#4A90E2'  # Blue - Cobalt

def get_category_color(category):
    """Get color for each spending category"""
    colors = {
        'Dining': '#FF6B6B',
        'Travel': '#4ECDC4',
        'Fitness': '#45B7D1',
        'Automotive': '#FFA07A',
        'Entertainment': '#98D8C8',
        'Grocery': '#95E1D3',
        'Retail': '#F7DC6F'
    }
    return colors.get(category, '#95A5A6')

def get_total_spending(cardmember_id):
    """Get total spending for this member"""
    conn = sqlite3.connect('amex.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT SUM(amount) FROM transactions WHERE cardmember_id = ?', (cardmember_id,))
    result = cursor.fetchone()
    conn.close()
    
    return result[0] if result[0] else 0

def get_category_breakdown(cardmember_id):
    """Get spending by category"""
    conn = sqlite3.connect('amex.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT category, COUNT(*), SUM(amount)
        FROM transactions
        WHERE cardmember_id = ?
        GROUP BY category
    ''', (cardmember_id,))
    
    results = cursor.fetchall()
    conn.close()
    
    return results

def make_dashboard():
    conn = sqlite3.connect('amex.db')
    cursor = conn.cursor()
    
    # Get cardmembers and their data
    cursor.execute('SELECT id, name, city, card_type, annual_spend FROM cardmembers')
    cardmembers = cursor.fetchall()
    
    # Get matches
    cursor.execute('''
        SELECT 
            m.cardmember_id,
            o.name,
            o.description,
            m.score,
            m.reason,
            c.category
        FROM matches m
        JOIN offers o ON m.offer_id = o.id
        JOIN (SELECT DISTINCT id, category FROM offers) c ON o.id = c.id
        ORDER BY m.cardmember_id, m.score DESC
    ''')
    
    matches = cursor.fetchall()
    conn.close()
    
    # Organize matches by cardmember
    matches_by_member = {}
    for row in matches:
        member_id, offer_name, description, score, reason, category = row
        if member_id not in matches_by_member:
            matches_by_member[member_id] = []
        matches_by_member[member_id].append({
            'name': offer_name,
            'description': description,
            'score': score,
            'reason': reason,
            'category': category
        })
    
    # Build HTML
    html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>AMEX Membership Value Hub</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                padding: 30px 20px;
                min-height: 100vh;
            }
            
            .header {
                text-align: center;
                color: white;
                margin-bottom: 40px;
            }
            
            .header h1 {
                font-size: 32px;
                margin-bottom: 5px;
                font-weight: 700;
            }
            
            .header p {
                font-size: 14px;
                opacity: 0.9;
            }
            
            .container { max-width: 1200px; margin: 0 auto; }
            
            .member-card {
                background: white;
                border-radius: 12px;
                padding: 25px;
                margin-bottom: 25px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.2);
                transition: transform 0.2s;
            }
            
            .member-card:hover {
                transform: translateY(-5px);
            }
            
            .member-header {
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 20px;
                padding-bottom: 15px;
                border-bottom: 2px solid #f0f0f0;
            }
            
            .member-info h2 {
                font-size: 20px;
                color: #333;
                margin-bottom: 5px;
            }
            
            .member-details {
                font-size: 13px;
                color: #666;
            }
            
            .member-tier {
                text-align: right;
            }
            
            .tier-badge {
                display: inline-block;
                padding: 8px 16px;
                border-radius: 20px;
                font-weight: 600;
                font-size: 12px;
                color: white;
            }
            
            .spending-section {
                margin: 20px 0;
                padding: 15px;
                background: #f9f9f9;
                border-radius: 8px;
            }
            
            .spending-title {
                font-weight: 600;
                color: #333;
                margin-bottom: 10px;
                font-size: 13px;
                text-transform: uppercase;
                letter-spacing: 1px;
            }
            
            .category-list {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
                gap: 10px;
            }
            
            .category-item {
                padding: 10px;
                background: white;
                border-left: 4px solid #ddd;
                border-radius: 4px;
                font-size: 12px;
            }
            
            .category-name {
                font-weight: 600;
                color: #333;
            }
            
            .category-stats {
                color: #666;
                font-size: 11px;
                margin-top: 5px;
            }
            
            .offers-section {
                margin: 20px 0;
            }
            
            .offers-title {
                font-weight: 600;
                color: #333;
                margin-bottom: 15px;
                font-size: 13px;
                text-transform: uppercase;
                letter-spacing: 1px;
            }
            
            .offer {
                background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
                padding: 15px;
                margin-bottom: 10px;
                border-radius: 8px;
                border-left: 5px solid #667eea;
                position: relative;
                overflow: hidden;
            }
            
            .offer-badge {
                position: absolute;
                top: 10px;
                right: 10px;
                background: #667eea;
                color: white;
                padding: 4px 10px;
                border-radius: 20px;
                font-size: 11px;
                font-weight: 600;
            }
            
            .offer-name {
                font-weight: 600;
                color: #333;
                margin-bottom: 5px;
                font-size: 14px;
            }
            
            .offer-description {
                font-size: 12px;
                color: #666;
                margin-bottom: 8px;
            }
            
            .offer-reason {
                font-size: 11px;
                color: #999;
                font-style: italic;
            }
            
            .no-offers {
                color: #999;
                font-size: 13px;
                text-align: center;
                padding: 20px;
                background: #f9f9f9;
                border-radius: 8px;
            }
            
            footer {
                text-align: center;
                color: white;
                margin-top: 50px;
                font-size: 12px;
                opacity: 0.8;
            }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>💳 AMEX Membership Value Hub</h1>
            <p>Personalized rewards matched to your spending patterns</p>
        </div>
        
        <div class="container">
    '''
    
    # Add member cards
    for member_id, name, city, card_type, annual_spend in cardmembers:
        tier_color = get_card_tier_color(annual_spend)
        total_spend = get_total_spending(member_id)
        categories = get_category_breakdown(member_id)
        
        # Determine tier
        if annual_spend > 20000:
            tier_name = 'Platinum'
        elif annual_spend > 12000:
            tier_name = 'Gold'
        else:
            tier_name = 'Cobalt'
        
        html += f'''
        <div class="member-card">
            <div class="member-header">
                <div class="member-info">
                    <h2>{name}</h2>
                    <div class="member-details">{city} • {card_type} Card</div>
                </div>
                <div class="member-tier">
                    <div class="tier-badge" style="background: {tier_color};">{tier_name}</div>
                    <div style="color: #666; font-size: 12px; margin-top: 5px;">${annual_spend:,.0f}/year</div>
                </div>
            </div>
            
            <div class="spending-section">
                <div class="spending-title">Your Spending Profile</div>
                <div class="category-list">
        '''
        
        # Add categories
        for category, count, amount in categories:
            color = get_category_color(category)
            html += f'''
                    <div class="category-item" style="border-left-color: {color};">
                        <div class="category-name" style="color: {color};">{category}</div>
                        <div class="category-stats">{count}x • ${amount:.0f}</div>
                    </div>
            '''
        
        html += '''
                </div>
            </div>
            
            <div class="offers-section">
                <div class="offers-title">Recommended Offers</div>
        '''
        
        # Add offers
        if member_id in matches_by_member:
            for i, offer in enumerate(matches_by_member[member_id], 1):
                color = get_category_color(offer['category'])
                html += f'''
                <div class="offer" style="border-left-color: {color};">
                    <div class="offer-badge">#{i}</div>
                    <div class="offer-name">{offer['name']}</div>
                    <div class="offer-description">{offer['description']}</div>
                    <div class="offer-reason">💡 {offer['reason']}</div>
                </div>
                '''
        else:
            html += '<div class="no-offers">No matching offers at this time</div>'
        
        html += '''
            </div>
        </div>
        '''
    
    html += '''
        </div>
        
        <footer>
            AMEX Data System • Intelligent Personalization • 2024
        </footer>
    </body>
    </html>
    '''
    
    # Save and open
    if not os.path.exists('results'):
        os.makedirs('results')
    
    with open('results/dashboard.html', 'w') as f:
        f.write(html)
    
    print("✓ Dashboard created and opening in browser...\n")
    webbrowser.open('file://' + os.path.abspath('results/dashboard.html'))

if __name__ == '__main__':
    make_dashboard()