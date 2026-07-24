import React, { useState } from 'react';
import { NavLink } from 'react-router-dom';
import {
  Home,
  Mic,
  History as HistoryIcon,
  Settings,
  Info,
  Menu,
  X,
  Volume2,
  Activity
} from 'lucide-react';

export default function Sidebar() {
  const [isOpen, setIsOpen] = useState(false);

  const navItems = [
    { name: 'Accueil', path: '/', icon: Home },
    { name: 'Transcription', path: '/transcription', icon: Mic },
    { name: 'Historique', path: '/history', icon: HistoryIcon },
    { name: 'Paramètres', path: '/settings', icon: Settings },
    { name: 'À propos', path: '/about', icon: Info },
  ];

  return (
    <>
      {/* Bouton Menu Mobile (Hamburger) */}
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="lg:hidden fixed top-4 left-4 z-50 p-2.5 rounded-xl bg-white border border-slate-200 text-slate-700 shadow-sm hover:bg-slate-50 transition-colors"
        aria-label="Basculer le menu"
      >
        {isOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
      </button>

      {/* Overlay Sombre pour Mobile */}
      {isOpen && (
        <div
          onClick={() => setIsOpen(false)}
          className="lg:hidden fixed inset-0 bg-slate-900/40 backdrop-blur-sm z-40"
        />
      )}

      {/* Barre Latérale principale */}
      <aside
        className={`fixed lg:static top-0 left-0 h-full w-64 bg-white border-r border-slate-200/80 z-40 flex flex-col justify-between transition-transform duration-300 ease-in-out ${
          isOpen ? 'translate-x-0' : '-translate-x-full lg:translate-x-0'
        }`}
      >
        <div className="p-6">
          {/* Header & Logo Kasa */}
          <div className="flex items-center gap-3 pb-6 border-b border-slate-100">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-kasa-700 to-kasa-500 flex items-center justify-center text-white shadow-md shadow-kasa-500/20">
              <Volume2 className="w-6 h-6" />
            </div>
            <div>
              <h1 className="text-xl font-bold text-slate-900 tracking-tight">Kasa</h1>
              <p className="text-xs font-medium text-slate-500">Assistant Vocal IA</p>
            </div>
          </div>

          {/* Liens de Navigation */}
          <nav className="mt-6 space-y-1.5">
            {navItems.map((item) => {
              const Icon = item.icon;
              return (
                <NavLink
                  key={item.path}
                  to={item.path}
                  onClick={() => setIsOpen(false)}
                  className={({ isActive }) =>
                    `flex items-center gap-3 px-4 py-3 rounded-xl text-sm font-medium transition-all duration-200 ${
                      isActive
                        ? 'bg-kasa-50 text-kasa-700 font-semibold shadow-sm border border-kasa-100'
                        : 'text-slate-600 hover:bg-slate-50 hover:text-slate-900'
                    }`
                  }
                >
                  {({ isActive }) => (
                    <>
                      <Icon className={`w-5 h-5 ${isActive ? 'text-kasa-600' : 'text-slate-400'}`} />
                      <span>{item.name}</span>
                    </>
                  )}
                </NavLink>
              );
            })}
          </nav>
        </div>

        {/* Indicateur de Statut Système dans la Sidebar */}
        <div className="p-4 m-4 rounded-xl bg-slate-50 border border-slate-200/60">
          <div className="flex items-center gap-2 mb-1">
            <Activity className="w-4 h-4 text-emerald-500 animate-pulse" />
            <span className="text-xs font-semibold text-slate-700">Moteur Backend API</span>
          </div>
          <p className="text-xs text-slate-500">FastAPI & LangID actifs</p>
          <div className="mt-2 text-[10px] uppercase tracking-wider font-semibold text-emerald-600 bg-emerald-50 px-2 py-0.5 rounded-full inline-block">
            Système opérationnel
          </div>
        </div>
      </aside>
    </>
  );
}
