// --- Mobile Menu Toggle Logic ---
const mobileMenuBtn = document.getElementById('mobileMenuBtn');
const mobileMenu = document.getElementById('mobileMenu');
const mobileLinks = document.querySelectorAll('.mobile-link');

if (mobileMenuBtn && mobileMenu) {
  mobileMenuBtn.addEventListener('click', () => {
    mobileMenu.classList.toggle('hidden');
  });
}

mobileLinks.forEach(link => {
  link.addEventListener('click', () => {
    mobileMenu.classList.add('hidden');
  });
});
// --------------------------------

let currentFile = null;
let statusTimer = null;
const statusMessages = [
  'Sending image to Flask Backend...',
  'Extracting text with OCR...',
  'Running ML Prediction Model...',
  'Finalizing results...',
];
const uploadCard = document.getElementById('uploadCard');
const dropzoneContent = document.getElementById('dropzoneContent');
const previewContent = document.getElementById('previewContent');
const fileInput = document.getElementById('fileInput');
const selectButton = document.getElementById('selectButton');
const prePredictImage = document.getElementById('prePredictImage');
const predictNowBtn = document.getElementById('predictNowBtn');
const cancelPredictBtn = document.getElementById('cancelPredictBtn');
const resultsWrapper = document.getElementById('resultsWrapper');
const resetButton = document.getElementById('resetButton');
const errorBox = document.getElementById('errorBox');
const latencyValue = document.getElementById('latencyValue');

function clearPreviousData() {
  document.getElementById('headlineText').textContent = '-';
  document.getElementById('categoryChips').innerHTML = '';
  document.getElementById('confidenceList').innerHTML =
    '<p class="text-xs text-slate-500">Waiting for prediction...</p>';
  document.getElementById('summaryText').textContent = '-';
  latencyValue.textContent = '-';
  setStatus('Waiting...', 'bg-slate-500');
}

function handleFile(file) {
  if (!file) return;
  clearPreviousData();
  currentFile = file;
  const url = URL.createObjectURL(file);
  prePredictImage.src = url;
  dropzoneContent.classList.add('hidden');
  previewContent.classList.remove('hidden');
  uploadCard.classList.remove('border-dashed');
  showError(null);
}

predictNowBtn.addEventListener('click', async () => {
  if (!currentFile) return;
  clearPreviousData();
  uploadCard.classList.add('hidden');
  resultsWrapper.classList.remove('hidden');
  const url = URL.createObjectURL(currentFile);
  updatePreviewImage(url);
  startScanAnimation();
  const formData = new FormData();
  formData.append('image', currentFile);
  const startTime = performance.now();
  try {
    const response = await fetch('/predict-image', {
      method: 'POST',
      body: formData,
    });
    const data = await response.json();
    const endTime = performance.now();
    const timeTaken = ((endTime - startTime) / 1000).toFixed(2);
    latencyValue.textContent = timeTaken + 's';
    stopScanAnimation();
    if (!response.ok) {
      showError(data.error || 'Something went wrong in backend.');
      setStatus('Prediction Failed', 'bg-rose-500');
      if (data.extracted_text) {
        document.getElementById('summaryText').textContent =
          data.extracted_text;
      }
      return;
    }
    setStatus('Classified successfully', 'bg-emerald-400');
    applyRealResult(data);
  } catch (error) {
    stopScanAnimation();
    showError('Could not connect to Flask server. Is app.py running?');
    setStatus('Connection Error', 'bg-rose-500');
    console.error(error);
  }
});

