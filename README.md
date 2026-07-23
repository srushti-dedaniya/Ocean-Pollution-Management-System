# Ocean Pollution Awareness Platform

A Django-based web application designed to raise awareness about ocean pollution, collect community feedback, and share research resources.

## Features

- **Home Page** - Introduction to ocean pollution and its impacts
- **Awareness Section** - Educational content about ocean pollution
- **Research Resources** - Upload and share research papers and external links
- **Dashboard** - Central hub for navigation
- **Community Survey** - Collect feedback and opinions on ocean pollution issues
- **User Authentication** - Researcher signup/login system for resource management

## Tech Stack

- **Backend:** Python, Django
- **Database:** SQLite
- **Frontend:** HTML, CSS
- **Template Engine:** Django Templates

## Project Structure

```
Ocean_Project/
├── Ocean_Project/
│   └── Oceanpollution/
│       ├── manage.py              # Django management script
│       ├── db.sqlite3             # SQLite database
│       ├── media/                 # Uploaded research papers
│       ├── Oceanpollution/        # Project settings
│       │   ├── settings.py
│       │   ├── urls.py
│       │   ├── wsgi.py
│       │   └── asgi.py
│       └── dashboard/             # Main application
│           ├── models.py          # Data models
│           ├── views.py           # View logic
│           ├── urls.py            # URL routing
│           ├── admin.py           # Admin configuration
│           ├── templates/         # HTML templates
│           │   ├── base.html
│           │   ├── home.html
│           │   ├── awareness.html
│           │   ├── dashboard.html
│           │   ├── resources.html
│           │   ├── survey.html
│           │   ├── login.html
│           │   └── signup.html
│           └── migrations/        # Database migrations
└── venv/                          # Virtual environment
```

## Installation

### Prerequisites

- Python 3.x
- pip

### Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/Ocean_Project.git
   cd Ocean_Project/Ocean_Project/Oceanpollution
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install django
   ```

4. Apply database migrations:
   ```bash
   python manage.py migrate
   ```

5. Create a superuser (optional, for admin access):
   ```bash
   python manage.py createsuperuser
   ```

6. Run the development server:
   ```bash
   python manage.py runserver
   ```

7. Open your browser and visit:
   ```
   http://127.0.0.1:8000/
   ```

## Usage

- **Home** (`/`) - Landing page with project overview
- **Awareness** (`/awareness/`) - Educational content about ocean pollution
- **Resources** (`/resources/`) - Browse and upload research papers (login required to upload)
- **Dashboard** (`/dashboard/`) - Main user dashboard
- **Survey** (`/survey/`) - Submit feedback on ocean pollution awareness
- **Admin** (`/admin/`) - Django admin panel

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Contact

For any questions or suggestions, feel free to open an issue on the repository.
