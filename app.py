import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="DEADZONE — Skins & XP", page_icon="🔫", layout="wide")

st.markdown("""
<style>
    .block-container {padding-top: 0.8rem; padding-bottom: 0.5rem;}
</style>
""", unsafe_allow_html=True)

st.title("🔫 DEADZONE : Chasse aux Zombies")
st.caption("Déplace-toi avec **ZQSD** ou **Flèches** • Vise avec la **souris** • **Clic gauche** pour tirer • **R** pour recharger • Gagne de l'**XP** pour débloquer les **20 skins**")

game_html = """
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; user-select: none; }
  body {
    background: #0b0d12;
    color: #f3f4f6;
    font-family: system-ui, -apple-system, sans-serif;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: flex-start;
    min-height: 100vh;
    padding-top: 6px;
    overflow: hidden;
  }
  #hud {
    width: 940px;
    max-width: 98vw;
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: #151923;
    border: 1px solid #2a3142;
    border-radius: 10px 10px 0 0;
    padding: 10px 16px;
    font-weight: 700;
    font-size: 14px;
    gap: 10px;
    flex-wrap: wrap;
  }
  .stat span { color: #f87171; }
  .stat.ammo span { color: #fbbf24; }
  .stat.score span { color: #34d399; }
  .stat.wave span { color: #60a5fa; }
  .hud-actions {
    display: flex;
    align-items: center;
    gap: 8px;
  }
  select.diff-select {
    background: #1e293b;
    color: #f8fafc;
    border: 1px solid #475569;
    padding: 5px 8px;
    border-radius: 7px;
    font-size: 12px;
    font-weight: 700;
    cursor: pointer;
  }
  .xp-badge {
    background: #0f172a;
    border: 1px solid #3b82f6;
    padding: 5px 10px;
    border-radius: 7px;
    color: #93c5fd;
    font-size: 13px;
  }
  .skins-open-btn {
    background: linear-gradient(135deg, #3b82f6, #1d4ed8);
    color: #ffffff;
    border: none;
    padding: 6px 14px;
    border-radius: 7px;
    font-weight: 800;
    font-size: 13px;
    cursor: pointer;
    transition: transform 0.1s ease;
  }
  .skins-open-btn:hover { transform: scale(1.03); }

  #xpSubBar {
    width: 940px;
    max-width: 98vw;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 14px;
    background: #10141c;
    border-left: 1px solid #2a3142;
    border-right: 1px solid #2a3142;
    padding: 6px 16px;
    font-size: 12px;
    color: #cbd5e1;
    flex-wrap: wrap;
  }
  .xp-track {
    flex: 1;
    min-width: 180px;
    height: 8px;
    background: #1e293b;
    border-radius: 999px;
    overflow: hidden;
    border: 1px solid #334155;
  }
  .xp-fill {
    height: 100%;
    width: 0%;
    background: linear-gradient(90deg, #38bdf8, #a855f7);
    transition: width 0.2s ease;
  }
  #xpSubBar strong { color: #f8fafc; }

  #gameWrapper {
    position: relative;
    width: 940px;
    max-width: 98vw;
  }
  canvas {
    display: block;
    width: 100%;
    background: radial-gradient(circle at center, #1b202c 0%, #0e1117 100%);
    border: 2px solid #2a3142;
    border-radius: 0 0 10px 10px;
    cursor: crosshair;
  }

  #overlay {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    background: rgba(15, 18, 26, 0.95);
    border: 1px solid #3b445b;
    padding: 28px 36px;
    border-radius: 14px;
    text-align: center;
    display: none;
    z-index: 15;
  }
  #overlay h2 { font-size: 26px; margin-bottom: 10px; color: #f87171; }
  #overlay p { margin-bottom: 18px; color: #cbd5e1; }
  .restart-btn {
    background: #ef4444;
    color: white;
    border: none;
    padding: 11px 22px;
    font-size: 15px;
    font-weight: 700;
    border-radius: 8px;
    cursor: pointer;
  }

  #skinsModal {
    position: absolute;
    inset: 0;
    background: rgba(10, 13, 20, 0.97);
    border: 2px solid #334155;
    border-radius: 0 0 10px 10px;
    padding: 16px 20px;
    display: none;
    flex-direction: column;
    z-index: 25;
    overflow: hidden;
  }
  .modal-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid #263042;
    padding-bottom: 10px;
    margin-bottom: 10px;
    flex-wrap: wrap;
    gap: 8px;
  }
  .modal-title { font-size: 18px; font-weight: 800; color: #38bdf8; }
  .modal-controls { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
  .level-pill {
    background: #1e293b;
    border: 1px solid #475569;
    color: #f8fafc;
    padding: 5px 11px;
    border-radius: 6px;
    font-size: 12px;
    font-weight: 700;
  }
  .close-btn {
    background: #dc2626;
    border: 1px solid #ef4444;
    color: #f8fafc;
    padding: 5px 12px;
    border-radius: 6px;
    font-size: 12px;
    font-weight: 700;
    cursor: pointer;
  }

  .modal-tabs {
    display: flex;
    gap: 8px;
    margin-bottom: 10px;
  }
  .tab-btn {
    flex: 1;
    padding: 8px;
    background: #161b26;
    border: 1px solid #2d3748;
    color: #94a3b8;
    font-weight: 700;
    font-size: 13px;
    border-radius: 7px;
    cursor: pointer;
  }
  .tab-btn.active {
    background: #2563eb;
    border-color: #60a5fa;
    color: #ffffff;
  }

  .skins-grid {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 10px;
    overflow-y: auto;
    padding-right: 4px;
    flex: 1;
  }
  .item-card {
    background: #151a24;
    border: 1px solid #2b3447;
    border-radius: 9px;
    padding: 10px 8px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    text-align: center;
  }
  .item-card.locked {
    opacity: 0.68;
    border-style: dashed;
  }
  .item-card.equipped {
    border-color: #38bdf8;
    box-shadow: 0 0 0 1px #38bdf8 inset;
  }
  .preview-circle {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  .preview-gun {
    width: 44px;
    height: 14px;
    border-radius: 3px;
    margin: 11px 0 17px 0;
  }
  .item-name {
    font-size: 12px;
    font-weight: 700;
    color: #f1f5f9;
    margin-bottom: 2px;
  }
  .item-req {
    font-size: 10px;
    font-weight: 700;
    margin-bottom: 7px;
    color: #94a3b8;
  }
  .item-req.unlocked-text { color: #4ade80; }
  .item-req.locked-text { color: #fbbf24; }

  .action-btn {
    width: 100%;
    padding: 6px 4px;
    border: none;
    border-radius: 6px;
    font-size: 11px;
    font-weight: 800;
    cursor: pointer;
  }
  .action-btn.locked-btn {
    background: #1e293b;
    color: #94a3b8;
    cursor: not-allowed;
  }
  .action-btn.equip {
    background: #334155;
    color: #f8fafc;
  }
  .action-btn.equip:hover { background: #475569; }
  .action-btn.equipped {
    background: #0284c7;
    color: #fff;
    cursor: default;
  }

  #toast {
    position: absolute;
    bottom: 14px;
    right: 16px;
    background: #1e293b;
    border: 1px solid #38bdf8;
    color: #f8fafc;
    padding: 8px 14px;
    border-radius: 8px;
    font-size: 12px;
    font-weight: 700;
    display: none;
    z-index: 40;
  }
</style>
</head>
<body>

<div id="hud">
  <div class="stat">❤️ PV : <span id="hp">120</span></div>
  <div class="stat ammo">🔫 Chargeur : <span id="ammo">16 / 16</span> <small id="reloadingText"></small></div>
  <div class="stat wave">🌊 Vague : <span id="wave">1</span></div>
  <div class="stat score">💀 Kills : <span id="kills">0</span> | Score : <span id="score">0</span></div>
  <div class="hud-actions">
    <select class="diff-select" id="diffSelect" onchange="changeDifficulty()">
      <option value="easy" selected>🟢 Facile</option>
      <option value="normal">🟡 Normal</option>
      <option value="hard">🔴 Difficile</option>
    </select>
    <div class="xp-badge">⭐ Niv. <span id="hudLevel">1</span> (<span id="hudXp">0</span> XP)</div>
    <button class="skins-open-btn" onclick="openModal()">🎨 SKINS & XP (20)</button>
  </div>
</div>

<div id="xpSubBar">
  <div>🧍 Skin : <strong id="eqCharName">Recrue</strong> &nbsp;|&nbsp; 🔫 Arme : <strong id="eqGunName">Glock Standard</strong></div>
  <div class="xp-track"><div class="xp-fill" id="xpBarFill"></div></div>
  <div id="xpNextLabel">Prochain niveau : 100 XP</div>
</div>

<div id="gameWrapper">
  <canvas id="game" width="940" height="505"></canvas>

  <div id="overlay">
    <h2 id="endTitle">💀 TU AS ÉTÉ DÉVORÉ</h2>
    <p id="endStats"></p>
    <button class="restart-btn" onclick="resetGame()">🔄 Rejouer</button>
  </div>

  <div id="skinsModal">
    <div class="modal-header">
      <div class="modal-title">🎨 ARSENAL & PROGRESSION XP</div>
      <div class="modal-controls">
        <div class="level-pill" id="modalXpSummary">Niveau 1 • 0 XP total</div>
        <button class="close-btn" onclick="closeModal()">✖ Fermer</button>
      </div>
    </div>

    <div class="modal-tabs">
      <button class="tab-btn active" id="tabChars" onclick="switchTab('chars')">🧍 Skins Personnages (10)</button>
      <button class="tab-btn" id="tabGuns" onclick="switchTab('guns')">🔫 Skins Pistolets (10)</button>
    </div>

    <div class="skins-grid" id="skinsGrid"></div>
  </div>

  <div id="toast"></div>
</div>

<script>
const DIFFICULTIES = {
  easy: {
    maxHp: 120,
    magSize: 16,
    playerSpeed: 4.2,
    bulletDmg: 35,
    zombieSpeedMult: 0.68,
    zombieHpMult: 0.75,
    zombieDmgMult: 0.45,
    spawnCountBase: 5,
    spawnCountPerWave: 2,
    spawnDelayBase: 85,
    bruteChanceMax: 0.12,
    dropChance: 0.30,
    reloadFrames: 45
  },
  normal: {
    maxHp: 110,
    magSize: 14,
    playerSpeed: 3.9,
    bulletDmg: 30,
    zombieSpeedMult: 0.85,
    zombieHpMult: 0.9,
    zombieDmgMult: 0.75,
    spawnCountBase: 7,
    spawnCountPerWave: 3,
    spawnDelayBase: 65,
    bruteChanceMax: 0.20,
    dropChance: 0.22,
    reloadFrames: 55
  },
  hard: {
    maxHp: 100,
    magSize: 12,
    playerSpeed: 3.7,
    bulletDmg: 28,
    zombieSpeedMult: 1.0,
    zombieHpMult: 1.0,
    zombieDmgMult: 1.0,
    spawnCountBase: 8,
    spawnCountPerWave: 4,
    spawnDelayBase: 55,
    bruteChanceMax: 0.28,
    dropChance: 0.16,
    reloadFrames: 60
  }
};

let currentDiffKey = "easy";
function getDiff() {
  return DIFFICULTIES[currentDiffKey] || DIFFICULTIES.easy;
}

const CHARACTER_SKINS = [
  { id: "char_recrue",   name: "Recrue",      reqLevel: 1,  reqXp: 0,    body: "#38bdf8", trim: "#0284c7", visor: "#e0f2fe", ring: null },
  { id: "char_commando", name: "Commando",    reqLevel: 2,  reqXp: 100,  body: "#4d7c0f", trim: "#365314", visor: "#bef264", ring: null },
  { id: "char_swat",     name: "Agent SWAT",  reqLevel: 3,  reqXp: 250,  body: "#1e293b", trim: "#64748b", visor: "#38bdf8", ring: "#475569" },
  { id: "char_arctic",   name: "Arctique",    reqLevel: 4,  reqXp: 450,  body: "#e2e8f0", trim: "#94a3b8", visor: "#0ea5e9", ring: "#bae6fd" },
  { id: "char_bio",      name: "Biohazard",   reqLevel: 5,  reqXp: 700,  body: "#84cc16", trim: "#1a2e05", visor: "#fef08a", ring: "#65a30d" },
  { id: "char_neon",     name: "Cyber Néon",  reqLevel: 6,  reqXp: 1000, body: "#06b6d4", trim: "#ec4899", visor: "#fdf4ff", ring: "#ec4899" },
  { id: "char_inferno",  name: "Inferno",     reqLevel: 7,  reqXp: 1350, body: "#ea580c", trim: "#7f1d1d", visor: "#fde047", ring: "#ef4444" },
  { id: "char_phantom",  name: "Phantom",     reqLevel: 8,  reqXp: 1750, body: "#7e22ce", trim: "#e9d5ff", visor: "#f0abfc", ring: "#a855f7" },
  { id: "char_samurai",  name: "Samouraï X",  reqLevel: 9,  reqXp: 2200, body: "#dc2626", trim: "#fbbf24", visor: "#ffffff", ring: "#f59e0b" },
  { id: "char_gold",     name: "Gold Ops",    reqLevel: 10, reqXp: 2700, body: "#eab308", trim: "#fef08a", visor: "#ffffff", ring: "#facc15" }
];

const PISTOL_SKINS = [
  { id: "gun_std",     name: "Glock Standard", reqLevel: 1,  reqXp: 0,    gun: "#94a3b8", tip: "#cbd5e1", bullet: "#fde047", spark: "#fbbf24", laser: null },
  { id: "gun_chrome",  name: "Acier Chromé",   reqLevel: 2,  reqXp: 100,  gun: "#e2e8f0", tip: "#ffffff", bullet: "#f8fafc", spark: "#e2e8f0", laser: null },
  { id: "gun_tact",    name: "Tactique Laser", reqLevel: 3,  reqXp: 250,  gun: "#334155", tip: "#ef4444", bullet: "#fca5a5", spark: "#f87171", laser: "rgba(239,68,68,0.35)" },
  { id: "gun_toxic",   name: "Viper Toxic",    reqLevel: 4,  reqXp: 450,  gun: "#22c55e", tip: "#bbf7d0", bullet: "#4ade80", spark: "#86efac", laser: "rgba(74,222,128,0.3)" },
  { id: "gun_emerald", name: "Émeraude",       reqLevel: 5,  reqXp: 700,  gun: "#059669", tip: "#6ee7b7", bullet: "#34d399", spark: "#a7f3d0", laser: null },
  { id: "gun_plasma",  name: "Plasma Bleu",    reqLevel: 6,  reqXp: 1000, gun: "#0284c7", tip: "#38bdf8", bullet: "#22d3ee", spark: "#67e8f9", laser: "rgba(34,211,238,0.35)" },
  { id: "gun_magma",   name: "Magma Core",     reqLevel: 7,  reqXp: 1350, gun: "#c2410c", tip: "#fb923c", bullet: "#ff5722", spark: "#facc15", laser: null },
  { id: "gun_ruby",    name: "Royal Ruby",     reqLevel: 8,  reqXp: 1750, gun: "#be123c", tip: "#fda4af", bullet: "#fb7185", spark: "#fecdd3", laser: "rgba(251,113,133,0.35)" },
  { id: "gun_gold",    name: "Desert Gold",    reqLevel: 9,  reqXp: 2200, gun: "#eab308", tip: "#fef08a", bullet: "#fde047", spark: "#fef08a", laser: "rgba(250,204,21,0.35)" },
  { id: "gun_dragon",  name: "Dragon Noir",    reqLevel: 10, reqXp: 2700, gun: "#18181b", tip: "#a855f7", bullet: "#e879f9", spark: "#c084fc", laser: "rgba(192,132,252,0.45)" }
];

const LEVEL_THRESHOLDS = [0, 100, 250, 450, 700, 1000, 1350, 1750, 2200, 2700, 3300];

const STORAGE_KEY = "deadzone_xp_skins_v1";
let prog = JSON.parse(localStorage.getItem(STORAGE_KEY) || "null") || {
  xp: 0,
  equippedChar: "char_recrue",
  equippedGun: "gun_std"
};

let activeTab = "chars";
let modalOpen = false;

function saveProg() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(prog));
}

function getLevelFromXp(xp) {
  let lvl = 1;
  for (let i = 1; i < LEVEL_THRESHOLDS.length; i++) {
    if (xp >= LEVEL_THRESHOLDS[i]) lvl = i + 1;
    else break;
  }
  return lvl;
}

function isSkinUnlocked(item) {
  return prog.xp >= item.reqXp;
}

function getNewlyUnlockedNames(oldXp, newXp) {
  const names = [];
  [...CHARACTER_SKINS, ...PISTOL_SKINS].forEach(item => {
    if (oldXp < item.reqXp && newXp >= item.reqXp) {
      names.push(item.name);
    }
  });
  return names;
}

function gainXp(amount) {
  if (amount <= 0) return;
  const oldXp = prog.xp;
  const oldLvl = getLevelFromXp(oldXp);
  prog.xp += amount;
  const newLvl = getLevelFromXp(prog.xp);
  saveProg();

  const newlyUnlocked = getNewlyUnlockedNames(oldXp, prog.xp);
  if (newlyUnlocked.length > 0) {
    showToast(`🔓 Nouveau skin débloqué : ${newlyUnlocked.join(", ")} !`);
  } else if (newLvl > oldLvl) {
    showToast(`⭐ Niveau ${newLvl} atteint ! (+${amount} XP)`);
  }
  refreshXpUI();
}

function showToast(msg) {
  const t = document.getElementById("toast");
  t.textContent = msg;
  t.style.display = "block";
  clearTimeout(window._toastTimer);
  window._toastTimer = setTimeout(() => { t.style.display = "none"; }, 3000);
}

function getCharSkin() {
  return CHARACTER_SKINS.find(s => s.id === prog.equippedChar && isSkinUnlocked(s)) || CHARACTER_SKINS[0];
}

function getGunSkin() {
  return PISTOL_SKINS.find(s => s.id === prog.equippedGun && isSkinUnlocked(s)) || PISTOL_SKINS[0];
}

function refreshXpUI() {
  const lvl = getLevelFromXp(prog.xp);
  const curThreshold = LEVEL_THRESHOLDS[Math.min(lvl - 1, LEVEL_THRESHOLDS.length - 1)] || 0;
  const nextThreshold = LEVEL_THRESHOLDS[Math.min(lvl, LEVEL_THRESHOLDS.length - 1)] || (curThreshold + 600);
  const span = Math.max(1, nextThreshold - curThreshold);
  const pct = Math.max(0, Math.min(100, ((prog.xp - curThreshold) / span) * 100));

  document.getElementById("hudLevel").textContent = lvl;
  document.getElementById("hudXp").textContent = prog.xp;
  document.getElementById("xpBarFill").style.width = `${pct}%`;
  document.getElementById("xpNextLabel").textContent = `Prochain niveau : ${nextThreshold} XP`;
  document.getElementById("modalXpSummary").textContent = `Niveau ${lvl} • ${prog.xp} XP total`;
  document.getElementById("eqCharName").textContent = getCharSkin().name;
  document.getElementById("eqGunName").textContent = getGunSkin().name;

  if (modalOpen) renderSkinsGrid();
}

function changeDifficulty() {
  currentDiffKey = document.getElementById("diffSelect").value;
  resetGame();
  showToast(`🎯 Difficulté réglée sur : ${document.getElementById("diffSelect").selectedOptions[0].text}`);
}

function openModal() {
  modalOpen = true;
  mouse.down = false;
  document.getElementById("skinsModal").style.display = "flex";
  refreshXpUI();
}

function closeModal() {
  modalOpen = false;
  document.getElementById("skinsModal").style.display = "none";
}

function switchTab(tab) {
  activeTab = tab;
  document.getElementById("tabChars").classList.toggle("active", tab === "chars");
  document.getElementById("tabGuns").classList.toggle("active", tab === "guns");
  renderSkinsGrid();
}

function equipSkin(type, id) {
  const list = type === "chars" ? CHARACTER_SKINS : PISTOL_SKINS;
  const item = list.find(x => x.id === id);
  if (!item || !isSkinUnlocked(item)) return;

  if (type === "chars") prog.equippedChar = id;
  else prog.equippedGun = id;
  saveProg();
  refreshXpUI();
  showToast(`✅ ${item.name} équipé !`);
}

function renderSkinsGrid() {
  const grid = document.getElementById("skinsGrid");
  grid.innerHTML = "";
  const list = activeTab === "chars" ? CHARACTER_SKINS : PISTOL_SKINS;
  const equippedId = activeTab === "chars" ? prog.equippedChar : prog.equippedGun;

  list.forEach(item => {
    const unlocked = isSkinUnlocked(item);
    const equipped = equippedId === item.id;

    const card = document.createElement("div");
    card.className = "item-card" + (!unlocked ? " locked" : "") + (equipped ? " equipped" : "");

    let previewHtml = "";
    if (activeTab === "chars") {
      const ringStyle = item.ring ? `box-shadow: 0 0 0 3px ${item.ring};` : "";
      previewHtml = `<div class="preview-circle" style="background:${item.body}; border:3px solid ${item.trim}; ${ringStyle}">
        <div style="width:14px;height:6px;background:${item.visor};border-radius:3px;"></div>
      </div>`;
    } else {
      previewHtml = `<div class="preview-gun" style="background:linear-gradient(90deg, ${item.gun} 70%, ${item.tip} 70%); border:1px solid #475569;"></div>`;
    }

    const reqClass = unlocked ? "unlocked-text" : "locked-text";
    const reqText = item.reqXp === 0
      ? "Départ • Niv. 1"
      : (unlocked ? `✔ Débloqué (Niv. ${item.reqLevel})` : `🔒 Niv. ${item.reqLevel} • ${item.reqXp} XP`);

    let btnClass = "locked-btn";
    let btnLabel = `${item.reqXp} XP requis`;
    if (equipped) {
      btnClass = "equipped";
      btnLabel = "✔ Équipé";
    } else if (unlocked) {
      btnClass = "equip";
      btnLabel = "Équiper";
    }

    card.innerHTML = `
      ${previewHtml}
      <div class="item-name">${item.name}</div>
      <div class="item-req ${reqClass}">${reqText}</div>
      <button class="action-btn ${btnClass}">${btnLabel}</button>
    `;

    if (unlocked && !equipped) {
      card.querySelector("button").addEventListener("click", () => equipSkin(activeTab, item.id));
    }
    grid.appendChild(card);
  });
}

// --- MOTEUR DE JEU ---
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

const hpEl = document.getElementById("hp");
const ammoEl = document.getElementById("ammo");
const reloadEl = document.getElementById("reloadingText");
const waveEl = document.getElementById("wave");
const killsEl = document.getElementById("kills");
const scoreEl = document.getElementById("score");
const overlay = document.getElementById("overlay");

let keys = {};
let mouse = { x: canvas.width / 2, y: canvas.height / 2, down: false };
let player, bullets, zombies, particles, pickUps;
let score, kills, wave, zombiesToSpawn, spawnTimer, gameOver, lastShot, reloading, reloadTimer;

function resetGame() {
  const d = getDiff();
  player = {
    x: canvas.width / 2,
    y: canvas.height / 2,
    r: 16,
    speed: d.playerSpeed,
    hp: d.maxHp,
    maxHp: d.maxHp,
    ammo: d.magSize,
    magSize: d.magSize,
    angle: 0
  };
  bullets = [];
  zombies = [];
  particles = [];
  pickUps = [];
  score = 0;
  kills = 0;
  wave = 1;
  zombiesToSpawn = d.spawnCountBase;
  spawnTimer = 30;
  gameOver = false;
  lastShot = 0;
  reloading = false;
  reloadTimer = 0;
  overlay.style.display = "none";
  updateHud();
}

function startReload() {
  if (reloading || player.ammo === player.magSize) return;
  reloading = true;
  reloadTimer = getDiff().reloadFrames;
}

window.addEventListener("keydown", e => {
  keys[e.key.toLowerCase()] = true;
  if (e.key.toLowerCase() === "r" && !modalOpen) startReload();
  if (e.key === "Escape" && modalOpen) closeModal();
});
window.addEventListener("keyup", e => keys[e.key.toLowerCase()] = false);

canvas.addEventListener("mousemove", e => {
  const rect = canvas.getBoundingClientRect();
  mouse.x = (e.clientX - rect.left) * (canvas.width / rect.width);
  mouse.y = (e.clientY - rect.top) * (canvas.height / rect.height);
});
canvas.addEventListener("mousedown", e => { if (e.button === 0 && !modalOpen) mouse.down = true; });
window.addEventListener("mouseup", e => { if (e.button === 0) mouse.down = false; });

function spawnZombie() {
  const d = getDiff();
  const edge = Math.floor(Math.random() * 4);
  let x, y;
  if (edge === 0) { x = Math.random() * canvas.width; y = -20; }
  else if (edge === 1) { x = canvas.width + 20; y = Math.random() * canvas.height; }
  else if (edge === 2) { x = Math.random() * canvas.width; y = canvas.height + 20; }
  else { x = -20; y = Math.random() * canvas.height; }

  const isBrute = wave >= 2 && Math.random() < Math.min(d.bruteChanceMax, (wave - 1) * 0.03);
  const baseSpeed = (isBrute ? 0.85 : 1.25) + Math.min(0.9, wave * 0.08);
  const baseHp = isBrute ? (70 + wave * 12) : (24 + wave * 4);
  const baseDmg = isBrute ? 14 : 7;

  zombies.push({
    x, y,
    r: isBrute ? 22 : 15,
    speed: baseSpeed * d.zombieSpeedMult,
    hp: baseHp * d.zombieHpMult,
    dmg: baseDmg * d.zombieDmgMult,
    brute: isBrute,
    hitFlash: 0
  });
}

function shoot() {
  const now = Date.now();
  if (modalOpen || reloading || now - lastShot < 165) return;
  if (player.ammo <= 0) { startReload(); return; }

  const d = getDiff();
  const gunSkin = getGunSkin();
  lastShot = now;
  player.ammo--;

  const gunTipX = player.x + Math.cos(player.angle) * 26;
  const gunTipY = player.y + Math.sin(player.angle) * 26;

  bullets.push({
    x: gunTipX,
    y: gunTipY,
    vx: Math.cos(player.angle) * 13,
    vy: Math.sin(player.angle) * 13,
    dmg: d.bulletDmg,
    life: 75,
    color: gunSkin.bullet
  });

  for (let i = 0; i < 6; i++) {
    const spread = player.angle + (Math.random() - 0.5) * 0.7;
    const spd = 2 + Math.random() * 4;
    particles.push({
      x: gunTipX, y: gunTipY,
      vx: Math.cos(spread) * spd, vy: Math.sin(spread) * spd,
      life: 11, color: gunSkin.spark
    });
  }

  if (player.ammo === 0) startReload();
  updateHud();
}

function spawnParticles(x, y, color, count = 10) {
  for (let i = 0; i < count; i++) {
    const ang = Math.random() * Math.PI * 2;
    const spd = 1 + Math.random() * 3.5;
    particles.push({
      x, y,
      vx: Math.cos(ang) * spd,
      vy: Math.sin(ang) * spd,
      life: 22 + Math.random() * 12,
      color
    });
  }
}

function updateHud() {
  hpEl.textContent = Math.max(0, Math.ceil(player.hp));
  ammoEl.textContent = `${player.ammo} / ${player.magSize}`;
  reloadEl.textContent = reloading ? "(Rechargement...)" : "";
  waveEl.textContent = wave;
  killsEl.textContent = kills;
  scoreEl.textContent = score;
}

function update() {
  if (gameOver || modalOpen) return;
  const d = getDiff();

  let dx = 0, dy = 0;
  if (keys["z"] || keys["w"] || keys["arrowup"]) dy -= 1;
  if (keys["s"] || keys["arrowdown"]) dy += 1;
  if (keys["q"] || keys["a"] || keys["arrowleft"]) dx -= 1;
  if (keys["d"] || keys["arrowright"]) dx += 1;

  if (dx !== 0 || dy !== 0) {
    const len = Math.hypot(dx, dy);
    player.x += (dx / len) * player.speed;
    player.y += (dy / len) * player.speed;
    player.x = Math.max(player.r, Math.min(canvas.width - player.r, player.x));
    player.y = Math.max(player.r, Math.min(canvas.height - player.r, player.y));
  }

  player.angle = Math.atan2(mouse.y - player.y, mouse.x - player.x);

  if (reloading) {
    reloadTimer--;
    if (reloadTimer <= 0) {
      reloading = false;
      player.ammo = player.magSize;
      updateHud();
    }
  }

  if (mouse.down) shoot();

  if (zombiesToSpawn > 0) {
    spawnTimer--;
    if (spawnTimer <= 0) {
      spawnZombie();
      zombiesToSpawn--;
      spawnTimer = Math.max(32, d.spawnDelayBase - wave * 2);
    }
  } else if (zombies.length === 0) {
    const waveXpBonus = 100 * wave;
    wave++;
    zombiesToSpawn = d.spawnCountBase + wave * d.spawnCountPerWave;
    player.hp = Math.min(player.maxHp, player.hp + 30);
    player.ammo = player.magSize;
    gainXp(waveXpBonus);
    updateHud();
  }

  for (let i = bullets.length - 1; i >= 0; i--) {
    const b = bullets[i];
    b.x += b.vx;
    b.y += b.vy;
    b.life--;
    if (b.life <= 0 || b.x < 0 || b.x > canvas.width || b.y < 0 || b.y > canvas.height) {
      bullets.splice(i, 1);
    }
  }

  for (let i = zombies.length - 1; i >= 0; i--) {
    const z = zombies[i];
    const ang = Math.atan2(player.y - z.y, player.x - z.x);
    z.x += Math.cos(ang) * z.speed;
    z.y += Math.sin(ang) * z.speed;
    if (z.hitFlash > 0) z.hitFlash--;

    for (let j = bullets.length - 1; j >= 0; j--) {
      const b = bullets[j];
      if (Math.hypot(b.x - z.x, b.y - z.y) < z.r + 5) {
        z.hp -= b.dmg;
        z.hitFlash = 4;
        bullets.splice(j, 1);
        spawnParticles(b.x, b.y, "#ef4444", 5);
        break;
      }
    }

    if (z.hp <= 0) {
      spawnParticles(z.x, z.y, z.brute ? "#a855f7" : "#22c55e", 14);
      if (Math.random() < d.dropChance) {
        pickUps.push({ x: z.x, y: z.y, type: Math.random() < 0.65 ? "heal" : "ammo" });
      }
      kills++;
      score += z.brute ? 50 : 20;
      gainXp(z.brute ? 60 : 25);
      zombies.splice(i, 1);
      updateHud();
      continue;
    }

    if (Math.hypot(player.x - z.x, player.y - z.y) < player.r + z.r) {
      player.hp -= z.dmg * 0.12;
      spawnParticles(player.x, player.y, "#f87171", 4);
      updateHud();
      if (player.hp <= 0) {
        gameOver = true;
        document.getElementById("endTitle").textContent = "💀 LES ZOMBIES T'ONT EU";
        document.getElementById("endStats").textContent = `Vague : ${wave} • Kills : ${kills} • Score : ${score} • XP Total : ${prog.xp}`;
        overlay.style.display = "block";
      }
    }
  }

  for (let i = pickUps.length - 1; i >= 0; i--) {
    const p = pickUps[i];
    if (Math.hypot(player.x - p.x, player.y - p.y) < player.r + 16) {
      if (p.type === "heal") player.hp = Math.min(player.maxHp, player.hp + 30);
      else player.ammo = player.magSize;
      updateHud();
      pickUps.splice(i, 1);
    }
  }

  for (let i = particles.length - 1; i >= 0; i--) {
    const pt = particles[i];
    pt.x += pt.vx;
    pt.y += pt.vy;
    pt.life--;
    if (pt.life <= 0) particles.splice(i, 1);
  }
}

function draw() {
  const charSkin = getCharSkin();
  const gunSkin = getGunSkin();

  ctx.clearRect(0, 0, canvas.width, canvas.height);

  ctx.strokeStyle = "rgba(255,255,255,0.03)";
  for (let x = 0; x < canvas.width; x += 45) {
    ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, canvas.height); ctx.stroke();
  }
  for (let y = 0; y < canvas.height; y += 45) {
    ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(canvas.width, y); ctx.stroke();
  }

  for (const p of pickUps) {
    ctx.fillStyle = p.type === "heal" ? "#22c55e" : "#fbbf24";
    ctx.beginPath();
    ctx.arc(p.x, p.y, 10, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#000";
    ctx.font = "bold 12px sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(p.type === "heal" ? "+" : "B", p.x, p.y);
  }

  for (const z of zombies) {
    ctx.fillStyle = z.hitFlash > 0 ? "#ffffff" : (z.brute ? "#9333ea" : "#16a34a");
    ctx.beginPath();
    ctx.arc(z.x, z.y, z.r, 0, Math.PI * 2);
    ctx.fill();

    const ang = Math.atan2(player.y - z.y, player.x - z.x);
    ctx.fillStyle = "#ef4444";
    ctx.beginPath();
    ctx.arc(z.x + Math.cos(ang - 0.35) * (z.r * 0.55), z.y + Math.sin(ang - 0.35) * (z.r * 0.55), 3, 0, Math.PI * 2);
    ctx.arc(z.x + Math.cos(ang + 0.35) * (z.r * 0.55), z.y + Math.sin(ang + 0.35) * (z.r * 0.55), 3, 0, Math.PI * 2);
    ctx.fill();
  }

  ctx.save();
  ctx.translate(player.x, player.y);
  ctx.rotate(player.angle);

  if (gunSkin.laser) {
    ctx.strokeStyle = gunSkin.laser;
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.moveTo(26, 0);
    ctx.lineTo(260, 0);
    ctx.stroke();
  }

  if (charSkin.ring) {
    ctx.strokeStyle = charSkin.ring;
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.arc(0, 0, player.r + 4, 0, Math.PI * 2);
    ctx.stroke();
  }

  ctx.fillStyle = gunSkin.gun;
  ctx.fillRect(8, -3.5, 14, 7);
  ctx.fillStyle = gunSkin.tip;
  ctx.fillRect(22, -3.5, 6, 7);

  ctx.fillStyle = charSkin.body;
  ctx.beginPath();
  ctx.arc(0, 0, player.r, 0, Math.PI * 2);
  ctx.fill();

  ctx.strokeStyle = charSkin.trim;
  ctx.lineWidth = 2.5;
  ctx.stroke();

  ctx.fillStyle = charSkin.visor;
  ctx.fillRect(6, -6, 5, 12);

  ctx.restore();

  for (const b of bullets) {
    ctx.fillStyle = b.color || gunSkin.bullet;
    ctx.beginPath();
    ctx.arc(b.x, b.y, 4.5, 0, Math.PI * 2);
    ctx.fill();
  }

  for (const pt of particles) {
    ctx.fillStyle = pt.color;
    ctx.globalAlpha = Math.max(0, pt.life / 25);
    ctx.fillRect(pt.x - 2, pt.y - 2, 4, 4);
  }
  ctx.globalAlpha = 1;

  ctx.strokeStyle = gunSkin.bullet;
  ctx.lineWidth = 1.6;
  ctx.beginPath();
  ctx.arc(mouse.x, mouse.y, 10, 0, Math.PI * 2);
  ctx.moveTo(mouse.x - 14, mouse.y); ctx.lineTo(mouse.x + 14, mouse.y);
  ctx.moveTo(mouse.x, mouse.y - 14); ctx.lineTo(mouse.x, mouse.y + 14);
  ctx.stroke();
}

function loop() {
  update();
  draw();
  requestAnimationFrame(loop);
}

refreshXpUI();
resetGame();
loop();
</script>
</body>
</html>
"""

components.html(game_html, height=645)
