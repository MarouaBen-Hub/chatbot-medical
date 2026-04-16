# ============================================
# CODE CORRIGÉ - Normalisation correcte
# Normalise SEULEMENT les 8 colonnes numériques
# ============================================

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
import pickle
import warnings
warnings.filterwarnings('ignore')

print("=" * 70)
print("🏠 ENTRAÎNEMENT AVEC NORMALISATION CORRECTE")
print("=" * 70)

# ============================================
# 1. CHARGER LES DONNÉES
# ============================================
print("\n📂 Chargement des données...")
data = pd.read_csv("train.csv")
print(f"✅ {len(data)} propriétés chargées")

# ============================================
# 2. NETTOYAGE
# ============================================
print("\n🧹 Nettoyage...")

def nettoyer_donnees(df):
    df_clean = df.copy()
    for col in df_clean.columns:
        if df_clean[col].dtype == 'object':
            df_clean[col].fillna('None', inplace=True)
        else:
            df_clean[col].fillna(0, inplace=True)
    return df_clean

data_clean = nettoyer_donnees(data)
print(f"✅ Nettoyage terminé")

# ============================================
# 3. SÉLECTION DES FEATURES
# ============================================
print("\n🔧 Sélection des features...")

# 8 features numériques
numeric_features = [
    "GrLivArea",
    "OverallQual",
    "LotArea",
    "BedroomAbvGr",
    "FullBath",
    "GarageCars",
    "YearBuilt",
    "TotalBsmtSF"
]

# 2 features catégorielles
categorical_features = [
    "BldgType",
    "HouseStyle"
]

all_features = numeric_features + categorical_features
print(f"✅ {len(numeric_features)} numériques + {len(categorical_features)} catégorielles = {len(all_features)} total")

# ============================================
# 4. PRÉPARER X et y
# ============================================
X_data = data_clean[all_features].copy()
y = data_clean["SalePrice"]

# ============================================
# 5. ENCODER LES COLONNES CATÉGORIELLES
# ============================================
print("\n🔢 Encodage des colonnes catégorielles...")

label_encoders = {}

for col in categorical_features:
    le = LabelEncoder()
    X_data[col] = le.fit_transform(X_data[col].astype(str))
    label_encoders[col] = le
    print(f"  ✅ {col}: {len(le.classes_)} catégories → {list(le.classes_)}")

# ============================================
# 6. SPLIT TRAIN/TEST
# ============================================
print("\n✂️ Split Train/Test...")

X_train, X_test, y_train, y_test = train_test_split(
    X_data, y, test_size=0.2, random_state=42
)

print(f"✅ Train: {X_train.shape}")
print(f"✅ Test: {X_test.shape}")

# ============================================
# 7. NORMALISATION - SEULEMENT LES 8 COLONNES NUMÉRIQUES
# ============================================
print("\n📊 Normalisation (SEULEMENT les colonnes numériques)...")

# Créer le scaler
scaler = StandardScaler()

# Fit sur les 8 premières colonnes du train
scaler.fit(X_train[numeric_features])

# Transformer
X_train_scaled = X_train.copy()
X_test_scaled = X_test.copy()

X_train_scaled[numeric_features] = scaler.transform(X_train[numeric_features])
X_test_scaled[numeric_features] = scaler.transform(X_test[numeric_features])

print("✅ Normalisation appliquée sur les 8 colonnes numériques")
print("✅ Les 2 colonnes catégorielles encodées restent intactes")

# Vérification
print("\n🔍 Vérification:")
print(f"   Colonnes normalisées: {numeric_features}")
print(f"   Colonnes non-normalisées: {categorical_features}")
print(f"   X_train_scaled shape: {X_train_scaled.shape}")

# ============================================
# 8. ENTRAÎNEMENT DU MODÈLE
# ============================================
print("\n" + "=" * 70)
print("🤖 ENTRAÎNEMENT DU MODÈLE")
print("=" * 70)

# Gradient Boosting optimisé
model = GradientBoostingRegressor(
    n_estimators=200,
    max_depth=5,
    learning_rate=0.1,
    random_state=42
)

print("\n🔄 Entraînement en cours...")
model.fit(X_train_scaled, y_train)
print("✅ Entraînement terminé")

# ============================================
# 9. ÉVALUATION
# ============================================
print("\n📊 Évaluation...")

y_pred_train = model.predict(X_train_scaled)
y_pred_test = model.predict(X_test_scaled)

r2_train = r2_score(y_train, y_pred_train)
r2_test = r2_score(y_test, y_pred_test)
mae = mean_absolute_error(y_test, y_pred_test)
rmse = np.sqrt(mean_squared_error(y_test, y_pred_test))

