import React, { useState } from 'react';
import LabelScanner from './components/LabelScanner';
import Dashboard from './components/Dashboard';
import ProductRepository from './components/ProductRepository';
import LegalReference from './components/LegalReference';

export default function App() {
  const [activeTab, setActiveTab] = useState('inspection-history');
  const [userRole, setUserRole] = useState('Inspector');
  const [lastScan, setLastScan] = useState(null);

  const handleTabChange = (tabName) => {
    setActiveTab(tabName);
    trackEvent('navigated_tab', { tab: tabName });
  };

  return (
    <div className="bg-surface font-body-md text-on-surface min-h-screen">
      
      {/* 1. Left Fixed Sidebar (w-72 bg-surface-container-lowest) */}
      <aside className="fixed left-0 top-0 h-full w-72 bg-surface-container-lowest z-50 flex flex-col pt-space-xl pb-space-lg">
        {/* Brand Logo & Name */}
        <div className="px-space-lg mb-space-lg flex items-center gap-space-sm">
          <span className="material-symbols-outlined text-tertiary text-[28px]">verified</span>
          <span className="text-headline-sm font-headline-sm tracking-tight text-on-surface uppercase">Metrology OS</span>
        </div>

        {/* Sidebar Nav Links */}
        <nav className="flex-1 px-space-md space-y-space-xs overflow-y-auto">
          <a
            onClick={() => handleTabChange('dashboard')}
            className={`flex items-center px-space-md py-space-sm rounded-xl cursor-pointer transition-all ${
              activeTab === 'dashboard'
                ? 'bg-surface-container-high text-tertiary font-bold'
                : 'text-on-surface-variant hover:bg-surface-container-high hover:text-on-surface'
            }`}
          >
            <span className="material-symbols-outlined mr-space-md text-[20px]">dashboard</span>
            Dashboard
          </a>

          <a
            onClick={() => handleTabChange('scan-and-validate')}
            className={`flex items-center px-space-md py-space-sm rounded-xl cursor-pointer transition-all ${
              activeTab === 'scan-and-validate'
                ? 'bg-surface-container-high text-tertiary font-bold'
                : 'text-on-surface-variant hover:bg-surface-container-high hover:text-on-surface'
            }`}
          >
            <span className="material-symbols-outlined mr-space-md text-[20px]">qr_code_scanner</span>
            Scan & Validate
          </a>

          <a
            onClick={() => handleTabChange('inspection-history')}
            className={`flex items-center px-space-md py-space-sm rounded-xl cursor-pointer transition-all ${
              activeTab === 'inspection-history'
                ? 'bg-surface-container-high text-tertiary font-bold'
                : 'text-on-surface-variant hover:bg-surface-container-high hover:text-on-surface'
            }`}
          >
            <span className="material-symbols-outlined mr-space-md text-[20px]">history</span>
            Inspection History
          </a>

          <a
            onClick={() => handleTabChange('reports-and-analytics')}
            className={`flex items-center px-space-md py-space-sm rounded-xl cursor-pointer transition-all ${
              activeTab === 'reports-and-analytics'
                ? 'bg-surface-container-high text-tertiary font-bold'
                : 'text-on-surface-variant hover:bg-surface-container-high hover:text-on-surface'
            }`}
          >
            <span className="material-symbols-outlined mr-space-md text-[20px]">analytics</span>
            Act & Rules Guide
          </a>
        </nav>

        {/* System Active Badge Footer */}
        <div className="px-space-lg pt-space-md border-t border-outline-variant/20">
          <div className="flex items-center gap-space-sm text-label-md text-outline">
            <span className="w-2 h-2 rounded-full bg-tertiary animate-pulse"></span>
            <span>System Active • PCR 2011</span>
          </div>
        </div>
      </aside>

      {/* 2. Top Header Bar (left-72 right-0 h-20 bg-surface/80) */}
      <div className="pl-72">
        <header className="fixed top-0 left-72 right-0 h-20 bg-surface/80 backdrop-blur-xl z-40 flex items-center justify-between px-space-xl border-b border-outline-variant/10">
          
          {/* Search Box */}
          <div className="flex items-center flex-1 max-w-md bg-surface-container-low rounded-xl px-space-md py-space-sm border border-outline-variant/30">
            <span className="material-symbols-outlined text-outline mr-space-sm text-[20px]">search</span>
            <input 
              className="bg-transparent border-none outline-none text-on-surface w-full placeholder:text-outline text-body-md" 
              placeholder="Search commodities, batches, or inspection IDs..." 
              type="text"
            />
          </div>

          {/* Officer Avatar & Notifications */}
          <div className="flex items-center gap-space-lg">
            <button className="relative p-space-xs text-on-surface-variant hover:text-on-surface transition-colors">
              <span className="material-symbols-outlined text-[22px]">notifications</span>
              <span className="absolute top-0 right-0 w-2 h-2 rounded-full bg-tertiary"></span>
            </button>
            <div className="flex items-center gap-space-sm pl-space-md border-l border-outline-variant/30">
              <div className="w-8 h-8 rounded-full bg-primary flex items-center justify-center text-on-primary font-bold text-xs">
                JV
              </div>
              <div className="hidden md:block">
                <div className="text-body-sm font-bold text-on-surface">Officer J. Vance</div>
                <div className="text-label-sm text-outline">Badge #4092</div>
              </div>
            </div>
          </div>
        </header>

        {/* 3. Main Content Workspace */}
        <main className="relative pt-20 min-h-screen bg-surface px-space-xl py-space-xl">
          {activeTab === 'dashboard' && <Dashboard />}
          {activeTab === 'scan-and-validate' && <LabelScanner onScanComplete={setLastScan} userRole={userRole} />}
          {activeTab === 'inspection-history' && <ProductRepository />}
          {activeTab === 'reports-and-analytics' && <LegalReference />}
        </main>
      </div>
    </div>
  );
}
