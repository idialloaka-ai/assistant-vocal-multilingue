import React from 'react';
import { Mic, Activity, Volume2, CheckCircle2, Sparkles } from 'lucide-react';

export default function Transcription() {
  return (
    <div className="space-y-8 animate-fadeIn">
      {/* En-tête supérieur avec statut système et avatar */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <h1 className="text-3xl font-extrabold text-slate-950 tracking-tight">
            Transcription Active
          </h1>
          <p className="text-sm font-medium text-slate-500 mt-1">
            Surveillance du flux audio multilingue en direct...
          </p>
        </div>

        <div className="flex items-center gap-3">
          <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-white border border-slate-200/80 shadow-xs text-xs font-semibold text-slate-700">
            <span className="w-2 h-2 rounded-full bg-emerald-500 animate-ping" />
            <span className="w-2 h-2 rounded-full bg-emerald-500 -ml-4" />
            <span>Système en Ligne</span>
          </div>

          <img
            src="https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=120&q=80"
            alt="Avatar utilisateur"
            className="w-9 h-9 rounded-full object-cover border border-slate-200 shadow-xs"
          />
        </div>
      </div>

      {/* Grille principale : Flux en direct (Gauche) + Diagnostics (Droite) */}
      <div className="grid grid-cols-12 gap-6">
        {/* Carte Centrale : FLUX_EN_DIRECT_01 */}
        <div className="col-span-12 lg:col-span-8 bg-white rounded-3xl p-7 sm:p-9 border border-slate-200/60 shadow-soft-card flex flex-col justify-between space-y-8 relative">
          <div className="space-y-6">
            {/* Header du Live Feed */}
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2 font-bold text-xs uppercase tracking-wider text-slate-800">
                <Volume2 className="w-4 h-4 text-slate-700" />
                <span>FLUX_EN_DIRECT_01</span>
              </div>
              <span className="px-3 py-1 rounded-full bg-emerald-50 text-emerald-700 font-semibold text-xs border border-emerald-100/60">
                Détection Automatique
              </span>
            </div>

            {/* Horodatage & Bruit ambiant */}
            <p className="text-sm font-medium text-slate-400">
              (00:12) [Bruit ambiant détecté]
            </p>

            {/* Texte de transcription principale */}
            <p className="text-xl sm:text-2xl font-semibold text-slate-900 leading-snug tracking-tight">
              Sannu de zuwa, barka da yini. Ina fatan komai yana tafiya lafiya. Muna farin cikin sanar da ku cewa sabon tsarinmu ya riga ya fara aiki.
            </p>

            {/* Indicateur de transcription en cours */}
            <div className="flex items-center gap-2 text-slate-800 text-sm font-semibold italic">
              <span className="w-1 h-5 bg-slate-950 rounded-full" />
              <span>Transcription en cours...</span>
            </div>

            {/* Bloc de Traduction (Français) */}
            <div className="p-5 rounded-2xl bg-[#F0FDF4] border border-emerald-200/50 text-emerald-950 text-sm leading-relaxed italic font-normal">
              <span className="font-semibold not-italic text-emerald-900">Traduction (FR) : </span>
              "Bienvenue, bonjour. J'espère que tout se passe bien. Nous sommes ravis de vous informer que notre nouveau système est déjà opérationnel."
            </div>
          </div>

          {/* Égaliseur graphique des micro-ondes audio au bas de la carte */}
          <div className="flex items-end gap-1.5 h-8 pt-4">
            <span className="w-1.5 h-4 bg-purple-200 rounded-full" />
            <span className="w-1.5 h-7 bg-purple-300 rounded-full" />
            <span className="w-1.5 h-3 bg-emerald-200 rounded-full" />
            <span className="w-1.5 h-8 bg-emerald-300 rounded-full animate-pulse" />
            <span className="w-1.5 h-5 bg-sky-200 rounded-full" />
            <span className="w-1.5 h-7 bg-sky-300 rounded-full" />
            <span className="w-1.5 h-4 bg-amber-200 rounded-full" />
          </div>
        </div>

        {/* Panneau de Droite : Metrics & Diagnostics */}
        <div className="col-span-12 lg:col-span-4 space-y-5">
          {/* Carte 1 : DETECTED LANGUAGE */}
          <div className="bg-[#F4F3EF] rounded-3xl p-6 space-y-4 border border-slate-200/40">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400">
              LANGUE DÉTECTÉE
            </span>
            <div className="flex items-center justify-between pt-1">
              <div className="flex items-center gap-3">
                <div className="w-10 h-7 rounded-md bg-emerald-700 text-white flex items-center justify-center font-bold text-xs shadow-xs">
                  🇳🇬
                </div>
                <div>
                  <h3 className="text-xl font-extrabold text-slate-900 leading-none">
                    Hausa
                  </h3>
                  <p className="text-xs text-slate-500 font-medium mt-1">
                    Origine Tchadique Occidentale
                  </p>
                </div>
              </div>

              <div className="text-right">
                <span className="text-3xl font-black text-slate-900 leading-none">
                  98%
                </span>
                <p className="text-[11px] font-bold text-emerald-600 tracking-wide mt-1">
                  Confiance
                </p>
              </div>
            </div>
          </div>

          {/* Carte 2 : WORD ERROR RATE (WER) */}
          <div className="bg-[#F4F3EF] rounded-3xl p-6 space-y-3 border border-slate-200/40">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400">
              TAUX D'ERREUR MOT (WER)
            </span>
            <div className="flex items-center justify-between pt-1">
              <span className="px-3 py-1 rounded-full bg-purple-100 text-purple-900 font-bold text-[10px] uppercase tracking-wider">
                STABILITÉ EXCELLENTE
              </span>
              <span className="text-xs font-bold text-slate-800">3.2%</span>
            </div>
            {/* Barre de progression avec curseur */}
            <div className="w-full bg-slate-200 h-1.5 rounded-full relative">
              <div className="w-[15%] bg-slate-900 h-1.5 rounded-full" />
              <span className="w-3 h-3 bg-slate-950 border-2 border-white rounded-full absolute -top-0.75 left-[14%] shadow-xs" />
            </div>
            <p className="text-xs text-slate-500 italic pt-1">
              Kasa AI affiche actuellement des performances 12% supérieures à la baseline régionale.
            </p>
          </div>

          {/* Carte 3 : AUDIO DIAGNOSTICS + Bouton Micro Flottant */}
          <div className="bg-white rounded-3xl p-6 border border-slate-200/60 shadow-soft-card space-y-5 relative">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400">
              DIAGNOSTICS AUDIO
            </span>

            <div className="space-y-3">
              <div className="flex items-center justify-between pb-2 border-b border-slate-100">
                <span className="text-xs font-medium text-slate-500 flex items-center gap-2">
                  <Activity className="w-3.5 h-3.5 text-slate-400" />
                  Rapport Signal/Bruit
                </span>
                <span className="text-sm font-bold text-slate-900">24 dB</span>
              </div>

              <div className="flex items-center justify-between pb-2 border-b border-slate-100">
                <span className="text-xs font-medium text-slate-500 flex items-center gap-2">
                  <Sparkles className="w-3.5 h-3.5 text-slate-400" />
                  Latence
                </span>
                <span className="text-sm font-bold text-slate-900">140ms</span>
              </div>

              <div className="flex items-center justify-between">
                <span className="text-xs font-medium text-slate-500 flex items-center gap-2">
                  <Volume2 className="w-3.5 h-3.5 text-slate-400" />
                  Fréquence d'Échantillonnage
                </span>
                <span className="text-sm font-bold text-slate-900">48 kHz</span>
              </div>
            </div>

            {/* Alerte verte d'état audio */}
            <div className="p-3.5 rounded-2xl bg-emerald-50 border border-emerald-100 flex items-start gap-2.5 text-emerald-900 text-xs leading-relaxed">
              <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0 mt-0.5" />
              <p>
                Le bruit ambiant est faible. La séparation du fond sonore est active et fonctionne de manière optimale.
              </p>
            </div>

            {/* Bouton Microphone Noir Flottant */}
            <div className="absolute -bottom-4 -right-2 z-10">
              <button
                type="button"
                className="w-14 h-14 rounded-full bg-slate-950 text-white shadow-floating-mic flex items-center justify-center hover:scale-105 active:scale-95 transition-transform"
                title="Microphone"
              >
                <Mic className="w-6 h-6 text-white" />
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
