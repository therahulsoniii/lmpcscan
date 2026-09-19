import React, { useState } from 'react';

export default function LabelScanner({ onScanComplete, userRole }) {
  const [loading, setLoading] = useState(false);
  const [customFile, setCustomFile] = useState(null);
  const [previewUrl, setPreviewUrl] = useState('https://lh3.googleusercontent.com/aida-public/AB6AXuCHi7x2U4JVAIf1jkCExEmpdT8KSxzaQi_T343MeLOvuZYKWYDoiPUcl8QXbLdQ_oabPxtmx3QvAzGqTVx7XpJcdYaXr9j_sMW91Lv2V9ldhtVWl8wElSvUkeojHUHrZu2j-sQBGdWE4TxQOkega23MmAue48aakqTkZzIM15hdX2wwn7DjMAR1tgGdBXj5CtT4lqx_hxdyVToKhlC8PNDNwlTigHAg4QaUVsCLUxmceg8N3mYapRsmwA');
  const [scanResult, setScanResult] = useState({
    id: "MET-8942-X",
    product_name: "Aura Glow Serum 250ml",
    brand: "Aura Labs",
    category: "Cosmetics & Healthcare",
    manufacturer: "Aura Labs Pvt. Ltd., Sector 4, IMT Manesar, Haryana - 122050",
    net_quantity: "250 ml (±2%)",
    mrp: "₹1,499.00",
    mfg_date: "06/2024",
    unit_sale_price: "₹ 6.00 / ml",
    is_compliant: true,
    compliance_score: 98.4,
    pdp_area_sq_cm: 120.0,
    total_rules: 9,
    failed_rules: 0
  });

  const handleFileUpload = (e) => {
    const file = e.target.files[0];
    if (file) {
      setCustomFile(file);
      setPreviewUrl(URL.createObjectURL(file));
      runScan(file);
    }
  };

  const runScan = async (file) => {
    setLoading(true);

    try {
      const formData = new FormData();
      formData.append('pdp_area_sq_cm', 120);
      if (file) formData.append('file', file);

      const res = await fetch('/api/scan', {
        method: 'POST',
        body: formData,
      });

      if (!res.ok) throw new Error(`HTTP error! status: ${res.status}`);
      const data = await res.json();
      setScanResult(data);
      if (onScanComplete) onScanComplete(data);
    } catch (err) {
      console.error("Scan failed:", err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col w-full space-y-space-lg">
      
      {/* Top Status Notification Banner */}
      <div className="flex items-center justify-between bg-surface-container-low px-space-lg py-space-md rounded-xl border border-outline-variant/20">
        <div className="flex items-center gap-space-md">
          <span className="w-3 h-3 rounded-full bg-tertiary animate-pulse"></span>
          <div>
            <div className="text-body-md font-bold text-on-surface">Optical Metrology Inspection Feed Active</div>
            <div className="text-label-sm text-outline">Connected to Sensor Array #04-B (4K Resolution, 60fps) • PCR 2011 Rules</div>
          </div>
        </div>
        
        <div className="flex items-center gap-space-md">
          <div className="flex items-center gap-space-sm bg-surface px-space-md py-space-xs rounded-lg border border-outline-variant/20">
            <span className="material-symbols-outlined text-tertiary text-[18px]">speed</span>
            <span className="text-label-md font-label-md text-on-surface">Latency: 12ms</span>
          </div>
          <button 
            onClick={() => runScan(customFile)}
            className="bg-tertiary text-on-tertiary px-space-md py-space-sm rounded-xl font-bold text-body-sm hover:brightness-110 transition-all flex items-center gap-space-xs"
          >
            <span className="material-symbols-outlined text-[18px]">bolt</span>
            Calibrate Sensor
          </button>
        </div>
      </div>

      {/* Main Split Workspace Layout (12 Cols) */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-space-lg w-full">
        
        {/* LEFT SIDE: AI Live Camera Viewfinder (7 Cols) */}
        <div className="lg:col-span-7 flex flex-col gap-space-md">
          <div className="relative bg-surface-container-lowest rounded-xl overflow-hidden shadow-xl border border-outline-variant/20 group">
            
            {/* Camera Feed Background Canvas */}
            <div 
              className="w-full h-[520px] bg-cover bg-center relative flex items-center justify-center"
              style={{ backgroundImage: `url('${previewUrl}')` }}
            >
              {/* Scan Grid Overlay */}
              <div className="absolute inset-0 bg-[linear-gradient(to_right,#1f2029_1px,transparent_1px),linear-gradient(to_bottom,#1f2029_1px,transparent_1px)] bg-[size:4rem_4rem] [mask-image:radial-gradient(ellipse_60%_50%_at_50%_50%,#000_70%,transparent_100%)] opacity-30"></div>

              {/* Active Bounding Box 1: MRP */}
              <div className="absolute top-[28%] left-[35%] w-[180px] h-[50px] border-2 border-tertiary rounded flex flex-col justify-between p-1 bg-tertiary/10 backdrop-blur-[2px] transition-all z-20">
                <div className="flex justify-between items-center text-[10px] font-label-sm text-tertiary bg-black/80 px-1 rounded">
                  <span>MRP DETECTED</span>
                  <span>99.4%</span>
                </div>
                <div className="absolute -bottom-6 left-0 text-[10px] text-tertiary font-label-sm whitespace-nowrap bg-black/90 px-1 py-0.5 rounded border border-tertiary/40">
                  {scanResult?.mrp || '₹1,499.00 (Incl. of all taxes)'}
                </div>
              </div>

              {/* Active Bounding Box 2: Net Quantity */}
              <div className="absolute top-[48%] left-[42%] w-[140px] h-[40px] border-2 border-tertiary rounded flex flex-col justify-between p-1 bg-tertiary/10 backdrop-blur-[2px] z-20">
                <div className="flex justify-between items-center text-[10px] font-label-sm text-tertiary bg-black/80 px-1 rounded">
                  <span>NET QTY</span>
                  <span>98.1%</span>
                </div>
                <div className="absolute -bottom-6 left-0 text-[10px] text-tertiary font-label-sm whitespace-nowrap bg-black/90 px-1 py-0.5 rounded border border-tertiary/40">
                  {scanResult?.net_quantity || 'Net Volume: 250ml'}
                </div>
              </div>

              {/* Active Bounding Box 3: Manufacturer Info */}
              <div className="absolute top-[62%] left-[28%] w-[240px] h-[70px] border-2 border-tertiary rounded flex flex-col justify-between p-1 bg-tertiary/10 backdrop-blur-[2px] z-20">
                <div className="flex justify-between items-center text-[10px] font-label-sm text-tertiary bg-black/80 px-1 rounded">
                  <span>MFG & ADDRESS</span>
                  <span>96.8%</span>
                </div>
                <div className="absolute -bottom-6 left-0 text-[10px] text-tertiary font-label-sm whitespace-nowrap bg-black/90 px-1 py-0.5 rounded border border-tertiary/40">
                  {scanResult?.manufacturer || 'Aura Labs Pvt. Ltd., Sec-4, IMT Manesar'}
                </div>
              </div>

              {/* Viewfinder HUD Overlay Elements */}
              <div className="absolute top-4 left-4 flex items-center gap-space-sm bg-black/70 backdrop-blur-md px-space-md py-space-xs rounded-lg border border-outline-variant/30">
                <span className="w-2 h-2 rounded-full bg-error animate-ping"></span>
                <span className="text-label-sm text-on-surface font-label-md">LIVE OPTICAL STREAM</span>
              </div>

              <div className="absolute bottom-4 right-4 flex items-center gap-space-sm bg-black/70 backdrop-blur-md px-space-md py-space-xs rounded-lg border border-outline-variant/30">
                <span className="material-symbols-outlined text-tertiary text-[16px]">hdr_auto</span>
                <span className="text-label-sm text-on-surface font-label-md">Auto-Focus Locked</span>
              </div>
            </div>

            {/* Camera Controls Bar */}
            <div className="p-space-md bg-surface-container-low flex items-center justify-between border-t border-outline-variant/20">
              <div className="flex items-center gap-space-md">
                <label className="bg-surface-container-high hover:bg-surface-bright text-on-surface px-space-md py-space-sm rounded-xl text-body-sm font-bold transition-all flex items-center gap-space-xs cursor-pointer">
                  <span className="material-symbols-outlined text-[18px]">camera</span>
                  Capture Frame
                  <input type="file" accept="image/*" capture="environment" onChange={handleFileUpload} className="hidden" />
                </label>

                <label className="bg-surface-container-high hover:bg-surface-bright text-on-surface px-space-md py-space-sm rounded-xl text-body-sm font-bold transition-all flex items-center gap-space-xs cursor-pointer">
                  <span className="material-symbols-outlined text-[18px]">upload</span>
                  Upload Image
                  <input type="file" accept="image/*" onChange={handleFileUpload} className="hidden" />
                </label>
              </div>

              <div className="flex items-center gap-space-sm">
                <span className="text-label-sm text-outline">OCR Confidence Threshold:</span>
                <span className="text-label-md text-tertiary font-bold">95.0%</span>
              </div>
            </div>
          </div>

          {/* Live Confidence Meters Bar */}
          <div className="grid grid-cols-3 gap-space-md">
            <div className="bg-surface-container-low p-space-md rounded-xl flex flex-col gap-space-xs border border-outline-variant/20">
              <div className="flex justify-between text-body-sm">
                <span className="text-outline">MRP Detection</span>
                <span className="text-tertiary font-bold">99.4%</span>
              </div>
              <div className="w-full bg-surface-container-highest h-2 rounded-full overflow-hidden">
                <div className="bg-tertiary h-full rounded-full w-[99.4%]"></div>
              </div>
            </div>

            <div className="bg-surface-container-low p-space-md rounded-xl flex flex-col gap-space-xs border border-outline-variant/20">
              <div className="flex justify-between text-body-sm">
                <span className="text-outline">Net Quantity</span>
                <span className="text-tertiary font-bold">98.1%</span>
              </div>
              <div className="w-full bg-surface-container-highest h-2 rounded-full overflow-hidden">
                <div className="bg-tertiary h-full rounded-full w-[98.1%]"></div>
              </div>
            </div>

            <div className="bg-surface-container-low p-space-md rounded-xl flex flex-col gap-space-xs border border-outline-variant/20">
              <div className="flex justify-between text-body-sm">
                <span className="text-outline">Manufacturer Data</span>
                <span className="text-tertiary font-bold">96.8%</span>
              </div>
              <div className="w-full bg-surface-container-highest h-2 rounded-full overflow-hidden">
                <div className="bg-tertiary h-full rounded-full w-[96.8%]"></div>
              </div>
            </div>
          </div>
        </div>

        {/* RIGHT SIDE: Statutory Validation & Last Scanned Details (5 Cols) */}
        <div className="lg:col-span-5 flex flex-col gap-space-lg">
          
          {/* Statutory Rule Validation Checklist */}
          <div className="bg-surface-container-low rounded-xl p-space-lg flex flex-col gap-space-md border border-outline-variant/20">
            <div className="flex items-center justify-between pb-space-sm border-b border-outline-variant/20">
              <div className="flex items-center gap-space-sm">
                <span className="material-symbols-outlined text-tertiary text-[20px]">rule</span>
                <h3 className="text-headline-sm font-headline-sm text-on-surface">Statutory Compliance</h3>
              </div>
              <span className="bg-tertiary/10 text-tertiary px-space-sm py-space-xs rounded text-label-sm font-bold">
                {scanResult?.is_compliant ? 'ALL RULES PASSED' : 'VIOLATION DETECTED'}
              </span>
            </div>

            <div className="flex flex-col gap-space-sm">
              {/* Rule 6 */}
              <div className="flex items-center justify-between p-space-sm bg-surface rounded-lg border border-outline-variant/10">
                <div className="flex items-center gap-space-md">
                  <span className="material-symbols-outlined text-tertiary text-[20px]">check_circle</span>
                  <div>
                    <div className="text-body-md font-bold text-on-surface">Rule 6: Name & Address</div>
                    <div className="text-body-sm text-outline">Manufacturer identity verified against registry</div>
                  </div>
                </div>
                <span className="text-label-sm text-tertiary font-bold">VALID</span>
              </div>

              {/* Rule 10 */}
              <div className="flex items-center justify-between p-space-sm bg-surface rounded-lg border border-outline-variant/10">
                <div className="flex items-center gap-space-md">
                  <span className="material-symbols-outlined text-tertiary text-[20px]">check_circle</span>
                  <div>
                    <div className="text-body-md font-bold text-on-surface">Rule 10: Net Quantity</div>
                    <div className="text-body-sm text-outline">Declared volume matches standard metric units</div>
                  </div>
                </div>
                <span className="text-label-sm text-tertiary font-bold">VALID</span>
              </div>

              {/* Rule 12 */}
              <div className="flex items-center justify-between p-space-sm bg-surface rounded-lg border border-outline-variant/10">
                <div className="flex items-center gap-space-md">
                  <span className="material-symbols-outlined text-tertiary text-[20px]">check_circle</span>
                  <div>
                    <div className="text-body-md font-bold text-on-surface">Rule 12: MRP Mismatch</div>
                    <div className="text-body-sm text-outline">No tampering or price sticker overlay detected</div>
                  </div>
                </div>
                <span className="text-label-sm text-tertiary font-bold">VALID</span>
              </div>

              {/* Rule 18 */}
              <div className="flex items-center justify-between p-space-sm bg-surface rounded-lg border border-outline-variant/10">
                <div className="flex items-center gap-space-md">
                  <span className="material-symbols-outlined text-tertiary text-[20px]">check_circle</span>
                  <div>
                    <div className="text-body-md font-bold text-on-surface">Rule 18: Font Size</div>
                    <div className="text-body-sm text-outline">Minimum 2mm height requirement met (2.4mm measured)</div>
                  </div>
                </div>
                <span className="text-label-sm text-tertiary font-bold">VALID</span>
              </div>
            </div>

            <div className="pt-space-sm">
              <button className="w-full bg-primary text-on-primary py-space-md rounded-xl font-bold text-body-md hover:brightness-110 transition-all flex items-center justify-center gap-space-sm">
                <span className="material-symbols-outlined text-[20px]">verified</span>
                Commit Batch Inspection Result
              </button>
            </div>
          </div>

          {/* Last Scanned Commodity Details Card */}
          <div className="bg-surface-container-low rounded-xl p-space-lg flex flex-col gap-space-md border border-outline-variant/20">
            <div className="flex items-center justify-between pb-space-sm border-b border-outline-variant/20">
              <div className="flex items-center gap-space-sm">
                <span className="material-symbols-outlined text-outline text-[20px]">inventory_2</span>
                <h3 className="text-headline-sm font-headline-sm text-on-surface">Last Scanned Commodity</h3>
              </div>
              <span className="text-label-sm text-outline font-label-md">ID: #{scanResult?.id || 'MET-8942-X'}</span>
            </div>

            <div className="grid grid-cols-2 gap-space-md">
              <div className="bg-surface p-space-sm rounded-lg border border-outline-variant/10">
                <div className="text-label-sm text-outline">Commodity Name</div>
                <div className="text-body-md font-bold text-on-surface mt-space-xs">{scanResult?.product_name || 'Aura Glow Serum 250ml'}</div>
              </div>
              <div className="bg-surface p-space-sm rounded-lg border border-outline-variant/10">
                <div className="text-label-sm text-outline">Batch Code</div>
                <div className="text-body-md font-bold text-on-surface mt-space-xs font-label-md">LOT-2023-99B</div>
              </div>
              <div className="bg-surface p-space-sm rounded-lg border border-outline-variant/10">
                <div className="text-label-sm text-outline">Declared MRP</div>
                <div className="text-body-md font-bold text-tertiary mt-space-xs font-label-md">{scanResult?.mrp || '₹1,499.00'}</div>
              </div>
              <div className="bg-surface p-space-sm rounded-lg border border-outline-variant/10">
                <div className="text-label-sm text-outline">Net Contents</div>
                <div className="text-body-md font-bold text-on-surface mt-space-xs font-label-md">{scanResult?.net_quantity || '250 ml (±2%)'}</div>
              </div>
            </div>

            <div className="bg-surface p-space-md rounded-lg flex flex-col gap-space-xs border border-outline-variant/10">
              <div className="text-label-sm text-outline">Manufacturer Details</div>
              <div className="text-body-sm text-on-surface">{scanResult?.manufacturer || 'Aura Labs Pvt. Ltd., Sector 4, IMT Manesar, Haryana - 122050'}</div>
            </div>
          </div>
        </div>

      </div>
    </div>
  );
}
