# Workout Quest

Workout Quest is an Computer Vision based fitness application that transforms workouts into an interactive experience using real-time computer vision.
    `
The application uses pose estimation to detect exercises, count repetitions, evaluate exercise form, and introduce game-inspired progression mechanics to make workouts more engaging.

## Features

### Current

* Real-time pose estimation
* Exercise detection
* Rep counting

### Planned

* Gamification and progression system
* Workout battles and challenges
* Performance analytics
* Achievements and leaderboards
* Cloud deployment
* AI-assisted workout recommendations

## Tech Stack

Current

* Python
* MediaPipe
* OpenCV

Planned

* Docker
* AWS
* GitHub Actions
* PostgreSQL
* FastAPI (if required)

## Project Structure

```text
src/
├── exercises/
├── pose/
├── utils/
│   └── angles.py
└── main.py

models/
└── pose_landmarker_lite.task
```

## Getting Started

Clone the repository:

```bash
git clone <repository-url>
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

Windows:

```bash
venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python src/main.py
```

## Roadmap

* [x] Pose estimation
* [x] Exercise detection
* [x] Rep counting
* [ ] Gamification system
* [ ] Docker support
* [ ] Cloud deployment
* [ ] Multiplayer challenges

## Contributing

Contributions, suggestions, and feedback are welcome. Contribution guidelines will be added as the project evolves.

## License

This project is currently unlicensed. An open-source license will be added in a future update.
