import streamlit as st
import random

st.title("⚔️ Le Donjon de Python")

# 1. Initialisation des variables du jeu (sauvegardées en mémoire)
if "pv_joueur" not in st.session_state:
    st.session_state.pv_joueur = 100
    st.session_state.pv_monstre = 100
    st.session_state.log = "Un Gobelin sauvage apparaît !"

# 2. Affichage des barres de vie
col1, col2 = st.columns(2)
col1.metric("Tes PV ❤️", f"{st.session_state.pv_joueur} / 100")
col2.metric("PV du Monstre 👹", f"{st.session_state.pv_monstre} / 100")

st.info(st.session_state.log)

# 3. Logique des boutons d'action
if st.session_state.pv_joueur > 0 and st.session_state.pv_monstre > 0:
    if st.button("🗡️ Attaquer"):
        degats_joueur = random.randint(15, 30)
        degats_monstre = random.randint(10, 25)
        
        st.session_state.pv_monstre = max(0, st.session_state.pv_monstre - degats_joueur)
        
        if st.session_state.pv_monstre > 0:
            st.session_state.pv_joueur = max(0, st.session_state.pv_joueur - degats_monstre)
            st.session_state.log = f"Tu infliges {degats_joueur} dégâts ! Le monstre riposte et t'enlève {degats_monstre} PV."
        else:
            st.session_state.log = f"Coup fatal de {degats_joueur} dégâts ! Tu as vaincu le monstre !"
        st.rerun()

    if st.button("🧪 Boire une potion (+25 PV)"):
        soin = 25
        degats_monstre = random.randint(10, 20)
        st.session_state.pv_joueur = min(100, st.session_state.pv_joueur + soin) - degats_monstre
        st.session_state.log = f"Tu récupères {soin} PV, mais le monstre en profite pour t'attaquer (-{degats_monstre} PV)."
        st.rerun()

# 4. Fin de partie et bouton Rejouer
else:
    if st.session_state.pv_monstre == 0:
        st.success("🎉 Victoire !")
    else:
        st.error("💀 Tu as perdu...")
        
    if st.button("🔄 Rejouer"):
        del st.session_state.pv_joueur
        st.rerun()
