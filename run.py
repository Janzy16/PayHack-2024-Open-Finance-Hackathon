from app import create_app
import sqlite3
import os

def print_database_structure():
    def get_db_path(db_name):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(base_dir, '..', 'database', db_name)

    print("\n=== DATABASE STRUCTURE ===")
    
    # Internal Database
    print("\n=== INTERNAL DATABASE ===")
    internal_db = sqlite3.connect(get_db_path('internal.db'))
    cursor = internal_db.cursor()
    
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cursor.fetchall()
    
    for table in tables:
        table_name = table[0]
        print(f"\nTable: {table_name}")
        
        # Get columns
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = cursor.fetchall()
        print("Columns:")
        for col in columns:
            nullable = "NULL" if not col[3] else "NOT NULL"
            pk = "PRIMARY KEY" if col[5] else ""
            print(f"  - {col[1]} {col[2]} {nullable} {pk}")
            
        # Get row count
        cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
        count = cursor.fetchone()[0]
        print(f"Row count: {count}")
    
    internal_db.close()
    
    # Emission Factors Database
    print("\n=== EMISSION FACTORS DATABASE ===")
    eco_db = sqlite3.connect(get_db_path('emission_factors.db'))
    eco_cursor = eco_db.cursor()
    
    eco_cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    eco_tables = eco_cursor.fetchall()
    
    for table in eco_tables:
        table_name = table[0]
        print(f"\nTable: {table_name}")
        
        # Get columns
        eco_cursor.execute(f"PRAGMA table_info({table_name})")
        columns = eco_cursor.fetchall()
        print("Columns:")
        for col in columns:
            nullable = "NULL" if not col[3] else "NOT NULL"
            pk = "PRIMARY KEY" if col[5] else ""
            print(f"  - {col[1]} {col[2]} {nullable} {pk}")
            
        # Get row count
        eco_cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
        count = eco_cursor.fetchone()[0]
        print(f"Row count: {count}")
    
    eco_db.close()

app = create_app()

if __name__ == '__main__':
    print("\nStarting Flask application...")
    print_database_structure()
    print("\nFlask application running on http://localhost:8000")
    app.run(host='127.0.0.1', port=8000, debug=True)