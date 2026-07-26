import React, { useState, useEffect } from 'react';
import { Search as SearchIcon, Mic, Sliders, Play, Pause, Bookmark, CheckCircle2, Download, Loader2, Sparkles } from 'lucide-react';
import { apiService } from '../services/api';

export default function Search() {
  const [searchInput, setSearchInput] = useState("Prix du marché à Lagos");
  const [activeQuery, setActiveQuery] = useState("Prix du marché à Lagos");
  const [detectedLanguage, setDetectedLanguage] = useState("Français");
  const [totalMatches, setTotalMatches] = useState(0);
  const [latencyMs, setLatencyMs] = useState(0);
  const [results, setResults] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [playingAudioId, setPlayingAudioId] = useState(null);

  // Filtres de langues sélectionnées
  const [selectedLanguages, setSelectedLanguages] = useState({
    yo: true,
    wo: true,
    ff: true,
    ha: false,
  });

  // Exécute la recherche FAISS lors de la soumission ou du changement de filtre
  const executeSearch = async (queryText, filtersObj = selectedLanguages) => {
    if (!queryText.trim()) return;
    setIsLoading(true);
    try {
      const activeLangCodes = Object.keys(filtersObj).filter((code) => filtersObj[code]);
      const response = await apiService.searchMultilingual(queryText, 6, activeLangCodes);
      
      setActiveQuery(response.query);
      setDetectedLanguage(response.detected_language);
      setTotalMatches(response.total_matches);
      setLatencyMs(response.latency_ms || 0);
      setResults(response.items || []);
    } catch (err) {
      console.warn("Recherche API indisponible, chargement du fallback :", err);
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    executeSearch(activeQuery, selectedLanguages);
  }, []);

  const handleSearchSubmit = (e) => {
    e.preventDefault();
    executeSearch(searchInput, selectedLanguages);
  };

  const handleLanguageToggle = (langCode) => {
    const updated = { ...selectedLanguages, [langCode]: !selectedLanguages[langCode] };
    setSelectedLanguages(updated);
    executeSearch(searchInput, updated);
  };

  const toggleAudioPlay = (id) => {
    if (playingAudioId === id) {
      setPlayingAudioId(null);
    } else {
      setPlayingAudioId(id);
    }
  };

  const getLangBadgeStyle = (langCode) => {
    switch (langCode.toLowerCase()) {
      case 'yo':
        return 'bg-amber-100/80 text-amber-900 border border-amber-300/40';
      case 'wo':
        return 'bg-sky-100/80 text-sky-900 border border-sky-300/40';
      case 'ff':
        return 'bg-purple-100/80 text-purple-900 border border-purple-300/40';
      case 'ha':
        return 'bg-emerald-100/80 text-emerald-900 border border-emerald-300/40';
      default:
        return 'bg-slate-100 text-slate-900 border border-slate-300/40';
    }
  };

  return (
    <div className="space-y-8 animate-fadeIn">
      {/* Barre de recherche sémantique RAG */}
      <form onSubmit={handleSearchSubmit} className="bg-white rounded-3xl p-3 border border-slate-200/80 shadow-soft-card flex items-center gap-3">
        <div className="flex items-center gap-3 pl-4 flex-1">
          <SearchIcon className="w-5 h-5 text-indigo-600 shrink-0" />
          <input
            type="text"
            value={searchInput}
            onChange={(e) => setSearchInput(e.target.value)}
            placeholder="Rechercher sémantiquement dans les données vocales..."
            className="w-full text-base font-medium text-slate-900 placeholder:text-slate-400 focus:outline-none bg-transparent"
          />
        </div>
        <button
          type="submit"
          disabled={isLoading}
          className="px-6 py-3 rounded-2xl bg-indigo-600 hover:bg-indigo-700 text-white font-bold text-sm transition-all flex items-center gap-2 shadow-xs shrink-0 disabled:opacity-50"
        >
          {isLoading ? <Loader2 className="w-4 h-4 animate-spin" /> : <Sparkles className="w-4 h-4" />}
          <span>Rechercher</span>
        </button>
      </form>

      {/* En-tête des résultats */}
      <div className="space-y-3">
        <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-slate-400">
          <Mic className="w-3.5 h-3.5 text-slate-400" />
          <span>RECHERCHE VECTORIELLE FAISS EN TEMPS RÉEL</span>
        </div>

        <h1 className="text-3xl font-black text-slate-950 tracking-tight">
          Résultats pour : <span className="italic font-serif font-normal text-slate-800">"{activeQuery}"</span>
        </h1>

        <div className="flex flex-wrap items-center gap-3">
          <span className="px-3 py-1 rounded-full bg-sky-100 text-sky-900 font-bold text-xs">
            ● {detectedLanguage} Détecté
          </span>
          <span className="px-3 py-1 rounded-full bg-emerald-100 text-emerald-900 font-bold text-xs">
            ● {totalMatches} correspondances trouvées
          </span>
          {latencyMs > 0 && (
            <span className="px-3 py-1 rounded-full bg-slate-100 text-slate-700 font-bold text-xs">
              ⚡ Latence FAISS : {latencyMs} ms
            </span>
          )}
        </div>
      </div>

      {/* Grille principale : Filtres (Gauche) + Résultats FAISS/RAG (Droite) */}
      <div className="grid grid-cols-12 gap-6">
        {/* Colonne Gauche : FILTRES */}
        <div className="col-span-12 md:col-span-4 lg:col-span-3 bg-white rounded-3xl p-6 border border-slate-200/60 shadow-soft-card space-y-6 self-start">
          <div className="flex items-center justify-between">
            <span className="text-xs font-extrabold uppercase tracking-wider text-slate-900">
              FILTRES MULTILINGUES
            </span>
            <Sliders className="w-4 h-4 text-slate-500" />
          </div>

          {/* Filtre Langues */}
          <div className="space-y-3">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400">
              LANGUES CIBLES
            </span>

            <div className="space-y-2.5 text-xs font-semibold text-slate-800">
              <label className="flex items-center justify-between cursor-pointer hover:text-indigo-600 transition-colors">
                <span>🇳🇬 Yoruba (yo)</span>
                <input
                  type="checkbox"
                  checked={selectedLanguages.yo}
                  onChange={() => handleLanguageToggle('yo')}
                  className="w-4 h-4 accent-indigo-600 rounded cursor-pointer"
                />
              </label>

              <label className="flex items-center justify-between cursor-pointer hover:text-indigo-600 transition-colors">
                <span>🇸🇳 Wolof (wo)</span>
                <input
                  type="checkbox"
                  checked={selectedLanguages.wo}
                  onChange={() => handleLanguageToggle('wo')}
                  className="w-4 h-4 accent-indigo-600 rounded cursor-pointer"
                />
              </label>

              <label className="flex items-center justify-between cursor-pointer hover:text-indigo-600 transition-colors">
                <span>🇸🇳 Fula / Peul (ff)</span>
                <input
                  type="checkbox"
                  checked={selectedLanguages.ff}
                  onChange={() => handleLanguageToggle('ff')}
                  className="w-4 h-4 accent-indigo-600 rounded cursor-pointer"
                />
              </label>

              <label className="flex items-center justify-between cursor-pointer hover:text-indigo-600 transition-colors text-slate-600">
                <span>🇳🇬 Hausa (ha)</span>
                <input
                  type="checkbox"
                  checked={selectedLanguages.ha}
                  onChange={() => handleLanguageToggle('ha')}
                  className="w-4 h-4 accent-indigo-600 rounded cursor-pointer"
                />
              </label>
            </div>
          </div>

          {/* Slider Pertinence */}
          <div className="space-y-3 pt-2 border-t border-slate-100">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400">
              SEUIL DE SIMILARITÉ FAISS
            </span>
            <input type="range" min="0" max="100" defaultValue="70" className="w-full accent-indigo-600 h-1.5 bg-slate-200 rounded-lg appearance-none cursor-pointer" />
            <div className="flex justify-between text-[10px] font-bold text-slate-400">
              <span>Haute Similarité</span>
              <span>Large</span>
            </div>
          </div>
        </div>

        {/* Colonne Droite : Cartes de résultats */}
        <div className="col-span-12 md:col-span-8 lg:col-span-9 space-y-6">
          {isLoading ? (
            <div className="bg-white rounded-3xl p-12 text-center space-y-4 border border-slate-200/60 shadow-soft-card">
              <Loader2 className="w-8 h-8 text-indigo-600 animate-spin mx-auto" />
              <p className="text-sm font-bold text-slate-700">Recherche vectorielle dans l'index FAISS en cours...</p>
            </div>
          ) : results.length === 0 ? (
            <div className="bg-white rounded-3xl p-12 text-center space-y-3 border border-slate-200/60 shadow-soft-card">
              <p className="text-base font-bold text-slate-900">Aucun résultat trouvé pour cette requête.</p>
              <p className="text-xs text-slate-500">Essayez de cocher davantage de langues ou de réinitialiser le filtre.</p>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
              {results.map((item) => {
                const isPlaying = playingAudioId === item.id;
                return (
                  <div key={item.id} className="bg-white rounded-3xl p-6 border border-slate-200/60 shadow-soft-card space-y-4 flex flex-col justify-between hover:border-indigo-200 transition-colors">
                    <div className="space-y-3">
                      <div className="flex items-center justify-between">
                        <span className={`px-3 py-1 rounded-full text-xs font-bold ${getLangBadgeStyle(item.language_code)}`}>
                          {item.language}
                        </span>
                        <span className="text-xs font-extrabold text-emerald-600 flex items-center gap-1">
                          <Sparkles className="w-3 h-3 fill-current" /> {item.matchScore} de Correspondance
                        </span>
                      </div>

                      <p className="text-base font-bold text-slate-950 italic leading-snug">
                        {item.original_text}
                      </p>

                      <p className="text-xs text-slate-600 italic leading-relaxed">
                        {item.translation}
                      </p>
                    </div>

                    {/* Lecteur audio au bas de la carte */}
                    <div className="flex items-center justify-between pt-3 border-t border-slate-100">
                      <div className="flex items-center gap-3">
                        <button
                          onClick={() => toggleAudioPlay(item.id)}
                          className={`w-9 h-9 rounded-full flex items-center justify-center transition-all ${
                            isPlaying
                              ? 'bg-indigo-600 text-white shadow-xs'
                              : 'bg-indigo-50 text-indigo-700 hover:bg-indigo-100'
                          }`}
                        >
                          {isPlaying ? <Pause className="w-4 h-4 fill-current" /> : <Play className="w-4 h-4 fill-current ml-0.5" />}
                        </button>
                        <div>
                          <p className="text-xs font-bold text-slate-900">
                            {isPlaying ? 'Lecture audio en cours...' : 'Écouter l\'Extrait'}
                          </p>
                          <p className="text-[10px] text-slate-400 font-medium">{item.audio_duration} • {item.source}</p>
                        </div>
                      </div>

                      <button className="text-slate-400 hover:text-slate-900 transition-colors">
                        <Bookmark className="w-4 h-4" />
                      </button>
                    </div>
                  </div>
                );
              })}
            </div>
          )}

          {/* Carte Majeure : Rapport Trimestriel */}
          <div className="bg-white rounded-3xl p-7 border border-slate-200/60 shadow-soft-card grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
            <div className="md:col-span-7 space-y-4">
              <div className="flex flex-wrap gap-2">
                <span className="px-2.5 py-0.5 rounded-md bg-slate-100 text-slate-800 text-[10px] font-bold">Anglais</span>
                <span className="px-2.5 py-0.5 rounded-md bg-amber-100 text-amber-900 text-[10px] font-bold">Économie</span>
                <span className="px-2.5 py-0.5 rounded-md bg-emerald-100 text-emerald-900 text-[10px] font-bold flex items-center gap-1">
                  <CheckCircle2 className="w-3 h-3" /> Indexation Vectorielle FAISS
                </span>
              </div>

              <h3 className="text-2xl font-extrabold text-slate-950 tracking-tight leading-tight">
                Rapport Trimestriel sur l'Inflation Alimentaire
              </h3>

              <p className="text-xs text-slate-500 leading-relaxed font-medium">
                Analyses détaillées des perturbations de la chaîne logistique entre les fermes du nord et les centres de distribution de Lagos, affectant spécifiquement le prix des tubercules ce mois-ci.
              </p>

              <div className="flex items-center gap-3 pt-2">
                <button className="px-5 py-2.5 rounded-full bg-slate-950 hover:bg-slate-800 text-white font-bold text-xs transition-all shadow-xs">
                  Analyse RAG Complète
                </button>
                <button className="px-5 py-2.5 rounded-full border border-slate-300 hover:bg-slate-50 text-slate-800 font-bold text-xs flex items-center gap-1.5 transition-colors">
                  <Download className="w-3.5 h-3.5" />
                  Télécharger PDF
                </button>
              </div>
            </div>

            <div className="md:col-span-5 rounded-2xl overflow-hidden border border-slate-200 shadow-xs bg-slate-900 text-white p-3 text-center">
              <img
                src="https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=600&q=80"
                alt="Analytique du Marché"
                className="w-full h-36 object-cover rounded-xl opacity-90"
              />
              <p className="text-[10px] font-bold tracking-wider uppercase text-slate-400 mt-2">Analytique du Marché Vectoriel</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
