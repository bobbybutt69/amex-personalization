import sqlite3
import os

def setup():
    # Delete old database if it exists
    if os.path.exists('amex.db'):
        os.remove('amex.db')
        print("Cleared old database")
    
    # Create new database
    conn = sqlite3.connect('amex.db')
    cursor = conn.cursor()
    
    # Read and run schema
    with open('schema.sql', 'r') as f:
        cursor.executescript(f.read())
    
    # Read and run sample data
    with open('sample_data.sql', 'r') as f:
        cursor.executescript(f.read())
    
    conn.commit()
    conn.close()
    
    print("✓ Database created with sample data\n")

if __name__ == '__main__':
    setup()