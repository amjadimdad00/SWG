const API_URL = "/api/play";

// DOM Elements
const elements = {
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
  resultMessage: document.querySelector("#result-message"),
  historyList: document.querySelector("#history-list"),
  historyCount: document.querySelector("#history-count"),
  toast: document.querySelector("#toast"),
  resetButton: document.querySelector("#reset-button"),
  apiStatus: document.querySelector("#api-status"),
  choiceButtons: document.querySelectorAll(".choice-card"),
};

// Move definitions
const moveDetails = {
  snake: { label: "Snake", icon: "🐍" },
  water: { label: "Water", icon: "💧" },
  gun: { label: "Gun", icon: "🔫" },
};

// Game state
let scores = { player: 0, computer: 0, draws: 0 };
let round = 0;
let history = [];
let busy = false;

// Set API status indicator
function setApiStatus(online) {
  elements.apiStatus.textContent = online ? "Backend: Online" : "Backend: Offline";
  elements.apiStatus.style.opacity = online ? "1" : "0.5";
}

// Check API health
async function checkApi() {
  try {
    const response = await fetch(API_URL, { method: "GET" });
    if (!response.ok) throw new Error("API check failed");
    setApiStatus(true);
  } catch {
    setApiStatus(false);
  }
}

// Set busy state
function setBusy(value) {
  busy = value;
  elements.choiceButtons.forEach((btn) => btn.disabled = value);
}

// Update score display
function renderScores(newScores) {
  scores = newScores;
  elements.playerScore.textContent = scores.player;
  elements.computerScore.textContent = scores.computer;
  elements.drawScore.textContent = scores.draws;
}

// Update round display
function renderRound(data) {
  const player = moveDetails[data.player_choice];
  const computer = moveDetails[data.computer_choice];

  elements.playerIcon.textContent = player.icon;
  elements.computerIcon.textContent = computer.icon;
  elements.playerChoice.textContent = player.label;
  elements.computerChoice.textContent = computer.label;
  
  elements.resultTag.textContent = data.result === "win" ? "VICTORY!" : 
                                   data.result === "loss" ? "DEFEAT!" : "DRAW!";
  
  elements.resultTitle.textContent = data.message;
  elements.resultDescription.textContent = data.explanation;
  
  // Update result message classes
  elements.resultMessage.className = "result-message " + data.result;
  
  round = data.round;
  elements.roundNumber.textContent = String(round + 1).padStart(2, "0");
}

// Update history
function renderHistory() {
  elements.historyCount.textContent = history.length;

  if (history.length === 0) {
    elements.historyList.innerHTML = '<div class="empty-history">Your battle history will appear here...</div>';
    return;
  }

  elements.historyList.innerHTML = history.map((item, index) => {
    const player = moveDetails[item.player_choice];
    const computer = moveDetails[item.computer_choice];
    const resultText = item.result === "win" ? "YOU WON" :
                       item.result === "loss" ? "CPU WON" : "DRAW";

    return `<div class="history-item">
      <span class="history-round">#${String(round - index).padStart(2, "0")}</span>
      <span class="history-detail">${player.icon} <b>${player.label}</b> <span>vs</span> ${computer.icon} <b>${computer.label}</b></span>
      <span class="history-result ${item.result}">${resultText}</span>
    </div>`;
  }).join("");
}

// Show toast notification
function showToast(message) {
  elements.toast.textContent = message;
  elements.toast.classList.add("show");
  setTimeout(() => elements.toast.classList.remove("show"), 2500);
}

// Play a round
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
    
    if (!response.ok) {
      throw new Error(data.error || "Something went wrong.");
    }

    if (!data.scores || !data.player_choice || !data.computer_choice || 
        !["win", "loss", "draw"].includes(data.result)) {
      throw new Error("Invalid server response.");
    }

    renderScores(data.scores);
    renderRound(data);
    
    // Add to history
    history.unshift(data);
    history = history.slice(0, 8);
    renderHistory();
    
    setApiStatus(true);
  } catch (error) {
    setApiStatus(false);
    showToast(error.message || "Could not reach the backend.");
  } finally {
    setBusy(false);
  }
}

// Reset game
function resetGame() {
  round = 0;
  history = [];
  
  renderScores({ player: 0, computer: 0, draws: 0 });
  renderHistory();
  
  elements.roundNumber.textContent = "01";
  elements.playerIcon.textContent = "❓";
  elements.computerIcon.textContent = "❓";
  elements.playerChoice.textContent = "Waiting";
  elements.computerChoice.textContent = "Waiting";
  
  elements.resultTag.textContent = "🌿 READY 🌿";
  elements.resultTitle.textContent = "Choose your element";
  elements.resultDescription.textContent = "Select Snake, Water, or Gun to begin";
  
  elements.resultMessage.className = "result-message";
}

// Event Listeners
elements.choiceButtons.forEach((button) => {
  button.addEventListener("click", () => {
    play(button.dataset.choice);
  });
});

elements.resetButton.addEventListener("click", resetGame);

// Keyboard shortcuts
document.addEventListener("keydown", (event) => {
  const shortcuts = { s: "snake", w: "water", g: "gun" };
  const choice = shortcuts[event.key.toLowerCase()];
  
  if (choice && !busy && !["INPUT", "TEXTAREA"].includes(document.activeElement.tagName)) {
    const button = elements.choiceButtons.find(btn => btn.dataset.choice === choice);
    button?.click();
  }
});

// Initialize
renderScores(scores);
renderHistory();
checkApi();
