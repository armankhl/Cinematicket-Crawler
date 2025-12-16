
# Cinematicket Crawler & ETL Pipeline

A high-performance data engineering pipeline to scrape, store, and analyze data from the Cinematicket platform.

## 🏗 Architecture

- **Language:** Python 3.11+
- **Database:** PostgreSQL (via SQLAlchemy ORM)
- **Scraping Strategy:** Direct Internal API Reverse Engineering (JSON)
- **Containerization:** Docker & Docker Compose

## 🚀 Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/cinematicket-crawler.git
   cd cinematicket-crawler
   ```

2. **Setup Virtual Environment:**
   ```bash
   python -m venv venv
   # Windows:
   .\venv\Scripts\activate
   # Mac/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables:**
   Rename `.env.EXAMPLE` to `.env` and configure your Database credentials.

5. **Run Database Container:**
   ```bash
   docker-compose up -d
   ```

6. **Run Scraper:**
   ```bash
   python main.py
   ```

## 📊 Database Schema
- **Movies:** Core movie details.
- **Cinemas:** Geolocation and facility data.
- **Showtimes:** Real-time pricing and schedule snapshots.
- **People:** Cast and Crew profiles.