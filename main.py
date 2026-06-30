import yfinance as yf
import pandas as pd
import pandas_ta as ta

# 1. Configuration
START_DATE = "2006-01-01"
END_DATE = "2026-01-01"

# Les Tickers
TICKER_MSCI = "URTH"       # Ton ETF cible
TICKER_EURUSD = "EURUSD=X" # Taux de change Euro/Dollar
TICKER_TAUX = "^TNX"       # Taux d'intérêt (Bons du Trésor US à 10 ans)

print("Téléchargement des données en cours...")

# 2. Collecte des données
# On télécharge les données de clôture (Close) pour les trois actifs
msci = yf.download(TICKER_MSCI, start=START_DATE, end=END_DATE)['Close']
eurusd = yf.download(TICKER_EURUSD, start=START_DATE, end=END_DATE)['Close']
taux = yf.download(TICKER_TAUX, start=START_DATE, end=END_DATE)['Close']

# 3. Fusion (Merge) des données dans un seul tableau
# pd.concat assemble les colonnes en alignant automatiquement les dates
df = pd.concat([msci, eurusd, taux], axis=1)
# On renomme les colonnes pour que ce soit propre
df.columns = ['Prix_MSCI', 'Taux_EUR_USD', 'Taux_Interet_US']

# On supprime les jours où il manque une des trois données (ex: jours fériés)
df = df.dropna()

print("Calcul des indicateurs techniques...")

# 4. Feature Engineering sur le prix de l'ETF
# (Note : pandas_ta s'applique généralement à des Series individuelles)
df['RSI_14'] = ta.rsi(df['Prix_MSCI'], length=14)
df['SMA_20'] = ta.sma(df['Prix_MSCI'], length=20)
df['SMA_50'] = ta.sma(df['Prix_MSCI'], length=50)

# 5. Création de la Cible
df['Target_10d_pct'] = df['Prix_MSCI'].pct_change(10).shift(-10)

# Nettoyage final
df = df.dropna()

# 6. Export
FILENAME = "msci_complet_data.csv"
df.to_csv(FILENAME)

print(f"\n--- Terminé ! ---")
print(f"Fichier sauvegardé : {FILENAME}")
print(f"Aperçu des données :\n{df.head()}")
