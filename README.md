# FOR GLORY
### Your life. Your system

**Status:** UNDER ACTIVE DEVELOPMENT, NOT READY FOR DEPLOYMENT

## Overview

FOR GLORY is a Python-based web application designed to integrate health tracking, workout planning, nutrition management, and data analytics into a single, customizable platform.

## Motivation

Many existing health and fitness applications impose rigid structures on how users plan workouts, record activities, and analyze their data. My project aims to address this limitation by prioritizing flexibility while still providing meaningful structure and guidance.

The project also serves as an opportunity to explore software engineering, relational database design, API integration, and data analytics through the development of a practical application.

## Current Features

- Automated health measurement synchronization through the Renpho API.
- Persistent local data storage using SQLite.
- Interactive historical data visualization with rolling averages and date filtering.
- Modular application architecture separating user interfaces from database operations.
- Relational exercise library schema supporting custom exercises and many-to-many muscle group associations.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web application framework |
| SQLite | Relational database management |
| Pandas | Data processing and analysis |
| Altair | Interactive data visualization |
| Renpho API | External health data integration |
| uv | Dependency and environment management |

## Getting Started

### Prerequisites

- Python
- uv

### Installation

End goal is to be cloud based, and users dont need to run it themselves, but if you want to run it locally now:

Clone the repository and navigate to the project directory.

Install the project dependencies:

```bash
uv sync
```

### Running the Application

```bash
uv run streamlit run app.py
```

Renpho synchronization requires valid account credentials configured locally through environment variables.

## Development Roadmap

- [x] Streamlit application framework
- [x] Renpho API integration
- [x] Historical health data storage and visualization
- [x] Modular application architecture
- [ ] Exercise library implementation
- [ ] Customizable workout planning
- [ ] Workout logging and historical analysis
- [ ] Nutrition tracking
- [ ] Integrated health analytics
- [ ] Multi-user support
- [ ] Cloud deployment

## Project Status

For Glory is an ongoing personal software engineering project. Its architecture and functionality will continue to evolve through iterative development.