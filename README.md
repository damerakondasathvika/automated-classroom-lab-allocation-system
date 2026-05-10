# Automated Classroom and Laboratory Allocation System

A Flask-based web application developed for automating classroom and laboratory allocation in educational institutions.

## Abstract

This system automates the allocation of classrooms and laboratories based on student strength, room capacity, availability, and resource type. It helps reduce manual work, avoid scheduling conflicts, and improve institutional resource utilization.

## Features

- Automated classroom allocation
- Laboratory allocation management
- Conflict-free scheduling
- Dashboard for monitoring resources
- Allocation history tracking
- Resource availability management
- User-friendly interface

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- SQLite

## Modules

### Input Module
Collects student count and resource requirements.

### Allocation Module
Allocates classrooms and laboratories based on availability and capacity.

### Dashboard Module
Displays resource usage statistics and allocation details.

### History Module
Maintains previous allocation records.

## Project Structure

```bash
static/        -> CSS and static files
templates/     -> HTML templates
app.py         -> Main Flask application
```

## How to Run

1. Clone repository

```bash
git clone https://github.com/damerakondasathvika/automated-classroom-lab-allocation-system.git
```

2. Install Flask

```bash
pip install flask
```

3. Run application

```bash
python app.py
```

4. Open browser

```bash
http://127.0.0.1:5000
```

## Future Enhancements

- AI-based scheduling
- Automated timetable generation
- Real-time resource tracking
- Mobile application support

## Author

Sathvika Damerakonda
