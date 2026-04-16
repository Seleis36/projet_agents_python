import yfinance as yf

def evaluer_portefeuille(actions_str: str) -> str:
    """Calcule la valeur totale d'un portefeuille d'actions.
    Entrée : actions au format SYMBOLE:QUANTITE séparés par | (ex: AAPL:10|MSFT:5)
    """
    try:
        if not actions_str:
            return "Portefeuille vide."
            
        lignes = actions_str.split('|')
        total = 0.0
        valeur_precedente_totale = 0.0
        details = []

        for ligne in lignes:
            parts = ligne.split(':')
            if len(parts) != 2:
                continue
            symbole, quantite = parts[0].strip().upper(), float(parts[1].strip())
            
            ticker = yf.Ticker(symbole)
            info = ticker.history(period="2d")
            
            if info.empty:
                details.append(f"{symbole} (Introuvable)")
                continue
                
            cours_actuel = info['Close'].iloc[-1]
            valeur_ligne = cours_actuel * quantite
            total += valeur_ligne
            
            if len(info) > 1:
                cours_precedent = info['Close'].iloc[-2]
                valeur_precedente_totale += cours_precedent * quantite
            else:
                valeur_precedente_totale += cours_actuel * quantite
                
            details.append(f"{symbole} : {quantite} x {cours_actuel:.2f} $ = {valeur_ligne:.2f} $")

        if valeur_precedente_totale > 0:
            variation_globale = ((total - valeur_precedente_totale) / valeur_precedente_totale) * 100
        else:
            variation_globale = 0.0
            
        tendance = '📈' if variation_globale >= 0 else '📉'
        
        resultat = "Détails du portefeuille :\n" + "\n".join(details)
        resultat += f"\n\nValeur totale : {total:.2f} $\nVariation globale du jour : {variation_globale:+.2f}% {tendance}"
        
        return resultat
    except Exception as e:
        return f"Erreur lors de l'évaluation du portefeuille : {e}"
