# Court Data Fetcher & Judgment Downloader

This project implements **Task 1** of the Internship Assignment – *Court Data & Automation Tools*.

It is a **Flask web application** that allows users to search Indian court cases (currently Delhi District Court as MVP), fetch case details, download judgments/orders, and view cause lists.
All queries and raw responses are stored in a SQLite database.

---

## Features

* Input form for **Case Type, Case Number, Year, Court**
* Fetch case details via **eCourts API (CIS v2.0)**

  * Parties’ names
  * Filing date
  * Next hearing date
  * Case status
* Download **judgment/order PDFs**
* Fetch **cause list** for a given date
* Store queries + raw JSON in **SQLite**
* Simple Bootstrap-based UI
* Error handling for invalid inputs or missing data

---

##  Tech Stack

* **Flask** (Python web framework)
* **SQLAlchemy** (ORM + SQLite)
* **Requests** (HTTP API calls)
* **Bootstrap 5** (UI)
* **BeautifulSoup4 / lxml** (for optional HTML parsing)

---

##  Installation

### 1. Clone repo

```bash
git clone https://github.com/yourusername/court-data-fetcher.git
cd court-data-fetcher
```

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize database

```bash
python -c "from models import init_db; init_db()"
```

---

##  Run Application

```bash
flask run
```

Open in browser: [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

##  Usage

### Search Case

1. Go to **Home Page**
2. Select Court → *Delhi District Court (Tis Hazari)*
3. Enter:

   * Case Type (e.g. RC, CIVIL, etc.)
   * Case Number
   * Year
4. Submit → Results page shows:

   * Parties
   * Filing Date
   * Next Hearing Date
   * Status
   * Download button for judgments (if available)

### Fetch Cause List

1. Click **"View Cause List"** button on homepage
2. Enter date (DD-MM-YYYY)
3. Select court
4. Submit → Displays JSON cause list for that day

---

##  Project Structure

```
court_fetcher/
├── app.py              # Flask app routes
├── config.py           # DB config
├── models.py           # SQLAlchemy models
├── requirements.txt
├── scrapers/
│   ├── __init__.py
│   ├── ecourts_generic.py
│   └── delhi_district.py
├── templates/
│   ├── index.html
│   ├── result.html
│   ├── causelist_form.html
│   └── causelist.html
└── README.md
```

---

##  Demo Video

Record a **≤5 min demo video** covering:

1. Run Flask app
2. Search a Delhi District Court case (show results)
3. Download a judgment PDF
4. Fetch cause list for a date
5. Show database file `court_fetcher.db` created with logs

---

##  Limitations

* Currently implemented for **Delhi District Court (Tis Hazari)**.
* Framework supports **all Indian High/District Courts** (via eCourts CIS API) – just add `state_code`, `dist_code`, `court_code` mappings in scrapers.
* Some courts may require headless browser (Selenium/Playwright) for advanced parsing.
* Not optimized for high traffic – MVP use only.

---

##  Deliverables Checklist

* [x] GitHub repo with code
* [x] README with setup steps & explanations
* [x] Demo video (≤ 5 min)
* [x] UI form, scraper, DB, error handling, cause list, judgment download

---

## Contact

Maintainer: *Harshith Kumar*
Email: *[acchuharshithkumar143@gmail.com](mailto:acchuharshithkumar143@email.com)*
GitHub: [Harshith Kumar](https://github.com/Harshithk1402)
