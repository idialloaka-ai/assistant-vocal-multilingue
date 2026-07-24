import React from 'react';
import { Mic, Play, Pause, RotateCcw, FileAudio } from 'lucide-react';

export default function Transcription() {
  return (
    <div className="space-y-6">
      <div className="space-y-1">
        <h1 className="text-2xl font-bold text-slate-900">Transcription Vocale</h1>
        <p className="text-sm text-slate-500">
          Module de contrôle d'enregistrement direct et d'analyse ASR Whisper
        </p>
      </div>

      <div className="bg-white p-8 rounded-2xl border border-slate-200/80 shadow-sm text-center space-y-6">
        <div className="w-24 h-24 mx-auto rounded-full bg-kasa-50 border-4 border-kasa-100 flex items-center justify-center text-kasa-600 shadow-inner">
          <Mic className="w-10 h-10 animate-pulse" />
        </div>

        <div className="space-y-2">
          <span className="inline-block px-3 py-1 bg-slate-100 text-slate-600 text-xs font-semibold rounded-full">
            Prêt pour l'enregistrement
          </span>
          <p className="text-slate-400 text-xs">
            Appuyez sur le bouton ci-dessous pour capturer votre voix
          </p>
        </div>

        <div className="flex justify-center items-center gap-4">
          <button className="p-4 rounded-full bg-kasa-600 hover:bg-kasa-700 text-white shadow-lg shadow-kasa-600/30 transition-transform active:scale-95">
            <Mic className="w-6 h-6" />
          </button>
          <button className="p-4 rounded-full bg-slate-100 hover:bg-slate-200 text-slate-600 transition-colors" disabled>
            <Play className="w-6 h-6 opacity-50" />
          </button>
          <button className="p-4 rounded-full bg-slate-100 hover:bg-slate-200 text-slate-600 transition-colors" disabled>
            <RotateCcw className="w-6 h-6 opacity-50" />
          </button>
        </div>
      </div>
    </div>
  );
}
