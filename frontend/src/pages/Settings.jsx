import React, { useState } from 'react';
import { Settings as SettingsIcon, Cpu, Globe, Sliders, Info } from 'lucide-react';

export default function Settings() {
  const [modelType, setModelType] = useState('pretrained');
  const [targetLanguage, setTargetLanguage] = useState('yo');

  return (
    <div className="space-y-6">
      {/* En-tête de la page */}
      <div className="space-y-1">
        <h1 className="text-2xl font-bold text-slate-900">Paramètres du Système</h1>
        <p className="text-sm text-slate-500">
          Configuration des modèles d'intelligence artificielle et des paramètres linguistiques
        </p>
      </div>

      {/* Message d'information indicatif */}
      <div className="flex items-center gap-3 p-4 rounded-xl bg-sky-50 border border-sky-200/70 text-sky-800 text-xs">
        <Info className="w-5 h-5 text-sky-600 shrink-0" />
        <p>
          <strong>Note de prototype :</strong> Ces sélecteurs de configuration sont fonctionnels dans l'interface et seront reliés directement aux moteurs d'inférence backend FastAPI dans les prochains sprints.
        </p>
      </div>

      <div className="bg-white rounded-2xl border border-slate-200/80 p-6 sm:p-8 shadow-sm space-y-6">
        {/* Section 1 : Choix du modèle ASR */}
        <div className="space-y-3 pb-6 border-b border-slate-100">
          <label className="text-sm font-semibold text-slate-800 flex items-center gap-2">
            <Cpu className="w-4 h-4 text-kasa-600" />
            <span>Choix du Modèle Whisper</span>
          </label>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div
              onClick={() => setModelType('pretrained')}
              className={`p-4 rounded-xl border-2 cursor-pointer transition-all ${
                modelType === 'pretrained'
                  ? 'border-kasa-500 bg-kasa-50/40 text-kasa-900'
                  : 'border-slate-200 hover:border-slate-300 bg-white text-slate-700'
              }`}
            >
              <div className="font-semibold text-sm">Whisper pré-entraîné</div>
              <div className="text-xs text-slate-500 mt-1">
                Modèle standard OpenAI Whisper (Base / Small multilingue)
              </div>
            </div>

            <div
              onClick={() => setModelType('finetuned')}
              className={`p-4 rounded-xl border-2 cursor-pointer transition-all ${
                modelType === 'finetuned'
                  ? 'border-kasa-500 bg-kasa-50/40 text-kasa-900'
                  : 'border-slate-200 hover:border-slate-300 bg-white text-slate-700'
              }`}
            >
              <div className="font-semibold text-sm">Whisper fine-tuné (FLEURS)</div>
              <div className="text-xs text-slate-500 mt-1">
                Modèle optimisé par LoRA pour le Yoruba, Wolof et Fula
              </div>
            </div>
          </div>
        </div>

        {/* Section 2 : Choix des langues */}
        <div className="space-y-3">
          <label className="text-sm font-semibold text-slate-800 flex items-center gap-2">
            <Globe className="w-4 h-4 text-kasa-600" />
            <span>Langue cible prioritaire</span>
          </label>
          <select
            value={targetLanguage}
            onChange={(e) => setTargetLanguage(e.target.value)}
            className="w-full sm:w-80 px-4 py-3 rounded-xl border border-slate-300 bg-white text-slate-800 text-sm font-medium focus:outline-none focus:ring-2 focus:ring-kasa-500 focus:border-transparent transition-all"
          >
            <option value="yo">Yoruba (yo)</option>
            <option value="wo">Wolof (wo)</option>
            <option value="ff">Fula (ff)</option>
          </select>
        </div>
      </div>
    </div>
  );
}
