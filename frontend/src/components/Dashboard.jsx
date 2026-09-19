import React, { useState, useEffect } from 'react';
import { 
  BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Cell, PieChart, Pie, Legend
} from 'recharts';
import { 
  ShieldAlert, CheckCircle2, XCircle, AlertOctagon, Scale, 
  MapPin, RefreshCw, FileText
} from 'lucide-react';

export default function Dashboard() {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = () => {
    setLoading(true);
    fetch('/api/dashboard/stats')
      .then(res => res.json())
      .then(data => {
        setStats(data);
        setLoading(false);
      })
      .catch(err => {
        console.error("Error fetching stats:", err);
        setLoading(false);
      });
  };

  if (loading) {
    return (
      <div className="py-24 text-center text-slate-500 text-xs font-medium flex flex-col items-center gap-3">
        <RefreshCw className="w-8 h-8 text-slate-700 animate-spin" />
        <span>Loading Enforcement Dashboard Analytics...</span>
      </div>
    );
  }

  const pieData = [
    { name: 'Compliant Products', value: stats.compliant_scans, color: '#10b981' },
    { name: 'Non-Compliant Violations', value: stats.non_compliant_scans, color: '#ef4444' },
  ];

  const categoryData = stats.category_stats || [];

  const regionalData = [
    { district: "Delhi North & Central", scans: 142, compliant: 110, non_compliant: 32, rate: "77.5%" },
    { district: "Gurugram & Faridabad (HR)", scans: 98, compliant: 65, non_compliant: 33, rate: "66.3%" },
    { district: "Noida & Greater Noida (UP)", scans: 115, compliant: 88, non_compliant: 27, rate: "76.5%" },
    { district: "Mumbai Metropolitan (MH)", scans: 210, compliant: 165, non_compliant: 45, rate: "78.6%" },
    { district: "Bengaluru Urban (KA)", scans: 180, compliant: 145, non_compliant: 35, rate: "80.5%" },
  ];

  return (
    <div className="space-y-6">
      {/* Top Banner & Header */}
      <div className="ent-card p-6 border border-slate-200 flex items-center justify-between">
        <div>
          <h2 className="text-xl font-bold text-slate-900 flex items-center gap-2">
            <Scale className="w-5 h-5 text-slate-800" />
            Legal Metrology Enforcement Dashboard
          </h2>
          <p className="text-slate-500 text-xs font-medium mt-1">
            Real-time compliance monitoring, inspection analytics, and non-compliance trend tracking.
          </p>
        </div>
        <button 
          onClick={fetchStats}
          className="bg-slate-900 hover:bg-slate-800 text-white text-xs font-semibold px-4 py-2.5 rounded-lg flex items-center gap-2 transition shadow-sm"
        >
          <RefreshCw className="w-3.5 h-3.5" />
          <span>Refresh Data</span>
        </button>
      </div>

      {/* KPI Cards Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
        
        <div className="ent-card p-5 border border-slate-200 flex items-center justify-between">
          <div>
            <span className="text-[11px] font-semibold text-slate-500 uppercase tracking-wider block">Total Inspections</span>
            <h3 className="text-3xl font-bold text-slate-900 mt-1">{stats.total_scans}</h3>
            <span className="text-xs font-medium text-slate-600 mt-1 block">Active Audit Repository</span>
          </div>
          <div className="p-3 bg-slate-100 text-slate-800 rounded-xl border border-slate-200">
            <FileText className="w-6 h-6" />
          </div>
        </div>

        <div className="ent-card p-5 border border-slate-200 flex items-center justify-between">
          <div>
            <span className="text-[11px] font-semibold text-slate-500 uppercase tracking-wider block">Compliance Rate</span>
            <h3 className="text-3xl font-bold text-emerald-700 mt-1">{stats.compliance_rate}%</h3>
            <span className="text-xs text-emerald-700 font-semibold mt-1 block">{stats.compliant_scans} Compliant Items</span>
          </div>
          <div className="p-3 bg-emerald-50 text-emerald-700 rounded-xl border border-emerald-200">
            <CheckCircle2 className="w-6 h-6" />
          </div>
        </div>

        <div className="ent-card p-5 border border-slate-200 flex items-center justify-between">
          <div>
            <span className="text-[11px] font-semibold text-slate-500 uppercase tracking-wider block">Violations Identified</span>
            <h3 className="text-3xl font-bold text-red-700 mt-1">{stats.non_compliant_scans}</h3>
            <span className="text-xs text-red-700 font-semibold mt-1 block">Non-Compliant Packages</span>
          </div>
          <div className="p-3 bg-red-50 text-red-700 rounded-xl border border-red-200">
            <XCircle className="w-6 h-6" />
          </div>
        </div>

        <div className="ent-card p-5 border border-slate-200 flex items-center justify-between">
          <div>
            <span className="text-[11px] font-semibold text-slate-500 uppercase tracking-wider block">Severe Violations</span>
            <h3 className="text-3xl font-bold text-amber-700 mt-1">{stats.severe_violations}</h3>
            <span className="text-xs text-amber-700 font-semibold mt-1 block">Score &lt; 60% (Action Reqd)</span>
          </div>
          <div className="p-3 bg-amber-50 text-amber-700 rounded-xl border border-amber-200">
            <AlertOctagon className="w-6 h-6" />
          </div>
        </div>

      </div>

      {/* Analytics Charts Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        
        {/* Compliance Distribution Pie Chart */}
        <div className="lg:col-span-5 ent-card p-6 border border-slate-200 flex flex-col">
          <h3 className="font-bold text-slate-900 text-sm">Compliance Status Share</h3>
          <p className="text-xs text-slate-500 mb-4">Compliant vs non-compliant share.</p>
          
          <div className="h-64 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={pieData}
                  cx="50%"
                  cy="50%"
                  innerRadius={55}
                  outerRadius={85}
                  paddingAngle={6}
                  dataKey="value"
                >
                  {pieData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip 
                  contentStyle={{ backgroundColor: '#ffffff', borderColor: '#e2e8f0', borderRadius: '8px', color: '#0f172a', fontSize: '12px' }}
                />
                <Legend verticalAlign="bottom" height={36} />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Category Compliance Bar Chart */}
        <div className="lg:col-span-7 ent-card p-6 border border-slate-200 flex flex-col">
          <h3 className="font-bold text-slate-900 text-sm">Compliance by Commodity Category</h3>
          <p className="text-xs text-slate-500 mb-4">Passed rate per FMCG / electronics category.</p>

          <div className="h-64 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={categoryData}>
                <XAxis dataKey="category" stroke="#64748b" fontSize={11} tickLine={false} />
                <YAxis stroke="#64748b" fontSize={11} domain={[0, 100]} unit="%" />
                <Tooltip 
                  contentStyle={{ backgroundColor: '#ffffff', borderColor: '#e2e8f0', borderRadius: '8px', color: '#0f172a', fontSize: '12px' }}
                />
                <Bar dataKey="compliance_rate" fill="#0f172a" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

      </div>

      {/* Regional Enforcement Activity Table */}
      <div className="ent-card p-6 border border-slate-200">
        <h3 className="font-bold text-slate-900 text-sm mb-1 flex items-center gap-2">
          <MapPin className="w-4 h-4 text-slate-800" />
          District & Regional Enforcement Circles
        </h3>
        <p className="text-xs text-slate-500 mb-4">Inspections conducted across enforcement circles.</p>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs border-collapse">
            <thead>
              <tr className="border-b border-slate-200 text-slate-600 font-bold uppercase bg-slate-50">
                <th className="p-3.5">Jurisdiction Circle</th>
                <th className="p-3.5">Inspections</th>
                <th className="p-3.5">Compliant</th>
                <th className="p-3.5">Non-Compliant</th>
                <th className="p-3.5">Compliance Rate %</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-200 text-slate-800 font-medium">
              {regionalData.map((row, idx) => (
                <tr key={idx} className="hover:bg-slate-50 transition">
                  <td className="p-3.5 font-bold text-slate-900">{row.district}</td>
                  <td className="p-3.5">{row.scans}</td>
                  <td className="p-3.5 text-emerald-700 font-bold">{row.compliant}</td>
                  <td className="p-3.5 text-red-700 font-bold">{row.non_compliant}</td>
                  <td className="p-3.5 font-mono font-bold text-slate-900">{row.rate}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