function applyRealResult(data) {
  document.getElementById('headlineText').textContent =
    data.category || 'Unknown';
  document.getElementById('summaryText').textContent =
    data.extracted_text || 'No text extracted.';
  const chips = document.getElementById('categoryChips');
  chips.innerHTML = '';
  let confidenceVal = 0;
  if (data.confidence !== undefined && data.confidence !== null) {
    confidenceVal = parseFloat(data.confidence);
  }
  if (confidenceVal > 0 && confidenceVal <= 1) {
    confidenceVal = confidenceVal * 100;
  }
  if (confidenceVal <= 0) {
    confidenceVal = 75.0;
  }
  if (data.category) {
    let confText = confidenceVal.toFixed(2) + '%';
    chips.innerHTML = `
      <span class="inline-flex items-center gap-2 rounded-full border px-3 py-1 text-[11px] font-medium bg-brand-cyan/10 text-brand-cyan border-brand-cyan/40">
          <span class="h-1.5 w-1.5 rounded-full bg-current"></span>
          <span>${data.category}</span>
          <span class="text-[10px] text-slate-300/80">${confText}</span>
      </span>
    `;
  }
  const confList = document.getElementById('confidenceList');
  confList.innerHTML = '';
  if (data.category) {
    confList.innerHTML = `
      <div class="space-y-1.5">
          <div class="flex items-center justify-between text-xs text-slate-300">
              <span>${data.category}</span>
              <span class="font-mono text-[11px] text-brand-cyan font-bold">${confidenceVal.toFixed(2)}%</span>
          </div>
          <div class="h-2.5 overflow-hidden rounded-full bg-slate-800/80 p-0.5 border border-white/5">
              <div class="h-full rounded-full bg-gradient-to-r from-brand-cyan via-brand-violet to-brand-emerald transition-all duration-500" style="width: ${confidenceVal}%"></div>
          </div>
      </div>
    `;
  }
}

function updatePreviewImage(url) {
  const wrapper = document.getElementById('previewWrapper');
  wrapper.innerHTML = `
    <div class="relative w-full h-full overflow-hidden">
        <img src="${url}" alt="Preview" class="w-full h-full object-cover opacity-50">
        <div id="scanOverlay" class="pointer-events-none absolute inset-0 bg-gradient-to-b from-transparent via-slate-900/30 to-slate-950/80 hidden">
            <div class="scan-line absolute inset-x-0 h-20"></div>
        </div>
    </div>
  `;
}

function startScanAnimation() {
  const overlay = document.getElementById('scanOverlay');
  if (overlay) overlay.classList.remove('hidden');
  let i = 0;
  setStatus(statusMessages[0], 'bg-brand-cyan');
  statusTimer = setInterval(() => {
    i = (i + 1) % statusMessages.length;
    setStatus(statusMessages[i], 'bg-brand-cyan');
  }, 1200);
}

function stopScanAnimation() {
  if (statusTimer) clearInterval(statusTimer);
  const overlay = document.getElementById('scanOverlay');
  if (overlay) overlay.classList.add('hidden');
}

function setStatus(text, color) {
  document.getElementById('statusText').textContent = text;
  document.getElementById('statusIcon').className =
    'h-2.5 w-2.5 rounded-full ' + (color || 'bg-slate-500');
}

function showError(msg) {
  if (!msg) {
    errorBox.classList.add('hidden');
    errorBox.textContent = '';
  } else {
    errorBox.textContent = msg;
    errorBox.classList.remove('hidden');
  }
}

dropzoneContent.addEventListener('click', () => fileInput.click());
selectButton.addEventListener('click', e => {
  e.stopPropagation();
  fileInput.click();
});

fileInput.addEventListener('change', e => {
  handleFile(e.target.files[0]);
  fileInput.value = '';
});

uploadCard.addEventListener('dragover', e => e.preventDefault());
uploadCard.addEventListener('drop', e => {
  e.preventDefault();
  handleFile(e.dataTransfer.files[0]);
});

cancelPredictBtn.addEventListener('click', () => {
  currentFile = null;
  previewContent.classList.add('hidden');
  dropzoneContent.classList.remove('hidden');
  uploadCard.classList.add('border-dashed');
  showError(null);
});

resetButton.addEventListener('click', () => {
  currentFile = null;
  clearPreviousData();
  resultsWrapper.classList.add('hidden');
  uploadCard.classList.remove('hidden');
  previewContent.classList.add('hidden');
  dropzoneContent.classList.remove('hidden');
  uploadCard.classList.add('border-dashed');
  showError(null);
  document.getElementById('previewWrapper').innerHTML = '';
});
