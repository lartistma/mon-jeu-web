import streamlit as st
import random
import pandas as pd

st.set_page_config(page_title="Trading Desk Pro", page_icon="📈", layout="wide")

st.title("📈 Trading Desk Pro : Le Défi des 30 Jours")
st.caption("Objectif : Faire passer ton capital de 10 000 € à 100 000 € en 30 jours de bourse sans faire faillite.")

# 1. Initialisation de la partie
if "jour" not in st.session_state:
    st.session_state.jour = 1
    st.session_state.cash = 10000.0
    st.session_state.actifs = {
        "TechCorp (Action)": {"prix": 150.0, "qte": 0, "volatilite": 0.08, "historique": [150.0]},
        "Or Physique (Once)": {"prix": 2100.0, "qte": 0, "volatilite": 0.03, "historique": [2100.0]},
        "BitCoinX (Crypto)": {"prix": 45000.0, "qte": 0, "volatilite": 0.18, "historique": [45000.0]},
        "Pétrole Brent (Baril)": {"prix": 80.0, "qte": 0, "volatilite": 0.06, "historique": [80.0]},
    }
    st.session_state.news = "🟢 Ouverture des marchés. Les analystes sont prudents."
    st.session_state.historique_net = [10000.0]

# Calcul de la valeur totale du portefeuille
valeur_positions = sum(info["prix"] * info["qte"] for info in st.session_state.actifs.values())
capital_total = st.session_state.cash + valeur_positions

# 2. Tableau de bord principal
col1, col2, col3, col4 = st.columns(4)
col1.metric("📅 Jour", f"{st.session_state.jour} / 30")
col2.metric("💵 Cash disponible", f"{st.session_state.cash:,.2f} €")
col3.metric("📊 Valeur Investie", f"{valeur_positions:,.2f} €")
delta_pct = ((capital_total - 10000) / 10000) * 100
col4.metric("💼 Capital Total", f"{capital_total:,.2f} €", f"{delta_pct:+.1f} %")

st.warning(f"**FLASH INFO MARCHÉ :** {st.session_state.news}")

# 3. Fin de partie (Victoire / Défaite / Fin des 30 jours)
if capital_total >= 100000:
    st.balloons()
    st.success(f"🏆 INCROYABLE ! Tu as atteint {capital_total:,.2f} € en {st.session_state.jour} jours !")
    if st.button("🔄 Recommencer une carrière"):
        for k in list(st.session_state.keys()):
            del st.session_state[k]
        st.rerun()
    st.stop()

if st.session_state.jour > 30:
    if capital_total > 10000:
        st.info(f"🔔 Fin des 30 jours ! Tu termines avec **{capital_total:,.2f} €** (Profit : {capital_total - 10000:+,.2f} €), mais sous l'objectif des 100 000 €.")
    else:
        st.error(f"📉 Fin des 30 jours. Tu as perdu de l'argent : **{capital_total:,.2f} €**.")
    if st.button("🔄 Rejouer"):
        for k in list(st.session_state.keys()):
            del st.session_state[k]
        st.rerun()
    st.stop()

st.divider()

# 4. Salle des marchés (Achat / Vente + Graphiques)
gauche, droite = st.columns([1.3, 1])

with gauche:
    st.subheader("🏛️ Carnet d'Ordres (Frais : 0.5%)")
    actif_choisi = st.selectbox("Sélectionne un actif :", list(st.session_state.actifs.keys()))
    data = st.session_state.actifs[actif_choisi]
    
    st.write(f"**Prix actuel :** `{data['prix']:,.2f} €` | **En portefeuille :** `{data['qte']:.4f}` unités")
    
    c_achat, c_vente = st.columns(2)
    with c_achat:
        montant_achat = st.number_input("Montant à investir (€)", min_value=0.0, max_value=float(st.session_state.cash), value=min(1000.0, float(st.session_state.cash)), step=500.0)
        if st.button("🟢 Acheter", use_container_width=True):
            if montant_achat > 0 and montant_achat <= st.session_state.cash:
                frais = montant_achat * 0.005
                net_investi = montant_achat - frais
                data["qte"] += net_investi / data["prix"]
                st.session_state.cash -= montant_achat
                st.rerun()

    with c_vente:
        valeur_max_vente = data["qte"] * data["prix"]
        if st.button(f"🔴 Tout vendre ({valeur_max_vente:,.2f} €)", use_container_width=True, disabled=(data["qte"] == 0)):
            frais = valeur_max_vente * 0.005
            st.session_state.cash += (valeur_max_vente - frais)
            data["qte"] = 0
            st.rerun()

with droite:
    st.subheader(f"📈 Cours : {actif_choisi}")
    df_cours = pd.DataFrame(data["historique"], columns=["Prix (€)"])
    st.line_chart(df_cours, height=230)

st.divider()

# 5. Passer au jour suivant (Simulation économique réaliste)
if st.button("⏭️ Clôturer la journée et passer au Jour suivant", type="primary", use_container_width=True):
    st.session_state.jour += 1
    
    # Événements aléatoires réalistes
    evenements = [
        ("📈 La Banque Centrale baisse ses taux directeurs ! La Tech et la Crypto explosent.", {"TechCorp (Action)": 0.14, "BitCoinX (Crypto)": 0.22}),
        ("🛢️ Tensions géopolitiques au Moyen-Orient : le pétrole et l'or flambent, les actions chutent.", {"Pétrole Brent (Baril)": 0.18, "Or Physique (Once)": 0.07, "TechCorp (Action)": -0.09}),
        ("💥 Piratage majeur d'une plateforme crypto : panique sur le marché numérique !", {"BitCoinX (Crypto)": -0.28, "Or Physique (Once)": 0.04}),
        ("🚀 Résultats records pour TechCorp grâce à l'IA !", {"TechCorp (Action)": 0.20}),
        ("⚖️ Inflation plus forte que prévu : les marchés reculent légèrement.", {"TechCorp (Action)": -0.05, "BitCoinX (Crypto)": -0.07, "Or Physique (Once)": 0.03}),
        ("🌤️ Séance calme sans annonce majeure, mouvements techniques normaux.", {})
    ]
    
    texte_news, impacts = random.choice(evenements)
    st.session_state.news = texte_news
    
    for nom, info in st.session_state.actifs.items():
        variation_normale = random.uniform(-info["volatilite"], info["volatilite"])
        impact_news = impacts.get(nom, 0.0)
        nouveau_prix = max(1.0, info["prix"] * (1 + variation_normale + impact_news))
        info["prix"] = round(nouveau_prix, 2)
        info["historique"].append(info["prix"])
        
    nouvelle_val = st.session_state.cash + sum(i["prix"] * i["qte"] for i in st.session_state.actifs.values())
    st.session_state.historique_net.append(nouvelle_val)
    st.rerun()

# Courbe de performance globale
with st.expander("📉 Voir l'évolution de ton capital total"):
    st.area_chart(pd.DataFrame(st.session_state.historique_net, columns=["Capital Total (€)"]))
