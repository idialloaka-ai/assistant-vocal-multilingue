import React, { useState } from 'react';
import { Bell, Settings as SettingsIcon, BarChart3, TrendingUp, Users, MapPin, CheckCircle2 } from 'lucide-react';

export default function Analytics() {
  const [metricMode, setMetricMode] = useState('WER');

  const werBenchmarks = [
    { language: 'Hausa', score: '12.4%', height: 'h-24', bg: 'bg-[#EEECFE]' },
    { language: 'Fula', score: '18.1%', height: 'h-36', bg: 'bg-[#E0F2FE]' },
    { language: 'Wolof', score: '15.2%', height: 'h-28', bg: 'bg-[#E8F8F0]' },
    { language: 'Yoruba', score: '14.3%', height: 'h-26', bg: 'bg-[#FCE7F3]' },
    { language: 'Lingala', score: '22.6%', height: 'h-44', bg: 'bg-[#FEF3C7]' },
  ];

  return (
    <div className="space-y-8 animate-fadeIn">
      {/* En-tête de la page Analytics */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-black text-slate-950 tracking-tight">
            Statistiques du Projet
          </h1>
        </div>

        <div className="flex items-center gap-3">
          <button className="p-2.5 rounded-full bg-white border border-slate-200 text-slate-700 hover:bg-slate-50 transition-colors" title="Notifications">
            <Bell className="w-4 h-4" />
          </button>
          <button className="p-2.5 rounded-full bg-white border border-slate-200 text-slate-700 hover:bg-slate-50 transition-colors" title="Paramètres">
            <SettingsIcon className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* Rangée Supérieure : MACRO-F1 & Recall@k Metrics */}
      <div className="grid grid-cols-12 gap-6">
        {/* Carte MACRO-F1 SCORE */}
        <div className="col-span-12 md:col-span-4 bg-white rounded-3xl p-7 border border-slate-200/60 shadow-soft-card flex flex-col justify-between items-center text-center space-y-4">
          <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400">
            SCORE MACRO-F1
          </span>

          <div className="relative w-44 h-24 flex items-end justify-center">
            {/* Arcs de jauge demi-cercle */}
            <div className="w-40 h-40 rounded-full border-12 border-slate-100 border-t-slate-900 border-r-slate-900 rotate-[135deg] absolute -top-16" />
            <div className="text-center z-10">
              <span className="text-5xl font-black text-slate-950 tracking-tight">0.92</span>
              <p className="text-[10px] font-extrabold tracking-wider uppercase text-slate-400 mt-1">IDENTIFICATION</p>
            </div>
          </div>

          <p className="text-xs text-slate-500 font-medium max-w-[85%] leading-relaxed pt-2">
            Précision supérieure sur l'ensemble des clusters de langues peu dotées.
          </p>
        </div>

        {/* Carte Recall@k Metrics */}
        <div className="col-span-12 md:col-span-8 bg-white rounded-3xl p-7 border border-slate-200/60 shadow-soft-card space-y-6">
          <div className="flex items-center justify-between">
            <div>
              <h3 className="text-2xl font-extrabold text-slate-950 tracking-tight">
                Métriques Recall@k
              </h3>
              <p className="text-xs text-slate-500 font-medium mt-0.5">
                Performance du module de recherche vectorielle FAISS
              </p>
            </div>
            <span className="px-3 py-1 rounded-full bg-emerald-50 text-emerald-800 font-bold text-xs border border-emerald-100">
              Baseline v2.4
            </span>
          </div>

          <div className="grid grid-cols-3 gap-4 pt-2">
            <div className="p-5 rounded-2xl bg-[#E0F2FE]/60 border border-sky-100 space-y-2">
              <span className="text-xs font-bold text-slate-600">Recall@1</span>
              <p className="text-3xl font-black text-slate-950">84.2%</p>
              <div className="w-full bg-slate-950 h-1 rounded-full" />
            </div>

            <div className="p-5 rounded-2xl bg-[#FEF3C7]/60 border border-amber-100 space-y-2">
              <span className="text-xs font-bold text-slate-600">Recall@5</span>
              <p className="text-3xl font-black text-slate-950">91.7%</p>
              <div className="w-full bg-slate-950 h-1 rounded-full" />
            </div>

            <div className="p-5 rounded-2xl bg-[#FCE7F3]/60 border border-rose-100 space-y-2">
              <span className="text-xs font-bold text-slate-600">Recall@10</span>
              <p className="text-3xl font-black text-slate-950">96.5%</p>
              <div className="w-full bg-slate-950 h-1 rounded-full" />
            </div>
          </div>
        </div>
      </div>

      {/* Rangée Médiane : WER/CER Benchmarks */}
      <div className="bg-white rounded-3xl p-8 border border-slate-200/60 shadow-soft-card space-y-8">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div>
            <h3 className="text-2xl font-extrabold text-slate-950 tracking-tight">
              Benchmarks WER/CER
            </h3>
            <p className="text-xs text-slate-500 font-medium mt-0.5">
              Comparaison des taux d'erreur par mots et caractères selon les langues cibles
            </p>
          </div>

          <div className="inline-flex p-1 rounded-full bg-slate-100 border border-slate-200">
            <button
              onClick={() => setMetricMode('WER')}
              className={`px-4 py-1.5 rounded-full text-xs font-bold transition-all ${
                metricMode === 'WER' ? 'bg-slate-950 text-white shadow-xs' : 'text-slate-600 hover:text-slate-900'
              }`}
            >
              WER
            </button>
            <button
              onClick={() => setMetricMode('CER')}
              className={`px-4 py-1.5 rounded-full text-xs font-bold transition-all ${
                metricMode === 'CER' ? 'bg-slate-950 text-white shadow-xs' : 'text-slate-600 hover:text-slate-900'
              }`}
            >
              CER
            </button>
          </div>
        </div>

        {/* Bar chart pour les langues */}
        <div className="flex items-end justify-around h-52 pt-8 border-b border-slate-100 pb-4">
          {werBenchmarks.map((item, idx) => (
            <div key={idx} className="flex flex-col items-center gap-3">
              <div className={`w-20 ${item.height} ${item.bg} rounded-t-2xl shadow-xs transition-all hover:opacity-90`} />
              <div className="text-center">
                <p className="text-xs font-bold text-slate-900">{item.language}</p>
                <p className="text-[10px] font-semibold text-slate-400">{item.score}</p>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Rangée Inférieure : Speaker Demographics & Inference Clusters */}
      <div className="grid grid-cols-12 gap-6">
        {/* Carte Speaker Demographics */}
        <div className="col-span-12 md:col-span-6 bg-white rounded-3xl p-7 border border-slate-200/60 shadow-soft-card space-y-5">
          <h3 className="text-xl font-extrabold text-slate-950 tracking-tight">
            Démographie des Locuteurs
          </h3>

          <div className="space-y-3.5 text-xs font-semibold text-slate-800">
            <div className="space-y-1">
              <div className="flex justify-between">
                <span>Âge : 18-24</span>
                <span className="font-bold text-slate-950">34%</span>
              </div>
              <div className="w-full bg-slate-100 h-2 rounded-full">
                <div className="w-[34%] bg-slate-950 h-2 rounded-full" />
              </div>
            </div>

            <div className="space-y-1">
              <div className="flex justify-between">
                <span>Âge : 25-44</span>
                <span className="font-bold text-slate-950">48%</span>
              </div>
              <div className="w-full bg-slate-100 h-2 rounded-full">
                <div className="w-[48%] bg-slate-950 h-2 rounded-full" />
              </div>
            </div>

            <div className="space-y-1">
              <div className="flex justify-between">
                <span>Âge : 45+</span>
                <span className="font-bold text-slate-950">18%</span>
              </div>
              <div className="w-full bg-slate-100 h-2 rounded-full">
                <div className="w-[18%] bg-slate-950 h-2 rounded-full" />
              </div>
            </div>
          </div>

          <div className="pt-2 flex items-center gap-3">
            <div className="flex -space-x-2">
              <span className="w-7 h-7 rounded-full bg-amber-400 border-2 border-white flex items-center justify-center text-[10px] font-bold text-white">A</span>
              <span className="w-7 h-7 rounded-full bg-indigo-500 border-2 border-white flex items-center justify-center text-[10px] font-bold text-white">B</span>
              <span className="w-7 h-7 rounded-full bg-emerald-500 border-2 border-white flex items-center justify-center text-[10px] font-bold text-white">C</span>
            </div>
            <p className="text-[11px] font-medium text-slate-500">
              Échantillons vocaux vérifiés auprès de <strong className="text-slate-900">2 400+ participants</strong>
            </p>
          </div>
        </div>

        {/* Carte Inference Clusters */}
        <div className="col-span-12 md:col-span-6 bg-white rounded-3xl p-7 border border-slate-200/60 shadow-soft-card space-y-4">
          <div>
            <h3 className="text-xl font-extrabold text-slate-950 tracking-tight">
              Clusters d'Inférence
            </h3>
            <p className="text-xs text-slate-500 font-medium mt-0.5">
              Densité d'utilisation en temps réel par région
            </p>
          </div>

          <div className="rounded-2xl border border-slate-200/80 overflow-hidden relative bg-slate-100 h-44 flex items-center justify-center">
            <img
              src="https://images.unsplash.com/photo-1524661135-423995f22d0b?auto=format&fit=crop&w=600&q=80"
              alt="Carte géographique"
              className="w-full h-full object-cover opacity-60 grayscale"
            />
            <div className="absolute inset-0 flex items-center justify-center">
              <div className="px-4 py-2 rounded-full bg-slate-950 text-white text-xs font-bold flex items-center gap-2 shadow-lg">
                <MapPin className="w-4 h-4 text-emerald-400" />
                <span>Cluster Lagos Actif</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
