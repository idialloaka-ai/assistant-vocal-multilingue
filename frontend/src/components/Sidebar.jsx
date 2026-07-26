import React, { useState, useEffect } from 'react';
import { NavLink } from 'react-router-dom';
import {
  Mic,
  History as HistoryIcon,
  Search as SearchIcon,
  BarChart3,
  HelpCircle,
  Settings as SettingsIcon,
  Menu,
  X,
  SlidersHorizontal,
  Activity
} from 'lucide-react';
import { apiService } from '../services/api';

export default function Sidebar() {
  const [isOpen, setIsOpen] = useState(false);
  const [apiStatus, setApiStatus] = useState('checking');

  useEffect(() => {
    let isMounted = true;
    async function verifyHealth() {
      const data = await apiService.checkHealth();
      if (isMounted) {
        if (data && data.status === 'healthy') {
          setApiStatus('online');
        } else {
          setApiStatus('offline');
        }
      }
    }
    verifyHealth();
    const interval = setInterval(verifyHealth, 15000);
    return () => {
      isMounted = false;
      clearInterval(interval);
    };
  }, []);

  const mainNavItems = [
    { name: 'Assistant', path: '/', icon: Mic },
    { name: 'Historique', path: '/history', icon: HistoryIcon },
    { name: 'Recherche', path: '/search', icon: SearchIcon },
    { name: 'Statistiques', path: '/analytics', icon: BarChart3 },
  ];

  const secondaryNavItems = [
    { name: 'Aide & À propos', path: '/about', icon: HelpCircle },
    { name: 'Paramètres', path: '/settings', icon: SettingsIcon },
  ];

  return (
    <>
      {/* Bouton Menu Mobile (Hamburger) */}
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="lg:hidden fixed top-4 left-4 z-50 p-2.5 rounded-xl bg-white border border-slate-200 text-slate-800 shadow-md hover:bg-slate-50 transition-colors"
        aria-label="Basculer le menu"
      >
        {isOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
      </button>

      {/* Overlay Sombre pour Mobile */}
      {isOpen && (
        <div
          onClick={() => setIsOpen(false)}
          className="lg:hidden fixed inset-0 bg-slate-900/30 backdrop-blur-xs z-40"
        />
      )}

      {/* Sidebar principale */}
      <aside
        className={`fixed lg:static top-0 left-0 h-full w-64 bg-kasa-sidebar z-40 flex flex-col justify-between p-6 transition-transform duration-300 ease-in-out border-r border-slate-200/50 ${
          isOpen ? 'translate-x-0' : '-translate-x-full lg:translate-x-0'
        }`}
      >
        <div className="space-y-6">
          {/* Logo Kasa Header */}
          <div className="flex items-center gap-3">
            <div className="w-9 h-9 rounded-xl bg-slate-950 flex items-center justify-center text-white shadow-sm">
              <SlidersHorizontal className="w-5 h-5 rotate-90" />
            </div>
            <div>
              <h1 className="text-xl font-bold text-slate-950 tracking-tight leading-none">
                Kasa
              </h1>
              <p className="text-[11px] font-medium text-slate-500 mt-1">
                IA Vocale Multilingue
              </p>
            </div>
          </div>

          {/* Navigation Principale */}
          <nav className="space-y-1.5 pt-2">
            {mainNavItems.map((item) => {
              const Icon = item.icon;
              return (
                <NavLink
                  key={item.path}
                  to={item.path}
                  onClick={() => setIsOpen(false)}
                  className={({ isActive }) =>
                    `flex items-center gap-3.5 px-4 py-3 rounded-2xl text-sm font-medium transition-all duration-200 ${
                      isActive
                        ? 'bg-kasa-purple text-slate-950 font-semibold shadow-xs'
                        : 'text-slate-600 hover:bg-white/60 hover:text-slate-900'
                    }`
                  }
                >
                  {({ isActive }) => (
                    <>
                      <Icon className={`w-4 h-4 ${isActive ? 'text-slate-950' : 'text-slate-500'}`} />
                      <span>{item.name}</span>
                    </>
                  )}
                </NavLink>
              );
            })}
          </nav>
        </div>

        {/* Section Bas de Sidebar */}
        <div className="space-y-5">
          {/* Badge de Statut de Connexion API Backend */}
          <div className="p-3.5 rounded-2xl bg-white/70 border border-slate-200/60 shadow-xs space-y-1">
            <div className="flex items-center justify-between">
              <span className="text-[10px] font-bold uppercase tracking-wider text-slate-500 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-slate-400" />
                Moteur Backend API
              </span>
              <span className={`w-2 h-2 rounded-full ${
                apiStatus === 'online' ? 'bg-emerald-500 animate-pulse' : 'bg-rose-500'
              }`} />
            </div>
            <p className="text-[11px] font-bold text-slate-900">
              {apiStatus === 'online' ? 'API Connectée (FastAPI)' : 'API Hors Ligne (Déconnecté)'}
            </p>
          </div>

          {/* Navigation Secondaire (Aide, Paramètres) */}
          <nav className="space-y-1">
            {secondaryNavItems.map((item) => {
              const Icon = item.icon;
              return (
                <NavLink
                  key={item.path}
                  to={item.path}
                  onClick={() => setIsOpen(false)}
                  className={({ isActive }) =>
                    `flex items-center gap-3.5 px-4 py-2 rounded-2xl text-xs font-medium transition-all duration-200 ${
                      isActive
                        ? 'bg-kasa-purple text-slate-950 font-semibold'
                        : 'text-slate-600 hover:bg-white/60 hover:text-slate-900'
                    }`
                  }
                >
                  <Icon className="w-4 h-4 text-slate-500" />
                  <span>{item.name}</span>
                </NavLink>
              );
            })}
          </nav>

          {/* Bouton Noir "Démarrer une conversation" */}
          <NavLink
            to="/transcription"
            onClick={() => setIsOpen(false)}
            className="w-full py-3 px-4 rounded-full bg-slate-950 hover:bg-slate-800 text-white font-medium text-xs tracking-wide shadow-sm flex items-center justify-center gap-2 transition-all active:scale-95 text-center"
          >
            <span>Démarrer une conversation</span>
          </NavLink>

          {/* Profil utilisateur (Amara Koné) */}
          <div className="flex items-center gap-3 pt-2 border-t border-slate-300/40">
            <div className="w-8 h-8 rounded-full bg-slate-300 flex items-center justify-center text-slate-700 font-bold text-xs overflow-hidden">
              <img
                src="https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=120&q=80"
                alt="Amara Koné"
                className="w-full h-full object-cover"
                onError={(e) => {
                  e.target.style.display = 'none';
                }}
              />
              AK
            </div>
            <div className="text-left leading-tight">
              <p className="text-xs font-semibold text-slate-900">Amara Koné</p>
              <p className="text-[10px] text-slate-500">Chercheur Principal</p>
            </div>
          </div>
        </div>
      </aside>
    </>
  );
}
