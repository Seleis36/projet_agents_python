import sqlite3

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

def rechercher_client(query: str) -> str:
    """Recherche un client par nom ou par identifiant."""
    query = query.strip()
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Recherche par ID
    cursor.execute("SELECT * FROM clients WHERE id = ?", (query.upper(),))
    client = cursor.fetchone()
    
    # Recherche par nom si ID non trouvé
    if not client:
        cursor.execute("SELECT * FROM clients WHERE nom LIKE ?", ('%' + query + '%',))
        client = cursor.fetchone()
        
    conn.close()
    
    if client:
        return f"Client : {client['nom']} | Solde : {client['solde_compte']:.2f} € | Type de compte : {client['type_compte']}"
    return f"Aucun client trouvé pour : '{query}'"

def rechercher_produit(query: str) -> str:
    """Recherche un produit par nom ou identifiant. Retourne prix HT, TVA, prix TTC, stock."""
    query = query.strip()
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Recherche par ID
    cursor.execute("SELECT * FROM produits WHERE id = ?", (query.upper(),))
    produit = cursor.fetchone()
    
    # Recherche par nom si ID non trouvé
    if not produit:
        cursor.execute("SELECT * FROM produits WHERE nom LIKE ?", ('%' + query + '%',))
        produit = cursor.fetchone()
        
    conn.close()
    
    if produit:
        tva = produit['prix_ht'] * 0.20
        prix_ttc = produit['prix_ht'] + tva
        return (f"Produit : {produit['nom']} | Prix HT : {produit['prix_ht']:.2f} € "
                f"| TVA : {tva:.2f} € | Prix TTC : {prix_ttc:.2f} € | Stock : {produit['stock']}")
    return f"Aucun produit trouvé pour : '{query}'"

def lister_tous_les_clients(query: str = "") -> str:
    """Retourne la liste complète de tous les clients."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clients")
    clients = cursor.fetchall()
    conn.close()
    
    result = "Liste des clients :\n"
    for client in clients:
        result += f"  {client['id']} : {client['nom']} | {client['type_compte']} | Solde : {client['solde_compte']:.2f} €\n"
    return result

if __name__ == "__main__":
    print("=== Test rechercher_client ===")
    print(rechercher_client("Marie Dupont"))
    print(rechercher_client("C002"))
    print(rechercher_client("inconnu"))

    print("\n=== Test rechercher_produit ===")
    print(rechercher_produit("P001"))
    print(rechercher_produit("Souris"))
    print(rechercher_produit("inconnu"))

    print("\n=== Test lister_tous_les_clients ===")
    print(lister_tous_les_clients())
