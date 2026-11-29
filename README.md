# 🎬 BEYOONEEK OTT PLATFORM

An ultra-modern, futuristic cinematic OTT streaming web application built with **FastAPI**, **SQLAlchemy & SQLite**, **HTML5/CSS3 Glassmorphism**, and asynchronous JavaScript — deployed live on **Vercel**.

Designed to honor and expand the original CLI backend architecture (`A_main.py` through `F_continue_watching.py`) into a full-featured, responsive streaming platform with curated Bollywood & Hollywood catalogs, an in-browser cinema player, subscription tiers, watchlists, and real-time progress tracking.

---

## 🌐 Live Web App (Public Access)

Anyone can access and use **BEYOONEEK** directly online through the live HTTPS URL:

👉 **Live Website:** **[https://beyooneek.vercel.app](https://beyooneek.vercel.app)**

- **Hosting:** Vercel (FastAPI Serverless + Vercel Edge CDN for static media & video streaming)
- **Auto-Deployments:** Connected to the `main` branch of `TushantPramanik/BEYOONEEK` — every push updates the live production site automatically.

---

## 🔑 Instant Demo & User Accounts

Visiting **[https://beyooneek.vercel.app](https://beyooneek.vercel.app)** automatically initializes a pre-seeded VIP session for immediate exploration, or you can use the **Login / Register** modal (including a **1-Click VIP Demo Login** button):

- **Username:** `beyooneek_vip`
- **Password:** `vip123`
- **Active Plan:** `Platinum Plan ($20/month)` — 4K Ultra HD + HDR10 + Dolby Vision, Spatial Dolby Atmos, 4 screens, 100% Ad-Free

You can also register a new account directly in the UI with password-confirmation validation or switch between users from the navbar profile menu.

---

## ✨ Features & Capabilities

### 1. 🎥 Dynamic Hero Spotlight Carousel
- Auto-rotating marquee spotlighting flagship blockbusters (*Chhaava*, *Mission: Impossible - The Final Reckoning*, *Superman*, *Dhurandhar*, *Avatar*, *Oppenheimer*).
- Displays live ratings, match percentage, maturity badge, genres, cast, quick **Watch Now**, **My List**, **More Details**, and audio visualizer indicator.

### 2. 🔟 Top 10 Ranked & Curated Explore Catalog (35 Movies)
- **Top 10 Trending Bollywood** & **Top 10 Trending Hollywood** carousels with stylized metallic rank numbers (`1`–`10`) and one-click category switching.
- **Explore Bollywood Blockbusters** & **Hollywood Masterpieces & Sci-Fi Epics** carousels with hover overlays, quality badges, and local poster/backdrop artwork.

### 3. 📺 In-Browser Cinema Video Player
- Custom glassmorphic overlay with auto-hiding controls on mouse inactivity and HTML5 MP4 byte-range streaming via Vercel Edge CDN.
- **Playback Controls:** Play/Pause, 10s rewind/forward, interactive timeline scrubber with hover timestamp preview & buffer indicator, volume slider/mute, and fullscreen mode.
- **Keyboard Shortcuts:** `Space` (Play/Pause), `←` / `→` (Seek ±10s), `F` (Fullscreen), `M` (Mute), `Esc` (Exit player/modals).
- **Plan-Enforced Streaming Quality:** Select between `Standard (480p)`, `HD (720p)`, `Full HD (1080p)`, and `4K Ultra HD`, gated by your active subscription tier.
- **Audio, Subtitles & Speed:** Multi-language audio/subtitle selectors and playback speed controller (`0.5x`, `0.75x`, `1.0x`, `1.25x`, `1.5x`, `2.0x`).
- **Free Plan Ad Simulation:** Users on the Free Plan see a 5-second skippable ad banner before playback with an upgrade prompt.

### 4. 📄 Rich Movie Details & "More Like This" Recommendations
- Detailed modal displaying full synopsis, cast, director, genres, category, audio tracks, and subtitle languages.
- Dynamically queries similar movies by category and genre (`GET /api/movies/{movie_id}`) with instant hover-play cards.

### 5. 🔍 Live Search & Quick Category Filters
- Real-time search across movie **titles, actors, directors, and genres** with live match counts.
- Quick filter pills for `All Titles`, `Trending Now`, `Bollywood Hits`, `Hollywood Blockbusters`, `Action & Thriller`, `Sci-Fi & Fantasy`, `Drama & Romance`, and `My List`.

### 6. ⏱️ Continue Watching & Personal Watchlist
- **Continue Watching:** Syncs playback progress to the database every 5 seconds and on player exit, displaying visual progress bars, 1-click resume from last timestamp, and item removal.
- **My Watchlist:** Add or remove titles from cards, hero banner, details modal, or inside the video player.

### 7. 💳 4-Tier Subscriptions & Simulated Checkout Portal
- Compare **Free ($0)**, **Silver ($10)**, **Gold ($15)**, and **Platinum ($20)** plans.
- Interactive simulated checkout supporting **Credit Card** (live card preview), **UPI / QR**, and **PayPal**, recording transactions in `payment_transactions`.

### 8. 🌌 Cyber Obsidian Glassmorphic UI & Web Audio SFX
- Deep obsidian theme (`#07090e`) with ambient neon cyan/crimson glow meshes, toast notifications, and synthesized Web Audio API click/success cues.

---

## 🛠️ Tech Stack & Deployment Architecture

| Layer | Technology |
| :--- | :--- |
| **Backend API** | Python 3.12+, FastAPI, Pydantic, Uvicorn |
| **Database & ORM** | SQLAlchemy + SQLite (auto-falls back to system temp storage on read-only serverless FS; supports optional `DATABASE_URL` env var for PostgreSQL) |
| **Frontend** | Vanilla HTML5, CSS3 Glassmorphism, Asynchronous JavaScript (`fetch`), Font Awesome, Google Fonts (`Outfit`, `Inter`) |
| **Hosting & CDN** | Vercel (`pyproject.toml` FastAPI entrypoint `app:app` + `[tool.vercel.fastapi.static] cdn = true` for Edge CDN delivery of `/static`) |

---

## 🔌 API Endpoints

| Domain | Endpoints |
| :--- | :--- |
| **Health** | `GET /api/health` |
| **Auth & Profile** | `POST /api/auth/register`, `POST /api/auth/login`, `GET /api/auth/me`, `POST /api/auth/avatar` |
| **Subscriptions** | `GET /api/plans`, `POST /api/subscription/upgrade` |
| **Movies & Search** | `GET /api/movies`, `GET /api/movies/hero`, `GET /api/movies/trending`, `GET /api/movies/explore`, `GET /api/movies/{movie_id}` |
| **Watch History** | `GET /api/history`, `POST /api/history/update`, `DELETE /api/history/{movie_id}` |
| **Watchlist** | `GET /api/watchlist`, `POST /api/watchlist/toggle` |

---

## 🏛️ CLI-to-Web Architecture Mapping

| Original CLI Module | Original Concept | Web / API Expansion in BEYOONEEK |
| :--- | :--- | :--- |
| **`A_main.py`** | Terminal registration, password confirmation, login | `POST /api/auth/register`, `POST /api/auth/login`, glass auth modal, 1-click VIP demo login |
| **`B_account_type.py`** | Free ($0), Silver ($10), Gold ($15), Platinum ($20) plans & purchase flow | `GET /api/plans`, `POST /api/subscription/upgrade`, 4-tier cards, simulated card/UPI/PayPal checkout |
| **`C_dashboard.py`** | User & plan welcome banner, navigation & history state | Dynamic glass navbar, active plan chip, profile dropdown, quick category filter strip |
| **`D_trending.py`** | Bollywood & Hollywood Top 10 movies & playback trigger | `GET /api/movies/trending`, ranked Top 10 carousels (1–10) with instant playback |
| **`E_explore.py`** | Bollywood & Hollywood catalog exploration & switcher | `GET /api/movies/explore`, curated carousels, details modal, and similar recommendations |
| **`F_continue_watching.py`** | Last watched movie, resume stream, history management | `GET /api/history`, `POST /api/history/update`, `DELETE /api/history/{movie_id}`, progress bars & resume |

---

## 📁 Project Structure

```text
├── app.py                 # FastAPI application, API routes, static mounts & SPA entry
├── database.py            # SQLAlchemy engine (SQLite + serverless /tmp fallback & DATABASE_URL support)
├── models.py              # ORM models: User, Movie, WatchHistory, Watchlist, PaymentTransaction
├── schemas.py             # Pydantic request/response schemas
├── seed_data.py           # Database seeding for 35 movies & demo VIP user
├── pyproject.toml         # Python dependencies & Vercel FastAPI/CDN configuration
├── requirements.txt       # Standard pip dependency list
├── beyooneek.db           # Pre-seeded SQLite database
├── run.py                 # Local development runner script
├── start.bat              # Windows local launcher
└── static/
    ├── index.html         # Single-page frontend markup & modals
    ├── css/style.css      # Cyber obsidian glassmorphism styling
    ├── js/app.js          # Client state, player, search, auth, checkout & API integration
    ├── images/            # Posters & backdrops for all 35 catalog movies
    └── videos/            # Demo MP4 video streams
```
