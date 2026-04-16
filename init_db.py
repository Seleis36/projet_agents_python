import sqlite3

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clients (
            id TEXT PRIMARY KEY,
            nom TEXT,
            email TEXT,
            ville TEXT,
            solde_compte REAL,
            type_compte TEXT,
            date_inscription TEXT,
            achats_total REAL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS produits (
            id TEXT PRIMARY KEY,
            nom TEXT,
            prix_ht REAL,
            stock INTEGER
        )
    ''')

    clients_data = [
        ("C001", "Marie Dupont", "marie.dupont@email.fr", "Paris", 15420.50, "Premium", "2021-03-15", 8750.00),
        ("C002", "Jean Martin", None, None, 3200.00, "Standard", None, None),
        ("C003", "Sophie Bernard", None, None, 28900.00, "VIP", None, None),
        ("C004", "Lucas Petit", None, None, 750.00, "Standard", None, None)
    ]

    produits_data = [
        ("P001", "Ordinateur portable Pro", 899.00, 45),
        ("P002", "Souris ergonomique", 49.90, 120),
        ("P003", "Bureau réglable", 350.00, 18),
        ("P004", "Casque audio sans fil", 129.00, 67),
        ("P005", "Écran 27 pouces 4K", 549.00, 30)
    ]

    cursor.executemany('INSERT OR IGNORE INTO clients (id, nom, email, ville, solde_compte, type_compte, date_inscription, achats_total) VALUES (?, ?, ?, ?, ?, ?, ?, ?)', clients_data)
    cursor.executemany('INSERT OR IGNORE INTO produits (id, nom, prix_ht, stock) VALUES (?, ?, ?, ?)', produits_data)

    conn.commit()
    conn.close()
    print("Base de données SQLite initialisée.")

if __name__ == "__main__":
    init_db()
