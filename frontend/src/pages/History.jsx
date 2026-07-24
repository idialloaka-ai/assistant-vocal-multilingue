import React from 'react';
import { History as HistoryIcon, Clock, FileAudio, CheckCircle2 } from 'lucide-react';

export default function History() {
  return (
    <div className="space-y-6">
      <div className="space-y-1">
        <h1 className="text-2xl font-bold text-slate-900">Historique des Traitements</h1>
        <p className="text-sm text-slate-500">
          Consultez l'historique complet des sessions de transcription et d'identification de langue
        </p>
      </div>

      <div className="bg-white rounded-2xl border border-slate-200/80 shadow-sm overflow-hidden">
        <div className="p-8 text-center space-y-3">
          <div className="w-12 h-12 mx-auto rounded-full bg-slate-100 flex items-center justify-center text-slate-400">
            <Clock className="w-6 h-6" />
          </div>
          <h3 className="text-base font-semibold text-slate-700">Aucun enregistrement récent</h3>
          <p className="text-xs text-slate-400">
            Les sessions de transcription et d'analyse IA apparaîtront ici après le premier envoi audio.
          </p>
        </div>
      </div>
    </div>
  );
}
