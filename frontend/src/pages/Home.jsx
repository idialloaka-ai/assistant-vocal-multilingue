import React from 'react';
import { NavLink } from 'react-router-dom';
import { Mic, Languages, ArrowRight, Clock, Lightbulb } from 'lucide-react';

export default function Home() {
  const recentConversations = [
    {
      id: 1,
      title: 'Traduction Wolof vers Français',
      snippet: '"Nan nga tudd? - Quel est votre nom ?"',
      time: 'Il y a 2m',
      icon: Languages,
    },
    {
      id: 2,
      title: 'Planification de Réunion',
      snippet: '"Penser à contacter les vendeurs du marché demain..."',
      time: 'Il y a 1h',
      icon: Clock,
    },
  ];

  const suggestedQueries = [
    { text: 'Traduire ce texte', bg: 'bg-[#E8F8F0] text-emerald-950 border-emerald-100' },
    { text: 'Météo à Dakar', bg: 'bg-[#E0F2FE] text-sky-950 border-sky-100' },
    { text: 'Lancer de la musique', bg: 'bg-[#FEE2E2] text-rose-950 border-rose-100' },
    { text: 'Comment dit-on Bonjour en Wolof ?', bg: 'bg-[#EEECFE] text-indigo-950 border-indigo-100' },
  ];

  return (
    <div className="space-y-12 animate-fadeIn py-4">
      {/* Visualisation Centrale Microphone Hero */}
      <div className="flex flex-col items-center text-center space-y-6 pt-4">
        <div className="relative flex items-center justify-center">
          {/* Cercles concentriques d'ondes vocales */}
          <div className="w-56 h-56 rounded-full border border-slate-200/50 flex items-center justify-center animate-pulseSubtle">
            <div className="w-44 h-44 rounded-full border border-slate-300/60 flex items-center justify-center bg-white shadow-soft-card">
              <div className="w-24 h-24 rounded-full bg-sky-100/70 flex items-center justify-center text-slate-950 shadow-inner">
                <Mic className="w-10 h-10 text-slate-950" />
              </div>
            </div>
          </div>

          {/* Barres pastelles au bas du cercle microphone */}
          <div className="absolute -bottom-3 flex items-center gap-1">
            <span className="w-1 h-3 bg-purple-300 rounded-full" />
            <span className="w-1 h-5 bg-sky-300 rounded-full" />
            <span className="w-1 h-7 bg-emerald-300 rounded-full" />
            <span className="w-1 h-4 bg-amber-300 rounded-full" />
            <span className="w-1 h-6 bg-rose-300 rounded-full" />
          </div>
        </div>

        {/* Titre Principal */}
        <div className="space-y-3">
          <h1 className="text-4xl sm:text-5xl font-extrabold text-slate-950 tracking-tight">
            Comment puis-je vous aider aujourd'hui ?
          </h1>

          {/* Badge Langue détectée */}
          <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-slate-200/50 text-slate-800 text-xs font-semibold">
            <Languages className="w-3.5 h-3.5 text-slate-600" />
            <span>Langue détectée : <strong className="font-bold">Détection automatique...</strong></span>
          </div>
        </div>
      </div>

      {/* Grille des Sections : Conversations Récents (Gauche) & Suggestions/Astuce (Droite) */}
      <div className="grid grid-cols-12 gap-6 max-w-5xl mx-auto">
        {/* Colonne Gauche : Conversations Récentes */}
        <div className="col-span-12 lg:col-span-7 bg-white rounded-3xl p-7 border border-slate-200/60 shadow-soft-card space-y-6">
          <div className="flex items-center justify-between">
            <h2 className="text-xl font-extrabold text-slate-950 tracking-tight">
              Conversations Récentes
            </h2>
            <NavLink
              to="/history"
              className="text-xs font-bold text-slate-500 hover:text-slate-900 flex items-center gap-1 transition-colors"
            >
              <span>Voir tout</span>
              <ArrowRight className="w-3.5 h-3.5" />
            </NavLink>
          </div>

          {/* Liste des conversations */}
          <div className="space-y-3">
            {recentConversations.map((item) => {
              const Icon = item.icon;
              return (
                <div
                  key={item.id}
                  className="p-4 rounded-2xl bg-[#F4F3EF] hover:bg-[#EFECE6] transition-colors flex items-start gap-4 cursor-pointer"
                >
                  <div className="w-10 h-10 rounded-full bg-white flex items-center justify-center text-slate-700 shrink-0 shadow-xs">
                    <Icon className="w-4 h-4 text-slate-800" />
                  </div>
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center justify-between">
                      <h3 className="text-sm font-bold text-slate-900 truncate">
                        {item.title}
                      </h3>
                      <span className="text-xs text-slate-400 font-medium">
                        {item.time}
                      </span>
                    </div>
                    <p className="text-xs text-slate-500 italic truncate mt-0.5">
                      {item.snippet}
                    </p>
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        {/* Colonne Droite : SUGGESTIONS & Astuce Pro */}
        <div className="col-span-12 lg:col-span-5 space-y-6">
          {/* Carte SUGGESTIONS */}
          <div className="bg-white rounded-3xl p-6 border border-slate-200/60 shadow-soft-card space-y-4">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400">
              SUGGESTIONS
            </span>

            <div className="flex flex-col gap-2.5">
              {suggestedQueries.map((query, idx) => (
                <button
                  key={idx}
                  type="button"
                  className={`w-full text-left px-4 py-2.5 rounded-2xl text-xs font-semibold border transition-all hover:scale-[1.01] active:scale-[0.99] ${query.bg}`}
                >
                  "{query.text}"
                </button>
              ))}
            </div>
          </div>

          {/* Carte Astuce Pro */}
          <div className="bg-slate-950 rounded-3xl p-7 text-white shadow-lg relative overflow-hidden space-y-2">
            <h3 className="text-xl font-bold tracking-tight text-white">
              Astuce Pro
            </h3>
            <p className="text-xs text-slate-300 leading-relaxed max-w-[85%] font-medium">
              Maintenez la barre d'espace enfoncée pour lancer instantanément l'écoute vocale depuis n'importe quelle page.
            </p>
            <div className="absolute right-3 bottom-3 opacity-15 text-white">
              <Lightbulb className="w-16 h-16" />
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
