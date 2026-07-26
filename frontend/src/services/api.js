/**
 * Client Service API Kasa pour l'interconnexion Frontend React <-> Backend FastAPI.
 */

const API_BASE_URL = 'http://localhost:8000';

export const apiService = {
  /**
   * Vérifie le statut de santé du serveur backend API (/health).
   */
  async checkHealth() {
    try {
      const response = await fetch(`${API_BASE_URL}/health`);
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      return await response.json();
    } catch (error) {
      console.warn('API Backend non joignable :', error);
      return { status: 'offline' };
    }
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

    const response = await fetch(`${API_BASE_URL}/api/v1/langid/predict`, {
      method: 'POST',
      body: formData,
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || `Erreur d'identification de langue (${response.status})`);
    }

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

    const response = await fetch(`${API_BASE_URL}/api/v1/audio/transcribe`, {
      method: 'POST',
      body: formData,
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || `Erreur de transcription (${response.status})`);
    }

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

    const response = await fetch(`${API_BASE_URL}/api/v1/search`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(payload),
    });

    if (!response.ok) {
      throw new Error(`Erreur de recherche RAG (${response.status})`);
    }

    return await response.json();
  },

  /**
   * Récupère les statistiques et métriques d'évaluation IA (/api/v1/analytics).
   */
  async getAnalytics() {
    const response = await fetch(`${API_BASE_URL}/api/v1/analytics`);
    if (!response.ok) {
      throw new Error(`Erreur de récupération des métriques (${response.status})`);
    }
    return await response.json();
  },
};
