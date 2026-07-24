import React from 'react';
import { Volume2, Award, Cpu, BookOpen, Heart } from 'lucide-react';

export default function About() {
  return (
    <div className="space-y-6">
      <div className="space-y-1">
        <h1 className="text-2xl font-bold text-slate-900">À propos de Kasa</h1>
        <p className="text-sm text-slate-500">
          Système d'identification de langues africaines et assistant vocal intelligent
        </p>
      </div>

      <div className="bg-white rounded-2xl border border-slate-200/80 p-6 sm:p-8 shadow-sm space-y-6">
        <div className="flex items-center gap-4 pb-6 border-b border-slate-100">
          <div className="w-12 h-12 rounded-2xl bg-gradient-to-tr from-kasa-700 to-kasa-500 flex items-center justify-center text-white shadow-md">
            <Volume2 className="w-7 h-7" />
          </div>
          <div>
            <h2 className="text-xl font-bold text-slate-900">Projet Kasa</h2>
            <p className="text-xs font-semibold text-kasa-600">Projet de fin de formation</p>
          </div>
        </div>

        <div className="prose prose-slate max-w-none space-y-4 text-sm text-slate-600 leading-relaxed">
          <p>
            <strong>Kasa</strong> (mot signifiant <em>"Parler / Langue"</em> dans plusieurs dialectes africains) est un assistant vocal intelligent fondé sur l'intelligence artificielle pour l'identification de langue, la transcription ASR et la recherche d'information par base vectorielle FAISS.
          </p>

          <h3 className="text-base font-bold text-slate-800 pt-2 flex items-center gap-2">
            <BookOpen className="w-4 h-4 text-kasa-600" />
            <span>Langues Prises en Charge (Google FLEURS Dataset)</span>
          </h3>

          <ul className="grid grid-cols-1 sm:grid-cols-3 gap-4 font-medium text-slate-700 pt-1">
            <li className="p-4 rounded-xl bg-slate-50 border border-slate-200/80 text-center">
              <span className="block text-xl mb-1">🇳🇬</span>
              <span className="font-bold text-slate-900">Yoruba</span>
              <span className="block text-xs text-slate-500 font-normal">Code: yo_ng (~14.5 hrs)</span>
            </li>
            <li className="p-4 rounded-xl bg-slate-50 border border-slate-200/80 text-center">
              <span className="block text-xl mb-1">🇸🇳</span>
              <span className="font-bold text-slate-900">Wolof</span>
              <span className="block text-xs text-slate-500 font-normal">Code: wo_sn (~11.9 hrs)</span>
            </li>
            <li className="p-4 rounded-xl bg-slate-50 border border-slate-200/80 text-center">
              <span className="block text-xl mb-1">🇬🇳/🇸🇳</span>
              <span className="font-bold text-slate-900">Fula</span>
              <span className="block text-xs text-slate-500 font-normal">Code: ff_sn (~12.8 hrs)</span>
            </li>
          </ul>
        </div>
      </div>
    </div>
  );
}
