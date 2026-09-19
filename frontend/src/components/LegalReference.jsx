import React from 'react';
import { Scale, BookOpen, AlertTriangle, ShieldCheck, Info, Zap } from 'lucide-react';

export default function LegalReference() {
  return (
    <div className="space-y-6">
      {/* Top Banner */}
      <div className="sarvam-card p-6 border border-sarvamborder shadow-card-subtle">
        <div className="flex items-center gap-2">
          <span className="bg-amber-500/10 text-amber-400 font-semibold text-xs px-2.5 py-1 rounded-full border border-amber-500/30">
            STATUTORY ACT & RULES
          </span>
          <h2 className="text-xl font-bold text-white tracking-tight">
            Legal Metrology Act, 2009 & PCR 2011 Reference
          </h2>
        </div>
        <p className="text-slate-400 text-xs font-medium mt-1">
          Prescription of mandatory declarations, font heights, and penalty clauses under Legal Metrology Rules.
        </p>
      </div>

      {/* Mandatory Declarations (Rule 6) Summary */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="sarvam-card p-6 border border-sarvamborder">
          <h3 className="font-bold text-white text-sm mb-4 flex items-center gap-2">
            <ShieldCheck className="w-4 h-4 text-emerald-400" />
            Mandatory Declarations on Packaging (Rule 6)
          </h3>

          <ul className="space-y-3 text-xs text-slate-300">
            <li className="p-3.5 bg-sarvambg rounded-xl border border-sarvamborder">
              <strong className="text-amber-400 font-semibold block text-sm mb-0.5">Rule 6(1)(a) — Manufacturer / Packer Details</strong>
              Name and complete registered postal address of manufacturer, packer, or importer (including street, city, state, and 6-digit PIN code).
            </li>
            <li className="p-3.5 bg-sarvambg rounded-xl border border-sarvamborder">
              <strong className="text-amber-400 font-semibold block text-sm mb-0.5">Rule 6(1)(aa) — Country of Origin</strong>
              Mandatory declaration of Country of Origin for imported commodities and e-commerce product detail pages.
            </li>
            <li className="p-3.5 bg-sarvambg rounded-xl border border-sarvamborder">
              <strong className="text-amber-400 font-semibold block text-sm mb-0.5">Rule 6(1)(b) — Generic / Common Name</strong>
              The common or generic name of the commodity contained in the package must be prominently printed.
            </li>
            <li className="p-3.5 bg-sarvambg rounded-xl border border-sarvamborder">
              <strong className="text-amber-400 font-semibold block text-sm mb-0.5">Rule 6(1)(c) — Prescribed SI Net Quantity Units</strong>
              Must use standard SI symbols (<code className="text-emerald-400 font-mono font-bold text-xs bg-sarvamcard px-1.5 py-0.5 rounded border border-sarvamborder">g, kg, ml, l or L, m, cm, N</code>). Strictly prohibits non-standard symbols like <code className="text-rose-400 font-mono font-bold text-xs bg-sarvamcard px-1.5 py-0.5 rounded border border-sarvamborder">gms, KG, Ltr, ML</code>.
            </li>
          </ul>
        </div>

        <div className="sarvam-card p-6 border border-sarvamborder">
          <h3 className="font-bold text-white text-sm mb-4 flex items-center gap-2">
            <AlertTriangle className="w-4 h-4 text-amber-400" />
            MRP, Taxes & Consumer Grievance Rules
          </h3>

          <ul className="space-y-3 text-xs text-slate-300">
            <li className="p-3.5 bg-sarvambg rounded-xl border border-sarvamborder">
              <strong className="text-amber-400 font-semibold block text-sm mb-0.5">Rule 6(1)(d) — Maximum Retail Price (MRP)</strong>
              Must state <code className="text-emerald-400 font-mono font-bold bg-sarvamcard px-1.5 py-0.5 rounded border border-sarvamborder">MRP ₹ XX.XX (incl. of all taxes)</code>. Declaring "Taxes Extra", "Local Taxes Extra", or "GST Extra" is a punishable offence under Section 18.
            </li>
            <li className="p-3.5 bg-sarvambg rounded-xl border border-sarvamborder">
              <strong className="text-amber-400 font-semibold block text-sm mb-0.5">Rule 6(1)(e) — Date of Packing / Manufacture</strong>
              Month and Year of manufacture, packing, or import (e.g., <code className="text-amber-400 font-mono">05/2024</code> or <code className="text-amber-400 font-mono">May 2024</code>).
            </li>
            <li className="p-3.5 bg-sarvambg rounded-xl border border-sarvamborder">
              <strong className="text-amber-400 font-semibold block text-sm mb-0.5">Rule 6(1)(11) — Unit Sale Price (USP)</strong>
              Mandatory USP declaration per unit measure (per g/kg/ml/l/N) for all packaged commodities.
            </li>
            <li className="p-3.5 bg-sarvambg rounded-xl border border-sarvamborder">
              <strong className="text-amber-400 font-semibold block text-sm mb-0.5">Rule 6(2) — Consumer Care Cell</strong>
              Name, address, telephone/helpline number, and email ID of the grievance officer/consumer cell.
            </li>
          </ul>
        </div>
      </div>

      {/* Font Size vs PDP Surface Area Table (Rules 7 & 9 / Schedule II) */}
      <div className="sarvam-card p-6 border border-sarvamborder">
        <h3 className="font-bold text-white text-sm mb-2 flex items-center gap-2">
          <Scale className="w-4 h-4 text-amber-400" />
          Minimum Height of Numerals & Letters (Rules 7 & 9 / Schedule II)
        </h3>
        <p className="text-xs text-slate-400 mb-4">
          Statutory font height requirements relative to Principal Display Panel (PDP) surface area ($A$).
        </p>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs border-collapse">
            <thead>
              <tr className="border-b border-sarvamborder text-slate-400 font-semibold bg-sarvambg/80">
                <th className="p-3.5">PDP Surface Area ($A$)</th>
                <th className="p-3.5">Min Height for Net Qty & MRP Numerals</th>
                <th className="p-3.5">Min Height for Other Mandatory Declarations</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-sarvamborder/60 text-slate-200 font-medium">
              <tr className="hover:bg-sarvamcardhover">
                <td className="p-3.5 font-mono text-amber-400 font-bold">$A \le 50 \text{ cm}^2$</td>
                <td className="p-3.5 font-bold text-emerald-400 font-mono text-sm">1.5 mm</td>
                <td className="p-3.5">1.0 mm</td>
              </tr>
              <tr className="hover:bg-sarvamcardhover">
                <td className="p-3.5 font-mono text-amber-400 font-bold">$50 \text{ cm}^2 &lt; A \le 100 \text{ cm}^2$</td>
                <td className="p-3.5 font-bold text-emerald-400 font-mono text-sm">2.0 mm</td>
                <td className="p-3.5">1.5 mm</td>
              </tr>
              <tr className="hover:bg-sarvamcardhover">
                <td className="p-3.5 font-mono text-amber-400 font-bold">$100 \text{ cm}^2 &lt; A \le 500 \text{ cm}^2$</td>
                <td className="p-3.5 font-bold text-emerald-400 font-mono text-sm">4.0 mm</td>
                <td className="p-3.5">2.5 mm</td>
              </tr>
              <tr className="hover:bg-sarvamcardhover">
                <td className="p-3.5 font-mono text-amber-400 font-bold">$500 \text{ cm}^2 &lt; A \le 2500 \text{ cm}^2$</td>
                <td className="p-3.5 font-bold text-emerald-400 font-mono text-sm">6.0 mm</td>
                <td className="p-3.5">4.0 mm</td>
              </tr>
              <tr className="hover:bg-sarvamcardhover">
                <td className="p-3.5 font-mono text-amber-400 font-bold">$A &gt; 2500 \text{ cm}^2$</td>
                <td className="p-3.5 font-bold text-emerald-400 font-mono text-sm">10.0 mm</td>
                <td className="p-3.5">6.0 mm</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      {/* Statutory Penalties Section */}
      <div className="bg-rose-950/20 border border-rose-500/30 rounded-2xl p-6">
        <h3 className="font-bold text-rose-400 text-sm mb-2 flex items-center gap-2">
          <AlertTriangle className="w-5 h-5 stroke-[2.5]" />
          Statutory Penalties under Section 36 of Legal Metrology Act, 2009
        </h3>
        <p className="text-xs text-slate-300 leading-relaxed">
          Whoever manufactures, packs, imports, or sells any packaged commodity which does not conform to the declarations prescribed under the Legal Metrology (Packaged Commodities) Rules, 2011 shall be punished with:
        </p>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mt-4">
          <div className="bg-sarvambg border border-sarvamborder p-4 rounded-xl">
            <span className="text-rose-400 font-bold block text-xs">1st Offence</span>
            <strong className="text-white text-lg font-bold block mt-1">Fine up to ₹ 25,000</strong>
          </div>
          <div className="bg-sarvambg border border-sarvamborder p-4 rounded-xl">
            <span className="text-rose-400 font-bold block text-xs">2nd Offence</span>
            <strong className="text-white text-lg font-bold block mt-1">Fine up to ₹ 50,000</strong>
          </div>
          <div className="bg-sarvambg border border-sarvamborder p-4 rounded-xl">
            <span className="text-rose-400 font-bold block text-xs">Subsequent Offences</span>
            <strong className="text-white text-lg font-bold block mt-1">Fine up to ₹ 1,00,000</strong>
            <span className="text-slate-400 text-[11px] font-medium block mt-0.5">Or imprisonment up to 1 year or both</span>
          </div>
        </div>
      </div>
    </div>
  );
}
