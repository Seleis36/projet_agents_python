import yfinance as yf
import random

CRYPTOS = {
    "BTC": { "nom": "Bitcoin",  "prix_base": 67500.00 },
    "ETH": { "nom": "Ethereum", "prix_base": 3200.00  },
    "SOL": { "nom": "Solana",   "prix_base": 175.00   },
}

def obtenir_cours_action(symbole: str) -> str:
    """Retourne le cours réel d'une action via yfinance avec sa variation."""
    symbole = symbole.strip().upper()
    try:
        ticker = yf.Ticker(symbole)
        info = ticker.history(period="2d")
        if info.empty or len(info) < 1:
            return f"Action '{symbole}' non trouvée."
            
        cours_actuel = info['Close'].iloc[-1]
        
        if len(info) > 1:
            cours_precedent = info['Close'].iloc[-2]
            variation_pct = ((cours_actuel - cours_precedent) / cours_precedent) * 100
        else:
            variation_pct = 0.0
            
        tendance = '📈' if variation_pct >= 0 else '📉'
        # On peut aussi ajouter le volume si besoin
        volume = info['Volume'].iloc[-1]
        
        return f"{symbole} {tendance} : {cours_actuel:.2f} $ ({variation_pct:+.2f}%) - Volume: {volume}"
    except Exception as e:
        return f"Erreur lors de la récupération du cours de '{symbole}': {e}"

def obtenir_cours_crypto(symbole: str) -> str:
    """Retourne le cours simulé d'une cryptomonnaie avec sa variation (+/-5%)."""
    symbole = symbole.strip().upper()
    if symbole not in CRYPTOS:
        return f"Crypto '{symbole}' non trouvée."
    crypto = CRYPTOS[symbole]
    variation_pct = random.uniform(-5.0, 5.0)
    cours = crypto['prix_base'] * (1 + variation_pct / 100)
    tendance = '📈' if variation_pct >= 0 else '📉'
    return f"{symbole} {tendance} : {cours:.2f} $ ({variation_pct:+.2f}%)"

if __name__ == "__main__":
    print("=== Test obtenir_cours_action ===")
    for symbole in ["AAPL", "MSFT", "TSLA", "INCONNU"]:
        print(obtenir_cours_action(symbole))

    print("\n=== Test obtenir_cours_crypto ===")
    for symbole in ["BTC", "ETH", "SOL", "DOGE"]:
        print(obtenir_cours_crypto(symbole))
