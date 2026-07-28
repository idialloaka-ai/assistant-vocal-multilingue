/**
 * Client Service API Kasa pour l'interconnexion Frontend React <-> Backend FastAPI.
 */

const BASE_URLS = ['http://127.0.0.1:8000', 'http://localhost:8000'];
let activeBaseUrl = BASE_URLS[0];

export const apiService = {
  /**
   * Tente d'effectuer un fetch avec basculement automatique entre 127.0.0.1 et localhost.
   */
  async fetchWithFallback(endpoint, options = {}) {
    for (const baseUrl of [activeBaseUrl, ...BASE_URLS.filter(b => b !== activeBaseUrl)]) {
      try {
        const response = await fetch(`${baseUrl}${endpoint}`, options);
        if (response.ok || response.status < 500) {
          activeBaseUrl = baseUrl;
          return response;
        }
      } catch (err) {
        // Essayer le lien d'origine suivant
      }
    }
    throw new Error("Impossible de se connecter au serveur Backend FastAPI.");
  },

  /**
   * Vérifie le statut de santé du serveur backend API (/health).
   */
  async checkHealth() {
    for (const baseUrl of BASE_URLS) {
      try {
        const response = await fetch(`${baseUrl}/health`);
        if (response.ok) {
          activeBaseUrl = baseUrl;
          return await response.json();
        }
      } catch (error) {
        // Tester l'autre adresse
      }
    }
    return { status: 'offline' };
  },

  /**
   * Envoie un fichier audio pour l'identification automatique de langue (/api/v1/langid/predict).
   */
  async predictLanguage(fileOrBlob) {
    const formData = new FormData();
    let filename = fileOrBlob.name;
    if (!filename) {
      const type = fileOrBlob.type || '';
      if (type.includes('webm')) {
        filename = 'recorded_voice.webm';
      } else if (type.includes('mp4') || type.includes('m4a')) {
        filename = 'recorded_voice.m4a';
      } else if (type.includes('ogg')) {
        filename = 'recorded_voice.ogg';
      } else {
        filename = 'recorded_voice.wav';
      }
    }
    formData.append('file', fileOrBlob, filename);

    const response = await this.fetchWithFallback('/api/v1/langid/predict', {
      method: 'POST',
      body: formData,
    });

    return await response.json();
  },

  /**
   * Transcrit un enregistrement audio via l'API v1 multipart (/api/v1/audio/transcribe).
   */
  async transcribeAudio(fileOrBlob) {
    const formData = new FormData();
    let filename = fileOrBlob.name;
    if (!filename) {
      const type = fileOrBlob.type || '';
      if (type.includes('webm')) {
        filename = 'recorded_voice.webm';
      } else if (type.includes('mp4') || type.includes('m4a')) {
        filename = 'recorded_voice.m4a';
      } else if (type.includes('ogg')) {
        filename = 'recorded_voice.ogg';
      } else {
        filename = 'recorded_voice.wav';
      }
    }
    formData.append('file', fileOrBlob, filename);

    const response = await this.fetchWithFallback('/api/v1/audio/transcribe', {
      method: 'POST',
      body: formData,
    });

    return await response.json();
  },

  /**
   * Effectue une recherche vectorielle multilingue RAG / FAISS (/api/v1/search).
   */
  async searchMultilingual(query, topK = 5, languages = null) {
    const payload = { query, top_k: topK };
    if (languages && Array.isArray(languages) && languages.length > 0) {
      payload.languages = languages;
    }

    const response = await this.fetchWithFallback('/api/v1/search', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(payload),
    });

    return await response.json();
  },

  /**
   * Récupère les statistiques et métriques d'évaluation IA (/api/v1/analytics).
   */
  async getAnalytics() {
    const response = await this.fetchWithFallback('/api/v1/analytics');
    return await response.json();
  },
};
