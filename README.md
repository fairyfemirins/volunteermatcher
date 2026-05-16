# Volunteer Matcher

A **web-based tool** for matching volunteers with local opportunities based on skills and availability.

## Features
- **Match volunteers** with opportunities based on skills and availability.
- **Mock data support** for offline testing.

## Technical Architecture
- **Backend:** Python + Flask (for API endpoints).
- **Frontend:** HTML/CSS/JS + Bootstrap (responsive UI).
- **Database:** SQLite (for volunteer profiles and opportunities).

## Usage
1. **Enter your skills** (e.g., "Teaching, Tutoring").
2. **Select your availability** (Weekdays, Weekends, Evenings).
3. **Click "Find Opportunities"** to view matching opportunities.

## Limitations
- **Mock Data:** Uses mock data for matching.
- **No Persistence:** Volunteer profiles are not saved (extendable with SQLite).

## Future Extensions
- **User Authentication:** Save volunteer profiles and preferences.
- **Google Calendar Integration:** Sync opportunities with your calendar.
- **Impact Analytics:** Track volunteer hours and impact.
- **Community Board:** Share opportunities with friends.

## License
MIT