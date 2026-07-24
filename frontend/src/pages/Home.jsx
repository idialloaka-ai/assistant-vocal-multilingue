import React, { useState } from 'react';
import { UploadCloud, Mic, Globe, Percent, FileText, Database, Sparkles, AudioWaveform } from 'lucide-react';

export default function Home() {
  const [selectedFile, setSelectedFile] = useState(null);

  const handleFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      setSelectedFile(e.target.files[0]);
    }
  };

  return (
    <div className="space-y-8 animate-fadeIn">
      {/* En-tête principal de la page */}
      <div className="space-y-2">
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-kasa-50 border border-kasa-200 text-kasa-700 text-xs font-semibold">
          <Globe className="w-3.5 h-3.5" />
          Yoruba • Wolof • Fula
        </div>
        <h1 className="text-3xl sm:text-4xl font-extrabold text-slate-900 tracking-tight">
          Kasa
        </h1>
        <p className="text-lg text-slate-600 font-medium">
          Assistant vocal multilingue
        </p>
      </div>

      {/* Zone d'importation audio et boutons d'action */}
      <div className="bg-white rounded-2xl border border-slate-200/80 p-6 sm:p-8 shadow-sm space-y-6">
        <div className="border-2 border-dashed border-slate-200 rounded-xl p-8 text-center hover:border-kasa-400 hover:bg-slate-50/50 transition-all duration-200 group">
          <div className="w-16 h-16 mx-auto rounded-full bg-kasa-50 flex items-center justify-center text-kasa-600 mb-4 group-hover:scale-105 transition-transform">
            <UploadCloud className="w-8 h-8" />
          </div>
          <h3 className="text-base font-semibold text-slate-800">
            {selectedFile ? selectedFile.name : "Déposez votre fichier audio ici"}
          </h3>
          <p className="text-sm text-slate-500 mt-1">
            Formats acceptés : WAV, MP3, FLAC, OGG (jusqu'à 50 Mo)
          </p>

          <input
            type="file"
            id="audio-upload"
            accept="audio/*"
            onChange={handleFileChange}
            className="hidden"
          />
        </div>

        {/* Boutons d'actions requises par le cahier des charges */}
        <div className="flex flex-col sm:flex-row items-center justify-center gap-4 pt-2">
          <label
            htmlFor="audio-upload"
            className="w-full sm:w-auto px-6 py-3 rounded-xl bg-kasa-600 hover:bg-kasa-700 text-white font-medium text-sm shadow-md shadow-kasa-600/20 flex items-center justify-center gap-2 cursor-pointer transition-all duration-200 active:scale-95"
          >
            <UploadCloud className="w-4 h-4" />
            <span>Choisir un fichier</span>
          </label>

          <button
            type="button"
            className="w-full sm:w-auto px-6 py-3 rounded-xl bg-slate-900 hover:bg-slate-800 text-white font-medium text-sm shadow-md shadow-slate-900/10 flex items-center justify-center gap-2 transition-all duration-200 active:scale-95"
          >
            <Mic className="w-4 h-4 text-rose-400 animate-pulse" />
            <span>Enregistrer</span>
          </button>
        </div>
      </div>

      {/* Zone de Résultats (Cartes du modèle) */}
      <div className="space-y-4">
        <h2 className="text-xl font-bold text-slate-900 tracking-tight flex items-center gap-2">
          <AudioWaveform className="w-5 h-5 text-kasa-600" />
          <span>Zone de Résultats</span>
        </h2>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
          {/* Carte 1 : Langue détectée */}
          <div className="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm space-y-3">
            <div className="flex items-center justify-between">
              <span className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                Langue détectée
              </span>
              <Globe className="w-4 h-4 text-slate-400" />
            </div>
            <div className="text-lg font-bold text-slate-400 italic">
              En attente...
            </div>
          </div>

          {/* Carte 2 : Score de confiance */}
          <div className="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm space-y-3">
            <div className="flex items-center justify-between">
              <span className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                Score de confiance
              </span>
              <Percent className="w-4 h-4 text-slate-400" />
            </div>
            <div className="text-lg font-bold text-slate-400 italic">
              En attente...
            </div>
          </div>

          {/* Carte 3 : Transcription */}
          <div className="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm space-y-3">
            <div className="flex items-center justify-between">
              <span className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                Transcription
              </span>
              <FileText className="w-4 h-4 text-slate-400" />
            </div>
            <div className="text-lg font-bold text-slate-400 italic">
              En attente...
            </div>
          </div>

          {/* Carte 4 : Résultats FAISS */}
          <div className="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm space-y-3">
            <div className="flex items-center justify-between">
              <span className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                Résultats FAISS
              </span>
              <Database className="w-4 h-4 text-slate-400" />
            </div>
            <div className="text-lg font-bold text-slate-400 italic">
              En attente...
            </div>
          </div>

          {/* Carte 5 : Réponse IA */}
          <div className="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm space-y-3 md:col-span-2 lg:col-span-2">
            <div className="flex items-center justify-between">
              <span className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                Réponse IA
              </span>
              <Sparkles className="w-4 h-4 text-slate-400" />
            </div>
            <div className="text-lg font-bold text-slate-400 italic">
              En attente...
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
