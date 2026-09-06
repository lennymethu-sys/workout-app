# Workout Tracker API

A backend API for tracking workouts, built solo with Flask and SQLAlchemy. Handles the relationships between workouts, exercises, and logged sets — with a focus on clean validation and data integrity.

## Overview

This project's core challenge was modeling a many-to-many relationship (workouts ↔ exercises) that also needed to carry its own data — like sets, reps, and weight per exercise within a specific workout. Rather than a plain join table, it uses the **association object pattern** so each workout-exercise pairing can hold its own attributes.

## Features

- Full CRUD for workouts and exercises
- Association object pattern for workout–exercise relationships with per-instance data (sets, reps, weight)
- **Marshmallow schemas** for serialization and request validation
- **Three-layer validation**: schema-level validation, model-level constraints, and business-logic checks in the route/service layer

## Tech Stack

- Python Flask
- SQLAlchemy (association object pattern)
- Marshmallow

## Getting Started

```bash
git clone https://github.com/lennymethu-sys/<repo-name>
cd workout-tracker-api
pip install -r requirements.txt
flask db upgrade
flask run
```

## Why the Association Object Pattern

A standard many-to-many join table only stores the link between two records — it can't hold extra data. Since a single workout can include the same exercise twice with different weights/reps (e.g., warm-up set vs. working set), the join itself needed to be a full model with its own fields, not just a bridge table. This is a good talking point in interviews — it shows you understand *why* you reached for a specific ORM pattern instead of just the default `secondary=` table.

## Author

Built solo by **Lenny** — [GitHub](https://github.com/lennymethu-sys)
