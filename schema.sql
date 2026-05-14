-- Create Cardmembers table
CREATE TABLE cardmembers (
    id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT,
    lat REAL,
    lon REAL,
    card_type TEXT,
    joined_date TEXT,
    annual_spend REAL
);

-- Create Transactions table
CREATE TABLE transactions (
    id INTEGER PRIMARY KEY,
    cardmember_id INTEGER,
    amount REAL,
    category TEXT,
    merchant TEXT,
    lat REAL,
    lon REAL,
    date TEXT
);

-- Create Offers table
CREATE TABLE offers (
    id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    points INTEGER,
    min_spend REAL,
    max_spend REAL,
    description TEXT
);

-- Create Matches table (results)
CREATE TABLE matches (
    id INTEGER PRIMARY KEY,
    cardmember_id INTEGER,
    offer_id INTEGER,
    score REAL,
    reason TEXT,
    clicked INTEGER DEFAULT 0
);