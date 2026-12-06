<div align="center">

# 🧭 WANDERLUST
# Link For accessing The site ( https://ghoul09.pythonanywhere.com/ )

### Find your next escape. Make it unforgettable.

An inviting travel-discovery and booking web app for exploring destinations, browsing local tour packages, and sending a trip enquiry.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-000000?style=for-the-badge&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

<a href="#get-started">Get started</a> ·
<a href="#features">Explore features</a> ·
<a href="#architecture">See the architecture</a>

</div>

---

## A little inspiration for your next trip

Browse eight featured destinations, discover locally stored travel packages, and reserve a trip with a total calculated on the server. The interface pairs a colorful glass-inspired design with responsive layouts and quick destination search.

![Wanderlust home page showing destination cards and the contact panel](./docs/screenshots/homepage.png)

## Features

- **Discover destinations** — Explore featured trips including Darjeeling, Gangtok, Paris, the Maldives, Tokyo, Dubai, Iceland, and New York.
- **Search as you browse** — Filter featured destinations by name or description, or find a local package by name.
- **Explore package details** — View descriptions, prices, and destination photography for database-backed packages.
- **Book a trip** — Choose the number of travelers, preview the estimated total, and submit a reservation. The final total is recalculated by the server.
- **Get in touch** — Submit a contact message, saved to the local enquiry database.
- **Responsive experience** — Browse the glass-style interface on desktop or mobile.

## Get started

### Requirements

- Python 3.11 (the version used for local verification)
- pip

### Run locally

```bash
git clone https://github.com/sudipta09m/WANDERLUST.git
cd WANDERLUST

python -m venv .venv
```

Activate the virtual environment:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
source .venv/bin/activate
```

Install dependencies and start the application:

```bash
pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:5000** in your browser. On its first run, the app creates the SQLite tables and adds the sample Tarapith and Dumka packages.

> **Development note:** `python app.py` runs Flask's development server with debug mode enabled. Use a production WSGI server and appropriate production settings before deploying.

## How it fits together

```text
Browser
  ├── Jinja templates + HTML
  ├── CSS (home and shared pages) + small vanilla-JS interactions
  └── Flask routes
        ├── Featured destination data (defined in app.py)
        └── Flask-SQLAlchemy
              ├── instance/Booking.db      packages, package images, bookings
              └── instance/USER_QUERY.db   contact enquiries
```

### Request and booking flow

1. The home page renders the featured destination catalog; the Destinations page renders package records from SQLite.
2. A visitor opens a destination or package detail page and follows its booking link.
3. The booking form collects traveler details and the party size.
4. Flask calculates the total from the stored per-person price, saves the booking, then redirects to a confirmation page.

### Routes

| Route | Purpose |
| --- | --- |
| `/` | Featured destinations and contact form |
| `/Destinations` | Searchable local package catalog |
| `/Destinations_details/<package_slug>` | Local package details and photo gallery |
| `/destination/<destination_slug>` | Featured destination details |
| `/booking/<package_slug>` | Booking form and reservation submission |
| `/thankyou/<package_slug>` | Booking confirmation |

## Architecture

This is a compact, server-rendered Flask application. Routes, SQLAlchemy models, the featured destination catalog, and first-run sample data are defined in `app.py`. Jinja templates render the pages; the home page has its own template and styling, while package, detail, booking, and confirmation pages share `layout.html`.

| Layer | Implementation |
| --- | --- |
| Web application | Python, Flask, Flask-SQLAlchemy |
| Page rendering | Jinja templates in `templates/` |
| Interactions | Vanilla JavaScript for search and the mobile menu |
| Styling | Custom CSS, with Tailwind utilities loaded from its CDN on shared-layout pages |
| Persistence | SQLite databases created under Flask's `instance/` folder |
| Icons and fonts | Lucide and Google Fonts loaded from CDNs on the home page |

The `booking`, `package`, and `image` models use the default `Booking.db` database. Contact messages use the separate `USER_QUERY.db` bind. SQLite files and the Python virtual environment are excluded from Git.

## Project structure

```text
WANDERLUST/
├── app.py                         # Flask routes, models, catalog, and startup seeding
├── requirements.txt               # Python dependencies
├── templates/
│   ├── index.html                 # Home page and featured destinations
│   ├── layout.html                # Shared shell for package and booking pages
│   ├── Destinations.html          # Local package catalog
│   ├── Destinations_details.html  # Featured and package details
│   ├── booking.html               # Reservation form
│   └── thankyou.html              # Booking confirmation
├── static/
│   ├── index.css                  # Home page styles
│   ├── layout.css                 # Shared and package-page styles
│   ├── index.js                   # Mobile navigation interaction
│   ├── uploads/                   # Package card image
│   └── pkg_images/                # Package detail gallery
├── docs/
│   └── screenshots/
│       └── homepage.png           # Home page preview
└── instance/                      # Local SQLite databases (created at runtime)
```

## Notes

- Featured destination details are maintained in the `FEATURED_DESTINATIONS` mapping in `app.py`; sample local packages are inserted on first startup.
- Some featured-destination photography, Google Fonts, Lucide icons, and Tailwind CSS are loaded from external URLs, so those parts of the interface require an internet connection.
- The SQLite databases in `instance/` are local application data and are intentionally not committed.

---

<div align="center">

Made for curious travelers ✈️

</div>
