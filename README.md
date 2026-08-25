# Career Growth Hub (AI-Driven Resume Analyzer)

The Career Growth Hub is a modern, data-driven web application designed to help professionals accelerate their careers. It combines a Django REST Framework backend with a React frontend to analyze resumes, extract skills, and match them against industry job requirements.

## 🎯 Purpose
To showcase complex Many-to-Many relational database modeling within Django, custom string-parsing algorithms for data extraction, and seamless integration between a REST API and a dynamic React client.

## 📸 Architecture & Workflow

```mermaid
flowchart TD
    subgraph Client [React Frontend]
        Upload["Resume Upload UI"]
        Dash["Career Dashboard"]
    end
    
    subgraph Server [Django REST API]
        RouterAnalyze["KagojAnalyze (Upload Endpoint)"]
        RouterJobs["KajKaborList (Job Feed)"]
        Algo["chikichiki_math (Parsing Algorithm)"]
    end
    
    subgraph Database [Relational Data]
        Doc["KagojerTukra (Resume)"]
        Skill["Koushol (Skill Tag)"]
        Job["KajKabor (Job Listing)"]
    end
    
    Upload -->|"POST Text Data"| RouterAnalyze
    RouterAnalyze -->|"Process Text"| Algo
    Algo -->|"Return Score"| RouterAnalyze
    RouterAnalyze -->|"Save Record"| Doc
    Doc <-->|"ManyToMany Relation"| Skill
    Job <-->|"ManyToMany Relation"| Skill
    Dash -->|"GET Recommendations"| RouterJobs
```

## ✨ Features

- **Algorithmic Text Analysis**: Features a custom backend analysis helper (`chikichiki_math`) that parses uploaded resume text to evaluate document length and structural density.
- **Deep Many-to-Many Relationships**: Both Resumes (`KagojerTukra`) and Jobs (`KajKabor`) share a `ManyToManyField` connection to a central Skills dictionary (`Koushol`), creating a highly efficient relational structure for matching candidates to opportunities.
- **RESTful Architecture**: Clean separation of concerns with Class-Based Views (`APIView`) managing the API endpoints and routing logic.
- **React Dashboard**: A sleek, responsive frontend built with Vite that consumes the API to provide actionable career recommendations in real-time.

> [!NOTE]
> *Code Style Note: You may occasionally notice unconventional or non-English variable naming conventions (e.g., `KagojerTukra` for Resume, `Koushol` for Skill, `chikichiki_math`) throughout my repositories. This is an intentional stylistic experiment—a personal signature that adds a layer of character to the underlying robust logic.*

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10+
- Node.js 18+

### Backend Setup
1. **Clone the repository**:
   ```bash
   git clone https://github.com/12345Shahid/Career-Growth-Hub.git
   cd Career-Growth-Hub/backend
   ```
2. **Install Dependencies**:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install django djangorestframework django-cors-headers
   ```
3. **Run Migrations & Server**:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

### Frontend Setup
1. **Navigate to the frontend**:
   ```bash
   cd ../frontend
   ```
2. **Install & Run**:
   ```bash
   npm install
   npm run dev
   ```

## 📜 License
MIT License
