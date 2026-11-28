const API_URL = "/api/play";

const elements = {
  status: document.querySelector("#api-status"),
  statusDot: document.querySelector(".status-dot"),
  playerScore: document.querySelector("#player-score"),
  computerScore: document.querySelector("#computer-score"),
  drawScore: document.querySelector("#draw-score"),
  roundNumber: document.querySelector("#round-number"),
  playerIcon: document.querySelector("#player-icon"),
  computerIcon: document.querySelector("#computer-icon"),
  playerChoice: document.querySelector("#player-choice"),
  computerChoice: document.querySelector("#computer-choice"),
  resultTag: document.querySelector("#result-tag"),
  resultTitle: document.querySelector("#result-title"),
  resultDescription: document.querySelector("#result-description"),
  resultMessage: document.querySelector(".result-message"),
  history: document.querySelector("#history-list"),
  historyCount: document.querySelector("#history-count"),
  toast: document.querySelector("#toast"),
  choiceButtons: [...document.querySelectorAll(".choice-card")],
};

const moveDetails = {
  snake: { label: "Snake", icon: "🐍" },
  water: { label: "Water", icon: "💧" },
  gun: { label: "Gun", icon: "✊" },
};

let scores = { player: 0, computer: 0, draws: 0 };
let round = 0;
let history = [];
let busy = false;

// Add local round counter to ensure proper incrementing
function incrementRound() {
  round++;
  elements.roundNumber.textContent = String(round + 1).padStart(2, "0");
}

function setApiStatus(online) {
  elements.status.textContent = online ? "Python API connected" : "Python API unavailable";
  elements.statusDot.classList.toggle("online", online);
  elements.statusDot.classList.toggle("offline", !online);
}

async function checkApi() {
  try {
    const response = await fetch(API_URL, { method: "GET" });
    if (!response.ok) throw new Error("API health check failed");
    setApiStatus(true);
  } catch {
    setApiStatus(false);
  }
}

function setBusy(value) {
  busy = value;
  elements.choiceButtons.forEach((button) => {
    button.disabled = value;
  });
}

function renderScores(nextScores) {
  scores = nextScores;
  elements.playerScore.textContent = scores.player;
  elements.computerScore.textContent = scores.computer;
  elements.drawScore.textContent = scores.draws;
  // Round is incremented in renderRound for non-draw results
  // Keep showing the current round (which is already incremented)
}

function renderHistory() {
  elements.historyCount.textContent = `${history.length} PLAYED`;
  if (!history.length) {
    elements.history.innerHTML = '<div class="empty-history">Your round history will appear here.</div>';
    return;
  }

  elements.history.innerHTML = history.map((item, index) => {
    const player = moveDetails[item.player_choice];
    const computer = moveDetails[item.computer_choice];
    const resultClass = item.result;
    const resultText = item.result === "win" ? "YOU WON" : item.result === "loss" ? "CPU WON" : "DRAW";
    return `<div class="history-item">
      <span class="history-round">#${String(history.length - index).padStart(2, "0")}</span>
      <span class="history-detail">${player.icon} <b>${player.label}</b> <span>vs</span> ${computer.icon} <b>${computer.label}</b></span>
      <span class="history-result ${resultClass}">${resultText}</span>
    </div>`;
  }).join("");
}

function renderRound(data) {
  const player = moveDetails[data.player_choice];
  const computer = moveDetails[data.computer_choice];
  elements.playerIcon.textContent = player.icon;
  elements.computerIcon.textContent = computer.icon;
  elements.playerChoice.textContent = player.label;
  elements.computerChoice.textContent = computer.label;
  elements.resultTag.textContent = data.result === "win" ? "VICTORY!" : data.result === "loss" ? "DEFEAT!" : "DRAW!";
  elements.resultTitle.textContent = data.message;
  elements.resultDescription.textContent = data.explanation;
  elements.resultMessage.className = `result-message ${data.result}`;
  
  // Increment round only after a complete match (not on draw)
  if (data.result !== "draw") {
    incrementRound();
  }
}

function showToast(message) {
  elements.toast.textContent = message;
  elements.toast.classList.add("show");
  window.setTimeout(() => elements.toast.classList.remove("show"), 2400);
}

async function play(choice) {
  if (busy) return;
  setBusy(true);
  try {
    const response = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ choice, scores }),
    });

    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Something went wrong.");

    scores = data.scores;
    renderScores(scores);
    renderRound(data);
    history.unshift(data);
    history = history.slice(0, 8);
    renderHistory();
    setApiStatus(true);
  } catch (error) {
    setApiStatus(false);
    showToast(error.message || "Could not reach the Python API.");
  } finally {
    setBusy(false);
  }
}

function resetGame() {
  round = 0;
  history = [];
  scores = { player: 0, computer: 0, draws: 0 };
  renderScores(scores);
  renderHistory();
  elements.roundNumber.textContent = "01";
  elements.playerIcon.textContent = "?";
  elements.computerIcon.textContent = "?";
  elements.playerChoice.textContent = "Waiting";
  elements.computerChoice.textContent = "Waiting";
  elements.resultTag.textContent = "🌿 READY IN THE JUNGLE 🌿";
  elements.resultTitle.textContent = "Make your choice...";
  elements.resultDescription.textContent = "Select an element to begin the jungle battle.";
  elements.resultMessage.className = "jungle-result-message";
}

elements.choiceButtons.forEach((button) => {
  button.addEventListener("click", () => play(button.dataset.choice));
});
document.querySelector("#reset-button").addEventListener("click", resetGame);

document.addEventListener("keydown", (event) => {
  const shortcuts = { s: "snake", w: "water", g: "gun" };
  const choice = shortcuts[event.key.toLowerCase()];
  if (choice && !busy && !["INPUT", "TEXTAREA"].includes(document.activeElement.tagName)) play(choice);
});

renderScores(scores);
renderHistory();
checkApi();
