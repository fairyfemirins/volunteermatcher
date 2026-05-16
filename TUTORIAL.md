# Volunteer Matcher - Reproducible Setup Guide

## Prerequisites
- Python 3.8+
- pip
- A modern web browser (Chrome, Firefox, Edge)

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/fairyfemirins/volunteermatcher.git
cd volunteermatcher
```

### 2. Install Dependencies
```bash
pip install flask python-dotenv --break-system-packages
```

### 3. Run the Server
```bash
python3 app.py
```

### 4. Access the App
Open your browser and navigate to:
```
http://localhost:5012
```

## Usage

### 1. Find Opportunities
- Enter your **skills** (e.g., "Teaching, Tutoring").
- Select your **availability** (Weekdays, Weekends, Evenings).
- Click **"Find Opportunities"** to view matches.

## Troubleshooting

### 1. Port Already in Use
If port `5012` is already in use, change the port in `app.py`:
```python
app.run(host='0.0.0.0', port=5013, debug=True)
```

### 2. Frontend Not Loading
- Ensure the server is running (`python3 app.py`).
- Check the browser console for errors.

### 3. No Opportunities Found
- Adjust your **skills or availability** to find matches.

## License
MIT