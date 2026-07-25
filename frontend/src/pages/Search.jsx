import React from 'react';
import { Search as SearchIcon, Mic, Sliders, Play, Bookmark, FileText, CheckCircle2, Download } from 'lucide-react';

export default function Search() {
  const audioResults = [
    {
      id: 1,
      language: 'Yoruba',
      langBg: 'bg-amber-100/70 text-amber-900',
      matchScore: '98%',
      quote: '"Iye owo isu ni Lagos ti n lo soke lati igba ti ose koja, eyi ni n fa ifura..."',
      translation: 'Traduction : "Le prix de l\'igname à Lagos a augmenté depuis la semaine dernière, entraînant..."',
      duration: '0:42',
      source: 'Actualités Lagos',
    },
    {
      id: 2,
      language: 'Wolof',
      langBg: 'bg-sky-100/70 text-sky-900',
      matchScore: '85%',
      quote: '"Li am solo ci jaayu Lagos tay mooy ni ñu ngi wone ne iye owo isu..."',
      translation: 'Traduction : "L\'élément clé du commerce à Lagos aujourd\'hui montre que les prix de l\'igname sont..."',
      duration: '1:15',
      source: 'Flux Régional',
    },
  ];

  return (
    <div className="space-y-8 animate-fadeIn">
      {/* En-tête de la recherche */}
      <div className="space-y-3">
        <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-slate-400">
          <Mic className="w-3.5 h-3.5 text-slate-400" />
          <span>TRANSCRIPTION ACTIVE</span>
        </div>

        <h1 className="text-3xl font-black text-slate-950 tracking-tight">
          Résultats pour : <span className="italic font-serif font-normal text-slate-800">"Prix du marché à Lagos aujourd'hui"</span>
        </h1>

        <div className="flex items-center gap-3">
          <span className="px-3 py-1 rounded-full bg-sky-100 text-sky-900 font-bold text-xs">
            ● Anglais Détecté
          </span>
          <span className="px-3 py-1 rounded-full bg-emerald-100 text-emerald-900 font-bold text-xs">
            ● 12 correspondances trouvées
          </span>
        </div>
      </div>

      {/* Grille principale : Filtres (Gauche) + Résultats FAISS/RAG (Droite) */}
      <div className="grid grid-cols-12 gap-6">
        {/* Colonne Gauche : FILTRES */}
        <div className="col-span-12 md:col-span-4 lg:col-span-3 bg-white rounded-3xl p-6 border border-slate-200/60 shadow-soft-card space-y-6 self-start">
          <div className="flex items-center justify-between">
            <span className="text-xs font-extrabold uppercase tracking-wider text-slate-900">
              FILTRES
            </span>
            <Sliders className="w-4 h-4 text-slate-500" />
          </div>

          {/* Filtre Langues */}
          <div className="space-y-3">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400">
              LANGUES
            </span>

            <div className="space-y-2.5 text-xs font-semibold text-slate-800">
              <label className="flex items-center justify-between cursor-pointer">
                <span>Yoruba</span>
                <input type="checkbox" defaultChecked className="w-4 h-4 accent-slate-950 rounded" />
              </label>

              <label className="flex items-center justify-between cursor-pointer text-slate-600">
                <span>Hausa</span>
                <input type="checkbox" className="w-4 h-4 accent-slate-950 rounded" />
              </label>

              <label className="flex items-center justify-between cursor-pointer">
                <span>Wolof</span>
                <input type="checkbox" defaultChecked className="w-4 h-4 accent-slate-950 rounded" />
              </label>

              <label className="flex items-center justify-between cursor-pointer text-slate-600">
                <span>Fula</span>
                <input type="checkbox" className="w-4 h-4 accent-slate-950 rounded" />
              </label>

              <label className="flex items-center justify-between cursor-pointer text-slate-600">
                <span>Lingala</span>
                <input type="checkbox" className="w-4 h-4 accent-slate-950 rounded" />
              </label>
            </div>
          </div>

          {/* Slider Pertinence */}
          <div className="space-y-3 pt-2 border-t border-slate-100">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400">
              PERTINENCE
            </span>
            <input type="range" min="0" max="100" defaultValue="75" className="w-full accent-slate-950 h-1 bg-slate-200 rounded-lg appearance-none cursor-pointer" />
            <div className="flex justify-between text-[10px] font-bold text-slate-400">
              <span>Haute Priorité</span>
              <span>Toutes</span>
            </div>
          </div>
        </div>

        {/* Colonne Droite : Cartes de résultats */}
        <div className="col-span-12 md:col-span-8 lg:col-span-9 space-y-6">
          {/* Top 2 audio match cards */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
            {audioResults.map((item) => (
              <div key={item.id} className="bg-white rounded-3xl p-6 border border-slate-200/60 shadow-soft-card space-y-4 flex flex-col justify-between">
                <div className="space-y-3">
                  <div className="flex items-center justify-between">
                    <span className={`px-3 py-1 rounded-full text-xs font-bold ${item.langBg}`}>
                      {item.language}
                    </span>
                    <span className="text-xs font-extrabold text-emerald-600">
                      ⚡ {item.matchScore} de Correspondance
                    </span>
                  </div>

                  <p className="text-base font-bold text-slate-950 italic leading-snug">
                    {item.quote}
                  </p>

                  <p className="text-xs text-slate-500 italic leading-relaxed">
                    {item.translation}
                  </p>
                </div>

                {/* Lecteur audio au bas de la carte */}
                <div className="flex items-center justify-between pt-3 border-t border-slate-100">
                  <div className="flex items-center gap-3">
                    <button className="w-8 h-8 rounded-full bg-indigo-50 text-indigo-700 flex items-center justify-center hover:scale-105 transition-transform">
                      <Play className="w-3.5 h-3.5 fill-current" />
                    </button>
                    <div>
                      <p className="text-xs font-bold text-slate-900">Écouter l'Original</p>
                      <p className="text-[10px] text-slate-400 font-medium">{item.duration} • {item.source}</p>
                    </div>
                  </div>

                  <button className="text-slate-400 hover:text-slate-900 transition-colors">
                    <Bookmark className="w-4 h-4" />
                  </button>
                </div>
              </div>
            ))}
          </div>

          {/* Carte Majeure : Rapport Trimestriel (Maquette 3) */}
          <div className="bg-white rounded-3xl p-7 border border-slate-200/60 shadow-soft-card grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
            <div className="md:col-span-7 space-y-4">
              <div className="flex flex-wrap gap-2">
                <span className="px-2.5 py-0.5 rounded-md bg-slate-100 text-slate-800 text-[10px] font-bold">Anglais</span>
                <span className="px-2.5 py-0.5 rounded-md bg-amber-100 text-amber-900 text-[10px] font-bold">Économie</span>
                <span className="px-2.5 py-0.5 rounded-md bg-emerald-100 text-emerald-900 text-[10px] font-bold flex items-center gap-1">
                  <CheckCircle2 className="w-3 h-3" /> Analyse d'Expert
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
                  Analyse Complète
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
              <p className="text-[10px] font-bold tracking-wider uppercase text-slate-400 mt-2">Analytique du Marché</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
