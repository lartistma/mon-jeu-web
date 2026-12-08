import streamlit as st
import random
import pandas as pd

st.set_page_config(page_title="Zero to Scale — Startup Sim", page_icon="🚀", layout="wide")

st.markdown("""
<style>
    .block-container {padding-top: 1.5rem;}
    .stButton > button {border-radius: 8px; font-weight: 600;}
</style>
""", unsafe_allow_html=True)

st.title("🚀 ZERO TO SCALE")
st.caption("Simulateur moderne de startup Tech & IA • Objectif : atteindre 250 000 € de valorisation ou 150 000 € de trésorerie sans couler.")

# Initialisation de l'état de la partie
if "init" not in st.session_state:
    st.session_state.init = True
    st.session_state.semaine = 1
    st.session_state.cash = 45000.0
    st.session_state.reputation = 60      # 0 à 100
    st.session_state.moral = 75           # 0 à 100
    st.session_state.charge_tech = 25     # 0 à 100 (au-delà de 80 = risques de pannes)
    st.session_state.mrr = 2500.0         # Revenus récurrents mensuels estimés
    st.session_state.equipe = {"Dev IA": 1, "Growth": 0, "Ops": 0}
    st.session_state.historique_cash = [45000.0]
    st.session_state.journal = [
        "🟢 Semaine 1 : Tu lances ton produit SaaS/IA avec 45 000 € et 1 développeur IA."
    ]
    st.session_state.scenario_actuel = None

SCENARIOS = [
    {
        "titre": "⚡ Pic viral inattendu sur les réseaux",
        "desc": "Un créateur tech a testé ton outil en vidéo. Le trafic explose, mais ta base de données commence à chauffer.",
        "choix_a": {
            "label": "Scaler l'infra immédiatement (-4 500 €)",
            "cash": -4500, "rep": 12, "charge": -15, "mrr": 1200, "moral": 5,
            "log": "⚡ Infra renforcée : tu absorbes le trafic et convertis de nouveaux clients !"
        },
        "choix_b": {
            "label": "Laisser tourner tel quel et surveiller",
            "cash": 0, "rep": -10, "charge": 22, "mrr": 600, "moral": -8,
            "log": "⚠️ Quelques lenteurs signalées par les utilisateurs, mais tu économises du cash."
        }
    },
    {
        "titre": "🏢 Gros contrat entreprise sur la table",
        "desc": "Un client entreprise propose 6 000 €/mois de revenus récurrents, mais demande une intégration rapide et des garanties sécurité.",
        "choix_a": {
            "label": "Accepter et mobiliser l'équipe à fond",
            "cash": 2000, "rep": 8, "charge": 15, "mrr": 6000, "moral": -12,
            "log": "🤝 Contrat signé ! Le MRR grimpe fort, mais l'équipe a mis un gros coup de collier."
        },
        "choix_b": {
            "label": "Refuser poliment pour rester concentré sur le produit",
            "cash": 0, "rep": 2, "charge": -5, "mrr": 0, "moral": 6,
            "log": "🧭 Tu gardes le cap sur ta feuille de route sans surcharger l'équipe."
        }
    },
    {
        "titre": "🐞 Bug critique signalé un vendredi soir",
        "desc": "Un bug empêche l'export des données pour une partie des utilisateurs actifs.",
        "choix_a": {
            "label": "Déployer un correctif d'urgence + communication transparente",
            "cash": -1500, "rep": 6, "charge": 8, "mrr": 0, "moral": -6,
            "log": "🛠️ Bug corrigé rapidement et clients rassurés par ta transparence."
        },
        "choix_b": {
            "label": "Attendre lundi pour faire une mise à jour propre",
            "cash": 0, "rep": -16, "charge": 5, "mrr": -500, "moral": 4,
            "log": "📉 Des utilisateurs mécontents ont annulé leur abonnement pendant le week-end."
        }
    },
    {
        "titre": "🎯 Campagne d'acquisition ciblée",
        "desc": "Une régie propose un pack d'acquisition très ciblé sur tes meilleurs segments clients.",
        "choix_a": {
            "label": "Lancer la campagne (-6 000 €)",
            "cash": -6000, "rep": 5, "charge": 10, "mrr": 1800, "moral": 0,
            "log": "📣 Campagne lancée : nouveaux leads qualifiés et hausse du MRR."
        },
        "choix_b": {
            "label": "Miser sur le bouche-à-oreille et le contenu organique",
            "cash": -500, "rep": 4, "charge": 0, "mrr": 400, "moral": 3,
            "log": "🌱 Croissance organique régulière et maîtrisée."
        }
    }
]

def generer_scenario():
    return random.choice(SCENARIOS)

if st.session_state.scenario_actuel is None:
    st.session_state.scenario_actuel = generer_scenario()

# Calculs hebdomadaires (1 semaine = 1/4 du MRR - salaires - maintenance)
salaires_hebdo = (
    st.session_state.equipe["Dev IA"] * 1400 +
    st.session_state.equipe["Growth"] * 1100 +
    st.session_state.equipe["Ops"] * 1200
)
cout_infra_hebdo = 400 + st.session_state.charge_tech * 25
revenu_hebdo = st.session_state.mrr / 4.0
resultat_net_hebdo = revenu_hebdo - salaires_hebdo - cout_infra_hebdo
valorisation = round(st.session_state.cash + st.session_state.mrr * 24 + st.session_state.reputation * 500, 0)

