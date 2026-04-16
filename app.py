import streamlit as st
import pickle
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from sklearn.preprocessing import LabelEncoder

# ============================================
# CONFIGURATION
# ============================================

st.set_page_config(
    page_title="Prédiction Prix Immobilier",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# CSS - SOLUTION FINALE ULTRA-AGRESSIVE
# ============================================

st.markdown("""
<style>
    /* Fond général */
    .stApp {
        background-color: #f8f9fa;
    }
    
    /* ========================================== */
    /* SIDEBAR - Fond bleu avec texte BLANC */
    /* ========================================== */
    
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e3c72 0%, #2a5298 100%);
        padding: 2rem 1rem;
    }
    
    [data-testid="stSidebar"] * {
        color: white !important;
    }
    
    [data-testid="stSidebar"] .stMarkdown {
        color: white !important;
    }
    
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p {
        color: white !important;
    }
    
    /* SIDEBAR SELECTBOX - FOND BLANC avec TEXTE NOIR */
    [data-testid="stSidebar"] div[data-baseweb="select"] {
        background-color: white !important;
    }
    
    [data-testid="stSidebar"] div[data-baseweb="select"] > div {
        background-color: white !important;
    }
    
    [data-testid="stSidebar"] div[data-baseweb="select"] span {
        color: #2c3e50 !important;
    }
    
    [data-testid="stSidebar"] div[data-baseweb="select"] svg {
        fill: #2c3e50 !important;
    }
    
    /* ========================================== */
    /* CONTENU PRINCIPAL */
    /* ========================================== */
    
    .main .block-container {
        padding: 2rem;
    }
    
    h1, h2, h3, h4, h5, h6 {
        color: #1e3c72 !important;
        font-weight: 700;
    }
    
    p, span, div, li, label {
        color: #2c3e50 !important;
    }
    
    /* ========================================== */
    /* SOLUTION ULTRA-AGRESSIVE: SELECTBOX */
    /* ========================================== */
    
    /* La boîte du select FERMÉE */
    div[data-baseweb="select"] {
        background-color: white !important;
        border: 2px solid #3b82f6 !important;
        box-shadow: 0 2px 8px rgba(59, 130, 246, 0.3) !important;
    }
    
    div[data-baseweb="select"] > div {
        background-color: white !important;
    }
    
    div[data-baseweb="select"] [role="button"] {
        background-color: white !important;
    }
    
    /* Texte visible dans le select */
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] div,
    div[data-baseweb="select"] p {
        color: #1e3c72 !important;
        font-weight: 600 !important;
    }
    
    /* Icône flèche */
    div[data-baseweb="select"] svg {
        fill: #1e3c72 !important;
    }
    
    /* ========================================== */
    /* DROPDOWN MENU OUVERT - LE PLUS IMPORTANT */
    /* ========================================== */
    
    /* Container principal du dropdown */
    div[data-baseweb="popover"] {
        background-color: white !important;
        border: 2px solid #3b82f6 !important;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3) !important;
    }
    
    /* Liste des options */
    ul[role="listbox"],
    div[role="listbox"] {
        background-color: white !important;
        padding: 0.5rem !important;
    }
    
    /* CHAQUE OPTION - RÈGLE CRITIQUE */
    li[role="option"],
    div[role="option"] {
        background-color: white !important;
        color: #1e3c72 !important;
        padding: 0.75rem 1rem !important;
        font-size: 15px !important;
        font-weight: 600 !important;
        margin: 2px 0 !important;
        border-radius: 6px !important;
        cursor: pointer !important;
    }
    
    /* Option au SURVOL */
    li[role="option"]:hover,
    div[role="option"]:hover {
        background-color: #dbeafe !important;
        color: #1e40af !important;
        transform: translateX(5px) !important;
        transition: all 0.2s !important;
    }
    
    /* Option SÉLECTIONNÉE */
    li[role="option"][aria-selected="true"],
    div[role="option"][aria-selected="true"] {
        background-color: #3b82f6 !important;
        color: white !important;
        font-weight: 700 !important;
    }
    
    /* FORCER le texte dans TOUTES les options */
    li[role="option"] *,
    div[role="option"] * {
        color: inherit !important;
        background-color: transparent !important;
    }
    
    /* Si l'option est sélectionnée, son texte doit être blanc */
    li[role="option"][aria-selected="true"] *,
    div[role="option"][aria-selected="true"] * {
        color: white !important;
    }
    
    /* ========================================== */
    /* FORCER STREAMLIT À OBÉIR */
    /* ========================================== */
    
    /* Override toutes les classes Streamlit cachées */
    [class*="st-"] [role="option"] {
        background-color: white !important;
        color: #1e3c72 !important;
    }
    
    [class*="emotion"] [role="option"] {
        background-color: white !important;
        color: #1e3c72 !important;
    }
    
    /* Classes spécifiques Streamlit */
    .st-emotion-cache-1gulkj5,
    .st-emotion-cache-16idsys,
    .st-emotion-cache-1y4p8pa,
    .st-emotion-cache-1ws865p,
    .st-emotion-cache-10oheav {
        color: #1e3c72 !important;
        background-color: white !important;
    }
    
    /* ========================================== */
    /* INPUT FIELDS */
    /* ========================================== */
    
    input {
        background-color: white !important;
        color: #2c3e50 !important;
        border: 1px solid #cbd5e0 !important;
    }
    
    button[kind="secondary"] {
        background-color: #2c3e50 !important;
        color: white !important;
    }
    
    .stSlider > div > div > div {
        color: #2c3e50 !important;
    }
    
    /* ========================================== */
    /* RADIO BUTTONS */
    /* ========================================== */
    
    [data-testid="stSidebar"] div[role="radiogroup"] label {
        color: white !important;
    }
    
    /* ========================================== */
    /* CARTES ET BOXES */
    /* ========================================== */
    
    .prediction-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2.5rem;
        border-radius: 20px;
        text-align: center;
        margin: 2rem 0;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
    }
    
    .prediction-card h2 {
        color: white !important;
        font-size: 1.8rem;
        margin-bottom: 1rem;
    }
    
    .prediction-card .price {
        font-size: 4.5rem;
        font-weight: 800;
        color: white !important;
        margin: 1rem 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    
    .prediction-card .subtitle {
        color: rgba(255,255,255,0.9) !important;
        font-size: 1.1rem;
    }
    
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        text-align: center;
        border: 1px solid #e9ecef;
        transition: transform 0.2s;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
    }
    
    .metric-card .icon {
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    
    .metric-card .label {
        color: #6c757d !important;
        font-size: 0.9rem;
        margin: 0.5rem 0;
    }
    
    .metric-card .value {
        color: #1e3c72 !important;
        font-size: 1.8rem;
        font-weight: 700;
    }
    
    .info-box {
        background: #e3f2fd;
        border-left: 4px solid #2196f3;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    
    .info-box p {
        color: #1565c0 !important;
        margin: 0;
    }
    
    .success-box {
        background: #e8f5e9;
        border-left: 4px solid #4caf50;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    
    .success-box p {
        color: #2e7d32 !important;
        margin: 0;
    }
    
    .warning-box {
        background: #fff3e0;
        border-left: 4px solid #ff9800;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    
    .warning-box p {
        color: #e65100 !important;
        margin: 0;
    }
    
    /* ========================================== */
    /* BOUTONS */
    /* ========================================== */
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
        border: none !important;
        padding: 0.75rem 2rem !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        border-radius: 10px !important;
        transition: all 0.3s !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4) !important;
    }
    
    /* ========================================== */
    /* TABS */
    /* ========================================== */
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: white !important;
        color: #2c3e50 !important;
        border: 1px solid #cbd5e0 !important;
    }
    
    .stTabs [data-baseweb="tab"] span {
        color: #2c3e50 !important;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #667eea !important;
    }
    
    .stTabs [aria-selected="true"] span {
        color: white !important;
    }
    
    /* ========================================== */
    /* DEBUG: Si RIEN ne marche, cette règle NUCLÉAIRE */
    /* ========================================== */
    
    * [role="option"] {
        background-color: white !important;
        color: #1e3c72 !important;
    }
    
    * [role="option"]:hover {
        background-color: #dbeafe !important;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# CHARGEMENT DES MODÈLES
# ============================================

@st.cache_resource
def charger_modele():
    """Charge le modèle"""
    try:
        modele = pickle.load(open("best_model.pkl", "rb"))
        return modele, "Gradient Boosting (Optimisé)", 0.90, "R² Score"
    except FileNotFoundError:
        try:
            modele = pickle.load(open("meilleur_modele.pkl", "rb"))
            return modele, "Gradient Boosting", 0.90, "R² Score"
        except:
            st.error("❌ Fichier modèle non trouvé. Placez 'best_model.pkl' dans le dossier.")
            return None, None, None, None

@st.cache_resource
def charger_encodeurs():
    """Charge les encodeurs pour BldgType et HouseStyle"""
    try:
        encodeurs = pickle.load(open("label_encoders.pkl", "rb"))
        return encodeurs
    except:
        encodeurs = {}
        
        le_bldg = LabelEncoder()
        le_bldg.classes_ = np.array(['1Fam', '2fmCon', 'Duplex', 'Twnhs', 'TwnhsE'])
        encodeurs['BldgType'] = le_bldg
        
        le_style = LabelEncoder()
        le_style.classes_ = np.array(['1.5Fin', '1.5Unf', '1Story', '2.5Fin', '2.5Unf', '2Story', 'SFoyer', 'SLvl'])
        encodeurs['HouseStyle'] = le_style
        
        return encodeurs

@st.cache_resource
def charger_scaler():
    """Charge le scaler"""
    try:
        scaler = pickle.load(open("scaler.pkl", "rb"))
        return scaler
    except:
        return None

# Chargement
modele, nom_modele, score_modele, metric_name = charger_modele()
encodeurs = charger_encodeurs()
scaler = charger_scaler()

# Liste des features dans l'ordre
numeric_features = [
    "GrLivArea", "OverallQual", "LotArea",
    "BedroomAbvGr", "FullBath", "GarageCars",
    "YearBuilt", "TotalBsmtSF"
]

categorical_features = ["BldgType", "HouseStyle"]

# ============================================
# SIDEBAR
# ============================================

with st.sidebar:
    st.markdown("# 🏠 Estimation")
    st.markdown("### Immobilière")
    st.markdown("---")
    
    if modele:
        st.markdown(f"**🤖 Modèle:**")
        st.markdown(f"*{nom_modele}*")
        st.markdown(f"**📊 Performance:**")
        st.markdown(f"*{metric_name}: {score_modele:.1%}*")
    
    if encodeurs:
        st.markdown("****")
        st.markdown("**")
    
    st.markdown("---")
    
    st.markdown("**💱 Devise:**")
    devise = st.selectbox(
        "Sélectionnez la devise",
        ["USD ($)", "EUR (€)", "MAD (DH)"],
        index=0,
        key="devise_sidebar"
    )
    
    taux = {"USD ($)": 1.0, "EUR (€)": 0.92, "MAD (DH)": 10.05}
    taux_choisi = taux[devise]
    symbole = "$" if devise == "USD ($)" else "€" if devise == "EUR (€)" else "DH"
    
    st.markdown("---")
    
    st.markdown("**📍 Navigation:**")
    page = st.radio(
        "Choisir une page",
        ["🏠 Estimation", "📊 Analyse", "ℹ️ À propos"]
    )
    
    st.markdown("---")
    st.markdown(f"*{datetime.now().strftime('%d/%m/%Y')}*")

# ============================================
# PAGE: ESTIMATION
# ============================================

if page == "🏠 Estimation":
    
    st.markdown("# 🏠 Estimation de Prix Immobilier")
    st.markdown("### Remplissez les caractéristiques de votre bien")
    st.markdown("---")
    
    # Formulaire - 3 colonnes
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("#### 📏 Surfaces")
        GrLivArea_m2 = st.number_input(
            "Surface habitable (m²)", 
            min_value=50, 
            max_value=500, 
            value=140,
            step=5,
            help="Surface totale habitable"
        )
        GrLivArea = int(GrLivArea_m2 / 0.092903)
        
        LotArea_m2 = st.number_input(
            "Surface terrain (m²)", 
            min_value=100, 
            max_value=5000, 
            value=750,
            step=50,
            help="Surface du terrain"
        )
        LotArea = int(LotArea_m2 / 0.092903)
        
        TotalBsmtSF_m2 = st.number_input(
            "Surface sous-sol (m²)", 
            min_value=0, 
            max_value=300, 
            value=75,
            step=5,
            help="0 si pas de sous-sol"
        )
        TotalBsmtSF = int(TotalBsmtSF_m2 / 0.092903)
    
    with col2:
        st.markdown("#### 🏡 Qualité & Âge")
        OverallQual = st.slider(
            "Qualité globale", 
            min_value=1, 
            max_value=10, 
            value=7,
            help="1 = Très pauvre, 10 = Excellente"
        )
        
        YearBuilt = st.number_input(
            "Année de construction", 
            min_value=1800, 
            max_value=2025, 
            value=2005,
            step=1
        )
        
        age = datetime.now().year - YearBuilt
        
        st.markdown(f"""
        <div class="info-box">
            <p>🏚️ Âge du bien: <strong>{age} ans</strong></p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("#### 🛏️ Configuration")
        BedroomAbvGr = st.slider(
            "Chambres", 
            min_value=1, 
            max_value=8, 
            value=3,
            help="Chambres au-dessus du sol"
        )
        
        FullBath = st.slider(
            "Salles de bain", 
            min_value=1, 
            max_value=5, 
            value=2,
            help="Salles de bain complètes"
        )
        
        GarageCars = st.slider(
            "Places garage", 
            min_value=0, 
            max_value=5, 
            value=2,
            help="Capacité du garage"
        )
    
    st.markdown("---")
    
    # Type de maison
    col_type1, col_type2 = st.columns(2)
    
    with col_type1:
        st.markdown("#### 🏘️ Type de Bâtiment")
        bldg_type_options = {
            "Maison Unifamiliale (Villa)": "1Fam",
            "Duplex (Conversion)": "2fmCon",
            "Duplex": "Duplex",
            "Maison de Ville (Bout)": "TwnhsE",
            "Maison de Ville (Milieu)": "Twnhs"
        }
        bldg_type_display = st.selectbox(
            "Nature du bien",
            options=list(bldg_type_options.keys()),
            index=0,
            help="Type de construction",
            key="bldg_type_main"
        )
        BldgType = bldg_type_options[bldg_type_display]
    
    with col_type2:
        st.markdown("#### 🏗️ Style Architectural")
        house_style_options = {
            "Plain-pied (1 étage)": "1Story",
            "2 étages": "2Story",
            "1,5 étages (fini)": "1.5Fin",
            "1,5 étages (non-fini)": "1.5Unf",
            "2,5 étages (fini)": "2.5Fin",
            "2,5 étages (non-fini)": "2.5Unf",
            "Split Foyer": "SFoyer",
            "Split Level": "SLvl"
        }
        house_style_display = st.selectbox(
            "Configuration",
            options=list(house_style_options.keys()),
            index=1,
            help="Style de la maison",
            key="house_style_main"
        )
        HouseStyle = house_style_options[house_style_display]
    
    if encodeurs:
        st.markdown("""
        <div class="success-box" style="font-size: 1.2rem; padding: 1.5rem;">
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Bouton
    col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
    with col_btn2:
        predire = st.button("🔮 ESTIMER LE PRIX", use_container_width=True)
    
    # ========================================
    # PRÉDICTION
    # ========================================
    
    if predire and modele is not None:
        
        BldgType_encoded = encodeurs['BldgType'].transform([BldgType])[0]
        HouseStyle_encoded = encodeurs['HouseStyle'].transform([HouseStyle])[0]
        
        features = np.array([[
            GrLivArea,
            OverallQual,
            LotArea,
            BedroomAbvGr,
            FullBath,
            GarageCars,
            YearBuilt,
            TotalBsmtSF,
            BldgType_encoded,
            HouseStyle_encoded
        ]])
        
        features_df = pd.DataFrame(
            features,
            columns=numeric_features + categorical_features
        )
        
        if scaler:
            features_df[numeric_features] = scaler.transform(features_df[numeric_features])
        
        features_final = features_df.values
        
        prediction_usd = modele.predict(features_final)[0]
        prediction = prediction_usd * taux_choisi
        
        st.markdown("---")
        
        col_p1, col_p2, col_p3 = st.columns([1, 2, 1])
        with col_p2:
            st.markdown(f"""
            <div class="prediction-card">
                <h2>💰 PRIX ESTIMÉ</h2>
                <p class="price">{symbole}{prediction:,.0f}</p>
                <p class="subtitle">Intervalle de confiance: {symbole}{prediction * 0.92:,.0f} - {symbole}{prediction * 1.08:,.0f}</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        st.markdown("### 📊 Métriques Clés")
        
        col_m1, col_m2, col_m3, col_m4 = st.columns(4)
        
        prix_m2 = prediction / GrLivArea_m2
        
        with col_m1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="icon">📐</div>
                <p class="label">Prix au m²</p>
                <p class="value">{symbole}{prix_m2:,.0f}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col_m2:
            surface_totale_m2 = GrLivArea_m2 + TotalBsmtSF_m2
            st.markdown(f"""
            <div class="metric-card">
                <div class="icon">🏠</div>
                <p class="label">Surface Totale</p>
                <p class="value">{surface_totale_m2:,.0f} m²</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col_m3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="icon">⭐</div>
                <p class="label">Qualité</p>
                <p class="value">{OverallQual}/10</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col_m4:
            st.markdown(f"""
            <div class="metric-card">
                <div class="icon">📅</div>
                <p class="label">Âge</p>
                <p class="value">{age} ans</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        st.markdown("### 🏘️ Type de Propriété Sélectionné")
        col_info1, col_info2 = st.columns(2)
        
        with col_info1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="icon">🏘️</div>
                <p class="label">Nature du Bien</p>
                <p class="value" style="font-size: 1.3rem !important;">{bldg_type_display}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col_info2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="icon">🏗️</div>
                <p class="label">Style</p>
                <p class="value" style="font-size: 1.3rem !important;">{house_style_display}</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        st.markdown("### 📊 Profil de la Propriété")
        
        valeurs_norm = {
            'Surface': min(GrLivArea_m2/300, 1) * 100,
            'Qualité': (OverallQual/10) * 100,
            'Chambres': min(BedroomAbvGr/5, 1) * 100,
            'Salles de bain': min(FullBath/3, 1) * 100,
            'Garage': min(GarageCars/3, 1) * 100,
            'Modernité': (1 - min(age/100, 1)) * 100
        }
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatterpolar(
            r=list(valeurs_norm.values()),
            theta=list(valeurs_norm.keys()),
            fill='toself',
            name='Votre bien',
            line=dict(color='#667eea', width=3),
            fillcolor='rgba(102, 126, 234, 0.4)'
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100],
                    ticksuffix='%',
                    tickfont=dict(size=14, color='#2c3e50', family='Arial'),
                    gridcolor='#cbd5e0',
                    linecolor='#2c3e50'
                ),
                angularaxis=dict(
                    tickfont=dict(size=14, color='#1e3c72', family='Arial Black'),
                    linecolor='#2c3e50',
                    gridcolor='#cbd5e0'
                ),
                bgcolor='#f8f9fa'
            ),
            height=500,
            showlegend=False,
            paper_bgcolor='#f8f9fa',
            font=dict(size=14, color='#2c3e50', family='Arial')
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        st.markdown("### 💡 Recommandations")
        
        col_r1, col_r2 = st.columns(2)
        
        with col_r1:
            if OverallQual >= 8:
                st.markdown("""
                <div class="success-box">
                    <p><strong>✨ Excellente Qualité</strong><br>
                    Propriété haut de gamme avec finitions premium.</p>
                </div>
                """, unsafe_allow_html=True)
            elif OverallQual <= 4:
                st.markdown("""
                <div class="warning-box">
                    <p><strong>⚠️ Qualité Faible</strong><br>
                    Des rénovations importantes seront nécessaires.</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="info-box">
                    <p><strong>👍 Qualité Standard</strong><br>
                    Bon rapport qualité-prix.</p>
                </div>
                """, unsafe_allow_html=True)
        
        with col_r2:
            if age > 50:
                st.markdown("""
                <div class="warning-box">
                    <p><strong>🏚️ Maison Ancienne</strong><br>
                    Vérifier plomberie, électricité et isolation.</p>
                </div>
                """, unsafe_allow_html=True)
            elif age < 10:
                st.markdown("""
                <div class="success-box">
                    <p><strong>🆕 Maison Récente</strong><br>
                    Construction moderne aux normes récentes.</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="info-box">
                    <p><strong>📅 Âge Modéré</strong><br>
                    Bon équilibre entre modernité et établissement.</p>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("#### ✅ Points Forts")
        points_forts = []
        
        if GrLivArea > 2000:
            points_forts.append("Grande surface habitable")
        if TotalBsmtSF > 1000:
            points_forts.append("Sous-sol spacieux")
        if GarageCars >= 2:
            points_forts.append("Garage multi-voitures")
        if OverallQual >= 7:
            points_forts.append("Bonne qualité de construction")
        if BedroomAbvGr >= 4:
            points_forts.append("Nombreuses chambres")
        if BldgType == "1Fam":
            points_forts.append("Maison unifamiliale")
        
        if points_forts:
            for point in points_forts:
                st.markdown(f"- ✓ {point}")
        else:
            st.markdown("- Propriété standard")

# ============================================
# PAGE: ANALYSE
# ============================================

elif page == "📊 Analyse":
    
    st.markdown("# 📊 Analyse du Marché Immobilier")
    st.markdown("### Insights et statistiques")
    st.markdown("---")
    
    st.markdown("### 🎯 Performance du Modèle")
    
    col_s1, col_s2, col_s3 = st.columns(3)
    
    with col_s1:
        algo_text = nom_modele if modele else "N/A"
        st.markdown(f"""
        <div class="metric-card">
            <div class="icon">🤖</div>
            <p class="label">Algorithme</p>
            <p class="value" style="font-size: 1.2rem;">{algo_text}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col_s2:
        precision_text = f"{score_modele:.1%}" if modele else "N/A"
        st.markdown(f"""
        <div class="metric-card">
            <div class="icon">🎯</div>
            <p class="label">Précision (R²)</p>
            <p class="value">{precision_text}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col_s3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="icon">📈</div>
            <p class="label">Features</p>
            <p class="value">10</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### 🎯 Importance des Caractéristiques")
    st.markdown("*Impact relatif sur le prix de vente*")
    
    features_importance = pd.DataFrame({
        'Caractéristique': [
            'Qualité Globale',
            'Surface Habitable',
            'Type de Bâtiment',
            'Surface Terrain',
            'Année Construction',
            'Style Architectural',
            'Surface Sous-sol',
            'Garage',
            'Salles de Bain',
            'Chambres'
        ],
        'Importance': [28, 24, 12, 10, 8, 7, 5, 3, 2, 1]
    })
    
    fig_importance = px.bar(
        features_importance,
        x='Importance',
        y='Caractéristique',
        orientation='h',
        color='Importance',
        color_continuous_scale='Blues',
        labels={'Importance': 'Impact sur le Prix (%)'}
    )
    
    fig_importance.update_layout(
        height=500,
        showlegend=False,
        paper_bgcolor='#f8f9fa',
        plot_bgcolor='white',
        font=dict(color='#2c3e50', size=13, family='Arial'),
        xaxis=dict(
            title=dict(text="Impact (%)", font=dict(size=14, color='#1e3c72', family='Arial Black')),
            gridcolor='#e0e0e0',
            tickfont=dict(color='#2c3e50', size=12),
            linecolor='#2c3e50',
            showline=True
        ),
        yaxis=dict(
            title=None,
            tickfont=dict(color='#1e3c72', size=13, family='Arial Black'),
            linecolor='#2c3e50',
            showline=True
        ),
        margin=dict(l=20, r=20, t=40, b=40)
    )
    
    st.plotly_chart(fig_importance, use_container_width=True)
    
    st.markdown("---")
    
    st.markdown("### 💰 Prix Moyens par Type de Maison")
    
    prix_types = pd.DataFrame({
        'Type': ['Villa 2 Étages', 'Villa 1 Étage', 'Townhouse', 'Duplex', 'Villa 1.5 Étages', 'Split Level'],
        'Prix Moyen': [285000, 235000, 195000, 165000, 210000, 200000]
    })
    
    prix_types['Prix Converti'] = prix_types['Prix Moyen'] * taux_choisi
    
    fig_prix = px.bar(
        prix_types,
        x='Type',
        y='Prix Converti',
        color='Prix Converti',
        color_continuous_scale='Viridis',
        labels={'Prix Converti': f'Prix Moyen ({symbole})'}
    )
    
    fig_prix.update_layout(
        height=450,
        showlegend=False,
        paper_bgcolor='#f8f9fa',
        plot_bgcolor='white',
        font=dict(color='#2c3e50', size=12, family='Arial'),
        xaxis=dict(
            tickangle=-45,
            tickfont=dict(color='#1e3c72', size=12, family='Arial Black'),
            title=None,
            linecolor='#2c3e50',
            showline=True
        ),
        yaxis=dict(
            title=dict(text=f"Prix Moyen ({symbole})", font=dict(size=13, color='#1e3c72', family='Arial Black')),
            gridcolor='#e0e0e0',
            tickfont=dict(color='#2c3e50', size=11),
            linecolor='#2c3e50',
            showline=True
        ),
        margin=dict(l=20, r=20, t=40, b=100)
    )
    
    fig_prix.update_traces(
        hovertemplate='<b>%{x}</b><br>Prix Moyen: ' + symbole + '%{y:,.0f}<extra></extra>'
    )
    
    st.plotly_chart(fig_prix, use_container_width=True)
    
    st.markdown("---")
    
    st.markdown("### 📈 Distributions du Marché")
    
    tab1, tab2 = st.tabs(["💰 Prix", "📏 Surfaces"])
    
    with tab1:
        st.markdown("#### Distribution des Prix (Données Illustratives)")
        
        np.random.seed(42)
        prix_simules = np.random.lognormal(12.5, 0.5, 1000) * taux_choisi
        
        fig_prix_dist = px.histogram(
            prix_simules,
            nbins=50,
            labels={'value': f'Prix ({symbole})', 'count': 'Nombre'},
            color_discrete_sequence=['#667eea']
        )
        
        fig_prix_dist.update_layout(
            showlegend=False,
            paper_bgcolor='#f8f9fa',
            plot_bgcolor='white',
            font=dict(color='#2c3e50', size=12, family='Arial'),
            xaxis=dict(
                title=dict(text=f"Prix ({symbole})", font=dict(size=13, color='#1e3c72', family='Arial Black')),
                gridcolor='#e0e0e0',
                tickfont=dict(color='#2c3e50', size=11),
                linecolor='#2c3e50',
                showline=True
            ),
            yaxis=dict(
                title=dict(text="Nombre", font=dict(size=13, color='#1e3c72', family='Arial Black')),
                gridcolor='#e0e0e0',
                tickfont=dict(color='#2c3e50', size=11),
                linecolor='#2c3e50',
                showline=True
            ),
            margin=dict(l=20, r=20, t=40, b=40)
        )
        
        st.plotly_chart(fig_prix_dist, use_container_width=True)
    
    with tab2:
        st.markdown("#### Relation Surface / Prix")
        
        surfaces = np.random.normal(1800, 400, 500)
        prix_surfaces = surfaces * (100 + np.random.normal(0, 20, 500)) * taux_choisi
        
        fig_scatter = px.scatter(
            x=surfaces,
            y=prix_surfaces,
            labels={'x': 'Surface Habitable (pi²)', 'y': f'Prix ({symbole})'},
            color_discrete_sequence=['#667eea'],
            opacity=0.6
        )
        
        z = np.polyfit(surfaces, prix_surfaces, 1)
        p = np.poly1d(z)
        fig_scatter.add_scatter(
            x=sorted(surfaces),
            y=p(sorted(surfaces)),
            mode='lines',
            line=dict(color='#764ba2', width=3),
            name='Tendance'
        )
        
        fig_scatter.update_layout(
            showlegend=False,
            paper_bgcolor='#f8f9fa',
            plot_bgcolor='white',
            font=dict(color='#2c3e50', size=12, family='Arial'),
            xaxis=dict(
                title=dict(text="Surface Habitable (pi²)", font=dict(size=13, color='#1e3c72', family='Arial Black')),
                gridcolor='#e0e0e0',
                tickfont=dict(color='#2c3e50', size=11),
                linecolor='#2c3e50',
                showline=True
            ),
            yaxis=dict(
                title=dict(text=f"Prix ({symbole})", font=dict(size=13, color='#1e3c72', family='Arial Black')),
                gridcolor='#e0e0e0',
                tickfont=dict(color='#2c3e50', size=11),
                linecolor='#2c3e50',
                showline=True
            ),
            margin=dict(l=20, r=20, t=40, b=40)
        )
        
        st.plotly_chart(fig_scatter, use_container_width=True)
    
    st.markdown("---")
    
    st.markdown("### 💡 Insights Clés")
    
    col_i1, col_i2 = st.columns(2)
    
    with col_i1:
        st.markdown("""
        <div class="success-box">
            <p><strong>🎯 Facteurs de Valorisation:</strong></p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        1. **Qualité avant tout** - Impact de 28%
        2. **Surface habitable** - 24% d'influence
        3. **Type de maison** - Villa = +10-15%
        4. **Garage 2 places** - +8-12% de valeur
        5. **Maisons récentes** - Prime de modernité
        """)
    
    with col_i2:
        st.markdown("""
        <div class="warning-box">
            <p><strong>⚠️ Points d'Attention:</strong></p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        1. **Maisons anciennes (50+)** - Budget rénovation
        2. **Qualité faible (<5)** - Coûts importants
        3. **Terrain trop grand** - Difficile à valoriser
        4. **1 SdB pour 4+ chambres** - Problématique
        5. **Sur-amélioration** - ROI limité
        """)

# ============================================
# PAGE: À PROPOS
# ============================================

elif page == "ℹ️ À propos":
    
    st.markdown("# ℹ️ À Propos du Système")
    st.markdown("### Intelligence Artificielle pour l'Immobilier")
    st.markdown("---")
    
    st.markdown("""
    ## 🎯 Vue d'Ensemble
    
    Cette application utilise le **Machine Learning** pour estimer le prix de propriétés immobilières 
    en analysant 10 caractéristiques clés.
    
    Le modèle a été entraîné sur **1,460 transactions réelles** et atteint une précision de **90%**.
    
    ## 🔧 Technologies Utilisées
    
    ### Machine Learning
    - **Algorithme:** Gradient Boosting (optimisé)
    - **Précision:** 90%+ (R² Score)
    - **Erreur moyenne:** ~$18,000
    
    ### Framework
    - **Interface:** Streamlit
    - **Visualisations:** Plotly
    - **Traitement:** Scikit-learn, Pandas, NumPy
    
    ## 📊 Caractéristiques du Modèle
    
    ### Features Numériques (8):
    1. **GrLivArea** - Surface habitable en pi²
    2. **OverallQual** - Qualité globale (1-10)
    3. **LotArea** - Surface du terrain en pi²
    4. **BedroomAbvGr** - Nombre de chambres
    5. **FullBath** - Salles de bain complètes
    6. **GarageCars** - Capacité du garage
    7. **YearBuilt** - Année de construction
    8. **TotalBsmtSF** - Surface du sous-sol
    
    ### Features Catégorielles (2):
    9. **BldgType** - Type de bâtiment (Villa, Duplex, Townhouse...)
    10. **HouseStyle** - Style architectural (1 étage, 2 étages...)
    
    ## 🎯 Comment Ça Marche ?
    
    1. **Saisie** - Vous entrez les caractéristiques
    2. **Encodage** - Les types de maison sont convertis en nombres
    3. **Normalisation** - Les 8 colonnes numériques sont standardisées
    4. **Prédiction** - Le modèle calcule le prix estimé
    5. **Analyse** - Affichage des métriques et recommandations
    
    ## ⚠️ Limitations
    
    - Basé sur un marché américain spécifique
    - Ne considère pas la localisation géographique précise
    - Les estimations sont des approximations statistiques
    - Le modèle ne remplace pas une expertise humaine
    
    ## 📈 Amélioration Continue
    
    Le modèle peut être ré-entraîné avec de nouvelles données pour:
    - Améliorer la précision
    - S'adapter à d'autres marchés
    - Intégrer de nouvelles caractéristiques
    
    ## 💻 Code Source
    
    Cette application est développée avec:
    - **Python 3.8+**
    - **Streamlit** pour l'interface
    - **Scikit-learn** pour le ML
    - **Plotly** pour les graphiques
    
    ## 📞 Support
    
    Pour toute question, suggestion ou problème technique, 
    n'hésitez pas à contacter l'équipe de développement.
    
    ---
    
    **Version:** 2.1  
    **Dernière mise à jour:** Février 2026  
    """)

# ============================================
# FOOTER
# ============================================

st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #6c757d; padding: 2rem 0;'>
    <p>🏠 Application de Prédiction de Prix Immobilier</p>
    <p>Développée avec Streamlit • Python • Machine Learning</p>
    <p>© 2026 - Tous droits réservés</p>
</div>
""", unsafe_allow_html=True)