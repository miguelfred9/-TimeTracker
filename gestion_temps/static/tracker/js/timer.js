let startTime, interval;

function updateTimer() {
  const now = Date.now();
  const elapsed = now - startTime;
  const seconds = Math.floor(elapsed / 1000);
  const h = String(Math.floor(seconds / 3600)).padStart(2, '0');
  const m = String(Math.floor((seconds % 3600) / 60)).padStart(2, '0');
  const s = String(seconds % 60).padStart(2, '0');
  document.getElementById("timer").textContent = `${h}:${m}:${s}`;
}

document.getElementById("startBtn").addEventListener("click", () => {
  startTime = Date.now();
  interval = setInterval(updateTimer, 1000);
});

document.getElementById("stopBtn").addEventListener("click", () => {
  clearInterval(interval);
  const elapsed = Math.floor((Date.now() - startTime) / 1000);  // en secondes
  const activiteId = document.getElementById("activite").value;

  fetch("/enregistrer_temps/", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "X-CSRFToken": csrftoken
    },
    body: JSON.stringify({
      activite_id: activiteId,
      duree: Math.floor(elapsed / 60)  // en minutes
    })
  }).then(response => {
    if (response.ok) {
      alert("⏱️ Temps enregistré !");
      location.reload();
    } else {
      
    }
  });
});

