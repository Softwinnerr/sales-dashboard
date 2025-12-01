// =============================================================================
// SALES DASHBOARD - Frontend Logic
// =============================================================================

const API_URL = 'http://localhost:3000';

// Éléments DOM
const dropZone = document.getElementById('drop-zone');
const fileInput = document.getElementById('file-input');
const selectBtn = document.getElementById('select-btn');
const uploadSection = document.getElementById('upload-section');
const loading = document.getElementById('loading');
const error = document.getElementById('error');
const errorMessage = document.getElementById('error-message');
const results = document.getElementById('results');
const resetBtn = document.getElementById('reset-btn');

// -----------------------------------------------------------------------------
// EVENT LISTENERS
// -----------------------------------------------------------------------------

// Clic sur le bouton ou la zone
selectBtn.addEventListener('click', () => fileInput.click());
dropZone.addEventListener('click', (e) => {
    if (e.target !== selectBtn) fileInput.click();
});

// Sélection de fichier
fileInput.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        uploadFile(e.target.files[0]);
    }
});

// Drag & Drop
dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('dragover');
});

dropZone.addEventListener('dragleave', () => {
    dropZone.classList.remove('dragover');
});

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('dragover');

    if (e.dataTransfer.files.length > 0) {
        uploadFile(e.dataTransfer.files[0]);
    }
});

// Reset
resetBtn.addEventListener('click', resetUI);

// -----------------------------------------------------------------------------
// FONCTIONS
// -----------------------------------------------------------------------------

async function uploadFile(file) {
    // Vérifier le type
    if (!file.name.endsWith('.csv')) {
        showError('Veuillez sélectionner un fichier CSV');
        return;
    }

    // Afficher loading
    uploadSection.classList.add('hidden');
    error.classList.add('hidden');
    results.classList.add('hidden');
    loading.classList.remove('hidden');

    try {
        const formData = new FormData();
        formData.append('file', file);

        const response = await fetch(`${API_URL}/api/upload`, {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.success) {
            displayResults(data.data);
        } else {
            showError(data.error || 'Erreur lors de l\'analyse');
        }
    } catch (err) {
        showError('Impossible de contacter le serveur. Vérifiez que le backend tourne.');
    }
}

function displayResults(data) {
    loading.classList.add('hidden');
    results.classList.remove('hidden');

    const stats = data.stats;

    // Stats principales
    document.getElementById('stat-total').textContent = formatMoney(stats.total_ventes);
    document.getElementById('stat-transactions').textContent = stats.nombre_transactions;
    document.getElementById('stat-produit').textContent = stats.meilleur_produit;

    // Croissance avec couleur
    const croissanceEl = document.getElementById('stat-croissance');
    const croissance = stats.croissance_pourcent;
    croissanceEl.textContent = (croissance >= 0 ? '+' : '') + croissance + '%';
    croissanceEl.className = `text-3xl font-bold ${croissance >= 0 ? 'text-green-600' : 'text-red-600'}`;

    // Détails
    document.getElementById('stat-moyenne').textContent = formatMoney(stats.moyenne_transaction);
    document.getElementById('stat-mensuelle').textContent = formatMoney(stats.moyenne_mensuelle);
    document.getElementById('stat-meilleur-mois').textContent = `${stats.meilleur_mois} (${formatMoney(stats.meilleur_mois_montant)})`;
    document.getElementById('stat-pire-mois').textContent = `${stats.pire_mois} (${formatMoney(stats.pire_mois_montant)})`;

    // Graphiques
    const timestamp = Date.now(); // Éviter le cache
    document.getElementById('chart-tendance').src = `${API_URL}/output/tendance.png?t=${timestamp}`;
    document.getElementById('chart-produits').src = `${API_URL}/output/produits.png?t=${timestamp}`;
    document.getElementById('chart-distribution').src = `${API_URL}/output/distribution.png?t=${timestamp}`;
}

function showError(message) {
    loading.classList.add('hidden');
    uploadSection.classList.remove('hidden');
    error.classList.remove('hidden');
    errorMessage.textContent = message;
}

function resetUI() {
    results.classList.add('hidden');
    error.classList.add('hidden');
    uploadSection.classList.remove('hidden');
    fileInput.value = '';
}

function formatMoney(amount) {
    return new Intl.NumberFormat('fr-CA', {
        style: 'currency',
        currency: 'CAD',
        minimumFractionDigits: 0,
        maximumFractionDigits: 0
    }).format(amount);
}