# Bandeau indicateurs
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("🗓️ Semaine", f"S{st.session_state.semaine}")
c2.metric("💰 Trésorerie", f"{st.session_state.cash:,.0f} €", f"{resultat_net_hebdo:+,.0f} €/sem")
c3.metric("🔁 MRR", f"{st.session_state.mrr:,.0f} €/mois")
c4.metric("⭐ Réputation", f"{st.session_state.reputation}/100")
c5.metric("💎 Valorisation", f"{valorisation:,.0f} €")

# Conditions de fin
if st.session_state.cash <= 0:
    st.error("💥 Cessation de paiements : la trésorerie est tombée à 0 €. La startup s'arrête ici.")
    if st.button("🔄 Nouvelle startup"):
        for k in list(st.session_state.keys()):
            del st.session_state[k]
        st.rerun()
    st.stop()

if st.session_state.cash >= 150000 or valorisation >= 250000:
    st.balloons()
    st.success(f"🏆 Objectif atteint en {st.session_state.semaine} semaines ! Valorisation : {valorisation:,.0f} € | Cash : {st.session_state.cash:,.0f} €.")
    if st.button("🔄 Relancer une partie"):
        for k in list(st.session_state.keys()):
            del st.session_state[k]
        st.rerun()
    st.stop()

st.divider()

col_gauche, col_droite = st.columns([1.4, 1])

with col_gauche:
    sc = st.session_state.scenario_actuel
    st.subheader(sc["titre"])
    st.write(sc["desc"])

    b1, b2 = st.columns(2)
    with b1:
        if st.button(f"Option A : {sc['choix_a']['label']}", use_container_width=True, type="primary"):
            ch = sc["choix_a"]
            st.session_state.cash += ch["cash"]
            st.session_state.reputation = max(0, min(100, st.session_state.reputation + ch["rep"]))
            st.session_state.charge_tech = max(5, min(100, st.session_state.charge_tech + ch["charge"]))
            st.session_state.mrr = max(0.0, st.session_state.mrr + ch["mrr"])
            st.session_state.moral = max(0, min(100, st.session_state.moral + ch["moral"]))
            st.session_state.journal.insert(0, f"S{st.session_state.semaine} — {ch['log']}")
            st.session_state.semaine += 1
            st.session_state.cash += resultat_net_hebdo
            st.session_state.historique_cash.append(round(st.session_state.cash, 2))
            st.session_state.scenario_actuel = generer_scenario()
            st.rerun()

    with b2:
        if st.button(f"Option B : {sc['choix_b']['label']}", use_container_width=True):
            ch = sc["choix_b"]
            st.session_state.cash += ch["cash"]
            st.session_state.reputation = max(0, min(100, st.session_state.reputation + ch["rep"]))
            st.session_state.charge_tech = max(5, min(100, st.session_state.charge_tech + ch["charge"]))
            st.session_state.mrr = max(0.0, st.session_state.mrr + ch["mrr"])
            st.session_state.moral = max(0, min(100, st.session_state.moral + ch["moral"]))
            st.session_state.journal.insert(0, f"S{st.session_state.semaine} — {ch['log']}")
            st.session_state.semaine += 1
            st.session_state.cash += resultat_net_hebdo
            st.session_state.historique_cash.append(round(st.session_state.cash, 2))
            st.session_state.scenario_actuel = generer_scenario()
            st.rerun()

    st.divider()
    st.subheader("👥 Équipe & Opérations")
    e1, e2, e3 = st.columns(3)
    with e1:
        st.write(f"**Dev IA :** {st.session_state.equipe['Dev IA']} *(1 400 €/sem)*")
        if st.button("➕ Recruter Dev IA"):
            st.session_state.equipe["Dev IA"] += 1
            st.session_state.mrr += 900
            st.session_state.charge_tech = max(5, st.session_state.charge_tech - 6)
            st.session_state.journal.insert(0, f"S{st.session_state.semaine} — Nouveau Dev IA recruté (+900 € MRR potentiel).")
            st.rerun()
    with e2:
        st.write(f"**Growth :** {st.session_state.equipe['Growth']} *(1 100 €/sem)*")
        if st.button("➕ Recruter Growth"):
            st.session_state.equipe["Growth"] += 1
            st.session_state.mrr += 1100
            st.session_state.journal.insert(0, f"S{st.session_state.semaine} — Nouveau Growth recruté (+1 100 € MRR).")
            st.rerun()
    with e3:
        st.write(f"**Ops :** {st.session_state.equipe['Ops']} *(1 200 €/sem)*")
        if st.button("➕ Recruter Ops"):
            st.session_state.equipe["Ops"] += 1
            st.session_state.charge_tech = max(5, st.session_state.charge_tech - 15)
            st.session_state.journal.insert(0, f"S{st.session_state.semaine} — Ingénieur Ops recruté (-15% charge tech).")
            st.rerun()

with col_droite:
    st.subheader("📉 Évolution de la Trésorerie")
    st.line_chart(pd.DataFrame(st.session_state.historique_cash, columns=["Trésorerie (€)"]), height=220)

    st.progress(st.session_state.charge_tech / 100, text=f"Charge technique : {st.session_state.charge_tech}%")
    st.progress(st.session_state.moral / 100, text=f"Moral équipe : {st.session_state.moral}%")

    st.subheader("🗞️ Journal de bord")
    for item in st.session_state.journal[:6]:
        st.write(f"• {item}")
