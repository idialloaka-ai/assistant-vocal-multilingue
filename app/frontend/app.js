/* ============================================================
   AfriVoice AI — logique frontend (Vanilla JS)
   - Enregistrement micro via MediaRecorder
   - Import de fichier audio
   - Envoi au backend FastAPI /api/process
   ============================================================ */

const API_BASE = ""; // même origine que le serveur FastAPI

const LANG_LABELS = {
  wo_sn: "Wolof",
  yo_ng: "Yoruba",
  ha_ng: "Hausa",
  ff_sn: "Fulfulde",
  ln_cd: "Lingala",
  bm_ml: "Bambara",
  sw_ke: "Swahili",
  ig_ng: "Igbo",
  am_et: "Amharique",
};

// --- Références DOM ---
const recordBtn = document.getElementById("record-btn");
const analyzeBtn = document.getElementById("analyze-btn");
const fileInput = document.getElementById("file-input");
const audioPreview = document.getElementById("audio-preview");
const statusPill = document.getElementById("status-pill");
const recordHint = document.getElementById("record-hint");
const waveform = document.getElementById("waveform");
const langSelect = document.getElementById("lang-select");

const emptyState = document.getElementById("empty-state");
const resultContent = document.getElementById("result-content");
const loader = document.getElementById("loader");
const errorMsg = document.getElementById("error-msg");
const detectedLang = document.getElementById("detected-lang");
const transcriptionText = document.getElementById("transcription-text");
const translationText = document.getElementById("translation-text");
const contextBlock = document.getElementById("context-block");
const contextList = document.getElementById("context-list");

// --- État ---
let mediaRecorder = null;
let recordedChunks = [];
let audioBlob = null;
let isRecording = false;

/* ------------------------------------------------------------------ */
/* Enregistrement micro                                               */
/* ------------------------------------------------------------------ */
async function startRecording() {
  try {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    mediaRecorder = new MediaRecorder(stream);
    recordedChunks = [];

    mediaRecorder.addEventListener("dataavailable", (e) => {
      if (e.data.size > 0) recordedChunks.push(e.data);
    });

    mediaRecorder.addEventListener("stop", () => {
      audioBlob = new Blob(recordedChunks, { type: "audio/webm" });
      setPreview(audioBlob);
      stream.getTracks().forEach((t) => t.stop());
    });

    mediaRecorder.start();
    isRecording = true;
    setRecordingUI(true);
  } catch (err) {
    showError("Impossible d'accéder au micro : " + err.message);
  }
}

function stopRecording() {
  if (mediaRecorder && mediaRecorder.state !== "inactive") {
    mediaRecorder.stop();
  }
  isRecording = false;
  setRecordingUI(false);
}

recordBtn.addEventListener("click", () => {
  if (isRecording) stopRecording();
  else startRecording();
});

/* ------------------------------------------------------------------ */
/* Import de fichier                                                   */
/* ------------------------------------------------------------------ */
fileInput.addEventListener("change", (e) => {
  const file = e.target.files[0];
  if (!file) return;
  audioBlob = file;
  setPreview(file);
});

/* ------------------------------------------------------------------ */
/* Analyse : envoi au backend                                          */
/* ------------------------------------------------------------------ */
analyzeBtn.addEventListener("click", async () => {
  if (!audioBlob) return;
  hideError();
  showLoader(true);

  const formData = new FormData();
  const filename = audioBlob.name || "recording.webm";
  formData.append("file", audioBlob, filename);
  if (langSelect.value) formData.append("source_lang", langSelect.value);

  try {
    const res = await fetch(`${API_BASE}/api/process`, {
      method: "POST",
      body: formData,
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Erreur serveur");
    renderResult(data);
  } catch (err) {
    showError("Échec du traitement : " + err.message);
  } finally {
    showLoader(false);
  }
});

/* ------------------------------------------------------------------ */
/* Rendu des résultats                                                 */
/* ------------------------------------------------------------------ */
function renderResult(data) {
  emptyState.hidden = true;
  resultContent.hidden = false;

  transcriptionText.textContent = data.transcription || "—";
  translationText.textContent = data.translation_fr || "—";

  const code = data.detected_language;
  if (code) {
    detectedLang.textContent = LANG_LABELS[code] || code;
    detectedLang.hidden = false;
  }

  contextList.innerHTML = "";
  if (Array.isArray(data.context) && data.context.length > 0) {
    data.context.forEach((item) => {
      const li = document.createElement("li");
      const score = document.createElement("span");
      score.className = "score";
      score.textContent = ` (${(item.score * 100).toFixed(0)}%)`;
      li.textContent = item.text;
      li.appendChild(score);
      contextList.appendChild(li);
    });
    contextBlock.hidden = false;
  } else {
    contextBlock.hidden = true;
  }
}

/* ------------------------------------------------------------------ */
/* Helpers UI                                                          */
/* ------------------------------------------------------------------ */
function setPreview(blob) {
  const url = URL.createObjectURL(blob);
  audioPreview.src = url;
  audioPreview.hidden = false;
  analyzeBtn.disabled = false;
  recordHint.textContent = "Audio prêt à être analysé";
}

function setRecordingUI(recording) {
  recordBtn.classList.toggle("recording", recording);
  waveform.classList.toggle("active", recording);
  statusPill.classList.toggle("recording", recording);
  statusPill.classList.toggle("idle", !recording);
  statusPill.textContent = recording ? "Enregistrement…" : "Prêt";
  recordHint.textContent = recording ? "Appuyez pour arrêter" : "Appuyez pour parler";
}

function showLoader(show) {
  loader.hidden = !show;
  if (show) {
    emptyState.hidden = true;
    resultContent.hidden = true;
  }
}

function showError(msg) {
  errorMsg.textContent = msg;
  errorMsg.hidden = false;
}
function hideError() {
  errorMsg.hidden = true;
}

// Vérifie la disponibilité de l'API au chargement.
fetch(`${API_BASE}/api/health`)
  .then((r) => r.json())
  .then((d) => console.log("[v0] AfriVoice API en ligne :", d))
  .catch(() => console.warn("[v0] API AfriVoice non disponible (démarrez le backend FastAPI)."));