print(f"\n✅ R² Train: {r2_train:.4f}")
print(f"✅ R² Test: {r2_test:.4f}")
print(f"✅ MAE: ${mae:,.0f}")
print(f"✅ RMSE: ${rmse:,.0f}")

# ============================================
# 10. SAUVEGARDE
# ============================================
print("\n" + "=" * 70)
print("💾 SAUVEGARDE DES FICHIERS")
print("=" * 70)

# Sauvegarder le modèle
pickle.dump(model, open("best_model.pkl", "wb"))
print("✅ best_model.pkl sauvegardé")

# Sauvegarder le scaler (qui normalise seulement les 8 colonnes)
pickle.dump(scaler, open("scaler.pkl", "wb"))
print("✅ scaler.pkl sauvegardé")

# Sauvegarder les encodeurs
pickle.dump(label_encoders, open("label_encoders.pkl", "wb"))
print("✅ label_encoders.pkl sauvegardé")

# Métadonnées
metadata = {
    'model_name': 'Gradient Boosting',
    'r2_score': float(r2_test),
    'mae': float(mae),
    'rmse': float(rmse),
    'numeric_features': numeric_features,
    'categorical_features': categorical_features,
    'all_features': all_features
}
pickle.dump(metadata, open("model_metadata.pkl", "wb"))
print("✅ model_metadata.pkl sauvegardé")

# ============================================
# 11. TEST - IMPACT DU TYPE
# ============================================
print("\n" + "=" * 70)
print("🧪 TEST - Impact du Type de Maison")
print("=" * 70)

# Test 1: Villa 2 étages
test_villa = pd.DataFrame({
    'GrLivArea': [1500],
    'OverallQual': [7],
    'LotArea': [8000],
    'BedroomAbvGr': [3],
    'FullBath': [2],
    'GarageCars': [2],
    'YearBuilt': [2005],
    'TotalBsmtSF': [800],
    'BldgType': ['1Fam'],
    'HouseStyle': ['2Story']
})

# Test 2: Townhouse 1 étage
test_townhouse = pd.DataFrame({
    'GrLivArea': [1500],
    'OverallQual': [7],
    'LotArea': [8000],
    'BedroomAbvGr': [3],
    'FullBath': [2],
    'GarageCars': [2],
    'YearBuilt': [2005],
    'TotalBsmtSF': [800],
    'BldgType': ['TwnhsE'],
    'HouseStyle': ['1Story']
})

# Encoder les catégorielles
for test_df in [test_villa, test_townhouse]:
    for col in categorical_features:
        test_df[col] = label_encoders[col].transform(test_df[col].astype(str))

# Normaliser SEULEMENT les 8 colonnes numériques
test_villa_scaled = test_villa.copy()
test_townhouse_scaled = test_townhouse.copy()

test_villa_scaled[numeric_features] = scaler.transform(test_villa[numeric_features])
test_townhouse_scaled[numeric_features] = scaler.transform(test_townhouse[numeric_features])

# Prédire
prix_villa = model.predict(test_villa_scaled)[0]
prix_townhouse = model.predict(test_townhouse_scaled)[0]

print(f"\n📋 Même maison, types différents:")
print(f"  🏠 Villa 2 étages:    ${prix_villa:,.0f}")
print(f"  🏘️ Townhouse 1 étage: ${prix_townhouse:,.0f}")
print(f"  💰 Différence:        ${abs(prix_villa - prix_townhouse):,.0f} ({abs(prix_villa - prix_townhouse) / prix_townhouse * 100:.1f}%)")

if abs(prix_villa - prix_townhouse) > 1000:
    print("\n✅ LE TYPE DE MAISON INFLUENCE VRAIMENT !")
else:
    print("\n⚠️ Le type a peu d'influence")

# ============================================
# 12. RÉSUMÉ FINAL
# ============================================
print("\n" + "=" * 70)
print("✅ ENTRAÎNEMENT TERMINÉ AVEC SUCCÈS !")
print("=" * 70)

print("\n📦 Fichiers créés:")
print("  1. best_model.pkl")
print("  2. scaler.pkl (normalise seulement les 8 colonnes numériques)")
print("  3. label_encoders.pkl")
print("  4. model_metadata.pkl")

print("\n📊 Résumé:")
print(f"  • Modèle: Gradient Boosting")
print(f"  • R² Test: {r2_test:.4f} ({r2_test * 100:.1f}%)")
print(f"  • MAE: ${mae:,.0f}")
print(f"  • Features: 8 numériques (normalisées) + 2 catégorielles (non normalisées)")

print("\n🚀 Prêt pour Streamlit !")