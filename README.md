# ⚖️ Legal Metrology Packaged Commodities (PCR 2011) Compliance System (`lmpcscan`)

An automated, AI-assisted compliance checking platform built for the **Department of Consumer Affairs, Government of India**. Automatically inspects packaging images, extracts mandatory statutory declarations, verifies Legal Metrology Act 2009 & PCR 2011 rules, calculates PDP surface area font height thresholds, and generates official legal notice PDF certificates. Comes with native Android APK app build integration (`@capacitor/android`).

---

## 🏗️ Production Architecture & Tech Stack

```
                     ┌──────────────────────────────────────────────┐
                     │          Cloudflare DNS & Security           │
                     └──────────────────────┬───────────────────────┘
                                            │
                                            ▼
                     ┌──────────────────────────────────────────────┐
                     │           Vercel Edge Platform               │
                     │          (React 18 + Tailwind CSS)           │
                     └──────┬───────────────┬───────────────┬───────┘
                            │               │               │
                            ▼               ▼               ▼
                  ┌──────────────────┐ ┌─────────┐ ┌─────────────────┐
                  │ Supabase DB &    │ │ Clerk   │ │ PostHog Analytics│
                  │ Cloud Storage    │ │ Auth    │ │ & Sentry Monitoring
                  └──────────────────┘ └─────────┘ └─────────────────┘
```

| Component | Provider | Configuration Key / Resource |
| :--- | :--- | :--- |
| **Database & Cloud Storage** | **Supabase** | `VITE_SUPABASE_URL`, `VITE_SUPABASE_ANON_KEY`, Table: `products`, Bucket: `packaging-labels` |
| **Authentication & RBAC** | **Clerk** | `VITE_CLERK_PUBLISHABLE_KEY` |
| **Web Hosting & Edge API** | **Vercel** | Git Integration with automatic deployments |
| **Version Control** | **GitHub** | Repository CI/CD sync |
| **DNS & Custom Domain** | **Cloudflare** | CNAME record mapping to Vercel Edge DNS |
| **Product Telemetry** | **PostHog** | `VITE_POSTHOG_KEY`, `VITE_POSTHOG_HOST` |
| **Error & Exception Tracking** | **Sentry** | `VITE_SENTRY_DSN` |

---

## 🚀 Quick Setup & Deployment Guide

### 1. Database Setup (Supabase)
1. Create a project at [supabase.com](https://supabase.com).
2. Go to **SQL Editor** in Supabase Dashboard.
3. Paste and execute the contents of [`supabase/schema.sql`](./supabase/schema.sql).
4. Copy your **Project URL** and **anon public API key** from Project Settings -> API.

### 2. Authentication Setup (Clerk)
1. Create an application at [clerk.com](https://clerk.com).
2. Copy your **Publishable Key** (`pk_test_...`).
3. Set user permissions & metadata roles (`Inspector`, `Nodal Officer`, `Admin`).

### 3. Analytics & Error Tracking (PostHog & Sentry)
1. **PostHog**: Get your Project API Key from [app.posthog.com](https://app.posthog.com).
2. **Sentry**: Create a React project on [sentry.io](https://sentry.io) and copy your DSN URL.

### 4. Local Development

#### Backend (FastAPI):
```powershell
cd backend
.\venv\Scripts\activate
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

#### Frontend (Vite React):
```powershell
cd frontend
npm install
npm run dev
```

---

## 📦 Deploying to GitHub & Vercel

```powershell
# Initialize git repository
git init
git add .
git commit -m "Initial commit: Legal Metrology Compliance System"

# Push to GitHub
git remote add origin https://github.com/YOUR_USERNAME/legal-metrology-compliance.git
git branch -M main
git push -u origin main
```

1. Log into **Vercel** and click **"Add New Project"**.
2. Import your GitHub repository `legal-metrology-compliance`.
3. Add the environment variables from [`frontend/.env.example`](./frontend/.env.example) under Project Settings -> Environment Variables:
   - `VITE_SUPABASE_URL`
   - `VITE_SUPABASE_ANON_KEY`
   - `VITE_CLERK_PUBLISHABLE_KEY`
   - `VITE_POSTHOG_KEY`
   - `VITE_SENTRY_DSN`
4. Click **Deploy**.

---

## 🌐 Custom Domain Setup (Cloudflare DNS)

1. Log into your **Cloudflare Dashboard**.
2. Select your domain (`metrology-compliance.in`).
3. Go to **DNS Rules** -> **Add Record**:
   - **Type**: `CNAME`
   - **Name**: `@` or `app`
   - **Target**: `cname.vercel-dns.com`
   - **Proxy Status**: Proxied (Orange Cloud) for SSL & DDoS mitigation.

---

## 📄 License & Regulatory Standards
Complies with:
* **Legal Metrology Act, 2009** (Sections 18, 24, 36)
* **Legal Metrology (Packaged Commodities) Rules, 2011** (Rules 6, 7, 8, 9, 32 & Schedule II)
>>>>>>> 1ff337c (Initial commit: Legal Metrology (PCR 2011) Compliance System with Android APK & Web App)
