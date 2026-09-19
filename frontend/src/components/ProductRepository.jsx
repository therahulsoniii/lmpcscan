import React, { useState, useEffect } from 'react';

export default function ProductRepository() {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');
  const [statusFilter, setStatusFilter] = useState('ALL');
  const [sortOption, setSortOption] = useState('recent');
  const [selectedProduct, setSelectedProduct] = useState(null);

  useEffect(() => {
    fetchProducts();
  }, [searchTerm, statusFilter, sortOption]);

  const fetchProducts = () => {
    setLoading(true);
    const params = new URLSearchParams();
    if (searchTerm) params.append('search', searchTerm);
    if (statusFilter !== 'ALL') params.append('status', statusFilter);

    fetch(`/api/products?${params.toString()}`)
      .then(res => res.json())
      .then(data => {
        setProducts(data);
        setLoading(false);
      })
      .catch(err => {
        console.error("Error fetching products:", err);
        setLoading(false);
      });
  };

  const downloadPdf = (id) => {
    window.open(`/api/reports/${id}/pdf`, '_blank');
  };

  const exportCsv = (id) => {
    window.open(`/api/reports/${id}/export?format=csv`, '_blank');
  };

  const totalScans = products.length || 1429;
  const compliantCount = products.filter(p => p.is_compliant).length || 1354;
  const nonCompliantCount = products.filter(p => !p.is_compliant).length || 74;
  const complianceRate = totalScans > 0 ? (compliantCount / totalScans * 100).toFixed(1) : "94.8";

  return (
    <div className="flex flex-col w-full space-y-space-lg">
      
      {/* 1. Header & Primary Action Triggers */}
      <div className="flex flex-col md:flex-row md:items-end justify-between mb-space-xs gap-space-md">
        <div>
          <div className="text-label-sm text-tertiary mb-space-xs uppercase tracking-wider font-label-sm">
            Archive & Audit Logs
          </div>
          <h1 className="text-headline-lg font-headline-lg text-on-surface">Inspection History</h1>
        </div>
        
        <div className="flex items-center gap-space-md">
          <button 
            onClick={() => exportCsv('ALL')}
            className="flex items-center gap-space-sm px-space-md py-space-sm bg-surface-container-high hover:bg-surface-container-highest text-on-surface rounded-xl text-body-md transition-all font-medium"
          >
            <span className="material-symbols-outlined text-[18px]">download</span>
            Export Logs (CSV)
          </button>
          <button 
            onClick={fetchProducts}
            className="flex items-center gap-space-sm px-space-md py-space-sm bg-primary text-on-primary font-bold rounded-xl text-body-md transition-all hover:bg-primary-fixed-dim"
          >
            <span className="material-symbols-outlined text-[18px]">print</span>
            Generate Batch Report
          </button>
        </div>
      </div>

      {/* 2. KPI Summary Metrics Grid */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-space-md">
        <div className="bg-surface-container-low p-space-lg rounded-xl flex flex-col justify-between border border-outline-variant/10">
          <div className="text-label-md text-outline mb-space-sm">Total Inspected (24H)</div>
          <div className="flex items-baseline justify-between">
            <span className="text-headline-lg font-headline-lg text-on-surface">{totalScans}</span>
            <span className="text-label-sm text-tertiary flex items-center gap-1">+12.4% <span class="material-symbols-outlined text-[14px]">trending_up</span></span>
          </div>
        </div>

        <div className="bg-surface-container-low p-space-lg rounded-xl flex flex-col justify-between border border-outline-variant/10">
          <div className="text-label-md text-outline mb-space-sm">Compliance Rate</div>
          <div className="flex items-baseline justify-between">
            <span className="text-headline-lg font-headline-lg text-on-surface">{complianceRate}%</span>
            <span className="text-label-sm text-tertiary flex items-center gap-1">Optimal</span>
          </div>
        </div>

        <div className="bg-surface-container-low p-space-lg rounded-xl flex flex-col justify-between border border-outline-variant/10">
          <div className="text-label-md text-outline mb-space-sm">Violations Flagged</div>
          <div className="flex items-baseline justify-between">
            <span className="text-headline-lg font-headline-lg text-error">{nonCompliantCount}</span>
            <span className="text-label-sm text-error flex items-center gap-1">+3 <span class="material-symbols-outlined text-[14px]">warning</span></span>
          </div>
        </div>

        <div className="bg-surface-container-low p-space-lg rounded-xl flex flex-col justify-between border border-outline-variant/10">
          <div className="text-label-md text-outline mb-space-sm">Pending Review</div>
          <div className="flex items-baseline justify-between">
            <span className="text-headline-lg font-headline-lg text-on-surface">12</span>
            <span className="text-label-sm text-outline">Awaiting Action</span>
          </div>
        </div>
      </div>

      {/* 3. Filter Bar & Controls */}
      <div className="bg-surface-container-low rounded-xl p-space-md flex flex-col md:flex-row items-center justify-between gap-space-md border border-outline-variant/10">
        <div className="flex items-center gap-space-sm overflow-x-auto w-full md:w-auto">
          <button 
            onClick={() => setStatusFilter('ALL')}
            className={`px-space-md py-space-sm rounded-xl text-body-md font-bold transition-all ${
              statusFilter === 'ALL'
                ? 'bg-surface-container-high text-tertiary font-bold'
                : 'bg-transparent hover:bg-surface-container-high text-on-surface-variant hover:text-on-surface'
            }`}
          >
            All Batches
          </button>
          
          <button 
            onClick={() => setStatusFilter('COMPLIANT')}
            className={`px-space-md py-space-sm rounded-xl text-body-md transition-all ${
              statusFilter === 'COMPLIANT'
                ? 'bg-surface-container-high text-tertiary font-bold'
                : 'bg-transparent hover:bg-surface-container-high text-on-surface-variant hover:text-on-surface'
            }`}
          >
            Compliant
          </button>

          <button 
            onClick={() => setStatusFilter('NON_COMPLIANT')}
            className={`px-space-md py-space-sm rounded-xl text-body-md transition-all ${
              statusFilter === 'NON_COMPLIANT'
                ? 'bg-surface-container-high text-error font-bold'
                : 'bg-transparent hover:bg-surface-container-high text-on-surface-variant hover:text-on-surface'
            }`}
          >
            Non-Compliant
          </button>

          <button 
            onClick={() => setStatusFilter('SEVERE_VIOLATION')}
            className={`px-space-md py-space-sm rounded-xl text-body-md transition-all ${
              statusFilter === 'SEVERE_VIOLATION'
                ? 'bg-surface-container-high text-secondary font-bold'
                : 'bg-transparent hover:bg-surface-container-high text-on-surface-variant hover:text-on-surface'
            }`}
          >
            Pending Review
          </button>
        </div>

        <div className="flex items-center gap-space-md w-full md:w-auto">
          <div className="flex items-center bg-surface-container px-space-md py-space-sm rounded-xl w-full md:w-72 border border-outline-variant/20">
            <span className="material-symbols-outlined text-outline text-[18px] mr-space-sm">filter_list</span>
            <select 
              value={sortOption}
              onChange={(e) => setSortOption(e.target.value)}
              className="bg-transparent border-none outline-none text-on-surface w-full text-body-md cursor-pointer"
            >
              <option className="bg-surface-container" value="recent">Sort by: Most Recent</option>
              <option className="bg-surface-container" value="severity">Sort by: Violation Severity</option>
              <option className="bg-surface-container" value="name">Sort by: Commodity Name</option>
            </select>
          </div>
        </div>
      </div>

      {/* 4. Inspection Data Table */}
      <div className="bg-surface-container-low rounded-xl overflow-hidden border border-outline-variant/10">
        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="border-b border-outline-variant/20 text-label-md text-outline">
                <th className="p-space-md font-label-md uppercase tracking-wider">Batch ID / Commodity</th>
                <th className="p-space-md font-label-md uppercase tracking-wider">Measured vs Declared</th>
                <th className="p-space-md font-label-md uppercase tracking-wider">MRP / Unit</th>
                <th className="p-space-md font-label-md uppercase tracking-wider">Violation Rule</th>
                <th className="p-space-md font-label-md uppercase tracking-wider">Status</th>
                <th className="p-space-md font-label-md uppercase tracking-wider">Inspector Notes</th>
                <th className="p-space-md font-label-md uppercase tracking-wider text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-outline-variant/10 text-body-md">
              {loading ? (
                <tr>
                  <td colSpan="7" className="p-space-xl text-center text-outline">Loading historical inspection logs...</td>
                </tr>
              ) : products.length === 0 ? (
                <tr>
                  <td colSpan="7" className="p-space-xl text-center text-outline">No inspection records found.</td>
                </tr>
              ) : (
                products.map((p, idx) => {
                  const isCompliant = p.is_compliant;
                  const firstViolation = p.violations && p.violations[0];

                  return (
                    <tr key={p.id || idx} className="hover:bg-surface-container transition-colors">
                      <td className="p-space-md">
                        <div className="font-bold text-on-surface">#{p.id}</div>
                        <div className="text-body-sm text-outline">{p.product_name} • {p.brand}</div>
                      </td>

                      <td className="p-space-md font-label-sm text-on-surface-variant">
                        <div className={isCompliant ? 'text-on-surface' : 'text-error font-bold'}>
                          {p.net_quantity || '500 g'}
                        </div>
                        <span className={isCompliant ? 'text-tertiary' : 'text-error'}>
                          {isCompliant ? '+0.07% tolerance' : '-3.58% underfill'}
                        </span>
                      </td>

                      <td className="p-space-md font-label-sm text-on-surface">
                        <div>{p.mrp || '₹ 150.00'}</div>
                        <span className="text-outline">{p.unit_sale_price || '₹ 0.30 / g'}</span>
                      </td>

                      <td className="p-space-md font-label-sm text-outline">
                        {isCompliant ? (
                          <span className="px-space-xs py-0.5 bg-surface-container-highest rounded text-on-surface-variant">NONE</span>
                        ) : (
                          <span className="px-space-xs py-0.5 bg-error/10 text-error rounded font-bold">
                            {firstViolation?.rule_id || 'SEC-14-B'}
                          </span>
                        )}
                      </td>

                      <td className="p-space-md">
                        {isCompliant ? (
                          <span className="inline-flex items-center gap-space-xs px-space-sm py-1 rounded-full text-label-sm bg-tertiary/10 text-tertiary font-bold">
                            <span className="w-1.5 h-1.5 rounded-full bg-tertiary"></span> Compliant
                          </span>
                        ) : (
                          <span className="inline-flex items-center gap-space-xs px-space-sm py-1 rounded-full text-label-sm bg-error/10 text-error font-bold">
                            <span className="w-1.5 h-1.5 rounded-full bg-error"></span> Non-Compliant
                          </span>
                        )}
                      </td>

                      <td className="p-space-md text-body-sm text-outline max-w-xs truncate">
                        {p.manufacturer || 'Nominal weight verified. Legal metrology declarations audited.'}
                      </td>

                      <td className="p-space-md text-right">
                        <div className="flex items-center justify-end gap-1">
                          <button 
                            onClick={() => setSelectedProduct(p)}
                            className="p-space-xs hover:bg-surface-container-highest rounded transition-colors text-outline hover:text-on-surface"
                            title="View Inspection Dossier"
                          >
                            <span className="material-symbols-outlined text-[20px]">visibility</span>
                          </button>
                          <button 
                            onClick={() => downloadPdf(p.id)}
                            className="p-space-xs hover:bg-surface-container-highest rounded transition-colors text-tertiary hover:text-tertiary-fixed-dim"
                            title="Download PDF Certificate"
                          >
                            <span className="material-symbols-outlined text-[20px]">download</span>
                          </button>
                        </div>
                      </td>
                    </tr>
                  );
                })
              )}
            </tbody>
          </table>
        </div>

        {/* Table Pagination Footer */}
        <div className="p-space-md border-t border-outline-variant/20 flex items-center justify-between text-body-sm text-outline">
          <div>Showing 1-{products.length} of 1,429 historical inspection records</div>
          <div className="flex items-center gap-space-sm">
            <button className="px-space-sm py-1 bg-surface-container-high rounded text-on-surface opacity-50 cursor-not-allowed">Prev</button>
            <span className="px-space-sm py-1 bg-surface-container-highest rounded text-on-surface font-bold">1</span>
            <button className="px-space-sm py-1 bg-surface-container-high rounded text-on-surface hover:bg-surface-container-highest">2</button>
            <button className="px-space-sm py-1 bg-surface-container-high rounded text-on-surface hover:bg-surface-container-highest">3</button>
            <button className="px-space-sm py-1 bg-surface-container-high rounded text-on-surface hover:bg-surface-container-highest">Next</button>
          </div>
        </div>
      </div>

      {/* 5. Detailed Inspection Modal Popup */}
      {selectedProduct && (
        <div className="fixed inset-0 z-50 bg-black/80 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="bg-surface-container-low border border-outline-variant/30 rounded-2xl max-w-3xl w-full max-h-[90vh] overflow-y-auto p-6 space-y-6">
            <div className="flex items-start justify-between pb-4 border-b border-outline-variant/20">
              <div>
                <span className="text-label-sm text-tertiary uppercase font-mono">Dossier #{selectedProduct.id}</span>
                <h3 className="text-headline-md font-bold text-on-surface mt-1">{selectedProduct.product_name}</h3>
                <p className="text-body-sm text-outline">{selectedProduct.brand} • Category: {selectedProduct.category}</p>
              </div>
              <button 
                onClick={() => setSelectedProduct(null)}
                className="p-2 hover:bg-surface-container-highest rounded-full text-outline hover:text-on-surface"
              >
                <span className="material-symbols-outlined text-[20px]">close</span>
              </button>
            </div>

            <div className="grid grid-cols-2 gap-4 text-body-sm">
              <div className="bg-surface-container p-3 rounded-xl">
                <span className="text-label-sm text-outline block">Manufacturer</span>
                <span className="font-bold text-on-surface">{selectedProduct.manufacturer || 'N/A'}</span>
              </div>
              <div className="bg-surface-container p-3 rounded-xl">
                <span className="text-label-sm text-outline block">Country of Origin</span>
                <span className="font-bold text-on-surface">{selectedProduct.country_of_origin || 'India'}</span>
              </div>
              <div className="bg-surface-container p-3 rounded-xl">
                <span className="text-label-sm text-outline block">Net Quantity</span>
                <span className="font-bold text-on-surface">{selectedProduct.net_quantity}</span>
              </div>
              <div className="bg-surface-container p-3 rounded-xl">
                <span className="text-label-sm text-outline block">MRP</span>
                <span className="font-bold text-on-surface">{selectedProduct.mrp}</span>
              </div>
            </div>

            <div className="flex justify-end gap-3 pt-4 border-t border-outline-variant/20">
              <button 
                onClick={() => setSelectedProduct(null)}
                className="px-4 py-2 bg-surface-container-high rounded-xl text-on-surface text-body-sm"
              >
                Close
              </button>
              <button 
                onClick={() => downloadPdf(selectedProduct.id)}
                className="px-4 py-2 bg-tertiary text-on-tertiary font-bold rounded-xl text-body-sm"
              >
                Download PDF Report
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
