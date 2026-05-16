# Volunteer Matcher - Design Decisions & Rationale

## Problem Statement
Nonprofits and volunteers struggle to **find each other efficiently**. This project provides a **free, open-source tool** to match volunteers with local opportunities based on skills and availability.

## Design Decisions

### 1. Backend: Flask
- **Why Flask?** Lightweight, easy to set up, and ideal for small-scale web apps.
- **Why SQLite?** Lightweight, file-based, and ideal for small-scale persistence.
- **Why Mock Data?** Ensures the app works **offline or without external dependencies**.

### 2. Frontend: HTML/CSS/JS + Bootstrap
- **Why Bootstrap?** Ensures a **responsive, mobile-friendly UI** with minimal effort.
- **Why Vanilla JS?** Simplifies deployment and avoids heavy frameworks like React.

### 3. Matching Logic
- **Skills Matching:** Volunteers are matched with opportunities requiring their skills.
- **Availability Matching:** Volunteers are matched with opportunities available at their preferred times.
- **Mock Data:** Predefined opportunities for testing.

### 4. Database: SQLite
- **Why SQLite?** Lightweight, file-based, and ideal for small-scale persistence.
- **Future Extensions:** Can be extended to store **user profiles and volunteer history**.

## Challenges & Solutions

### 1. Offline Support
- **Challenge:** Users may not have internet access.
- **Solution:** **Mock data** ensures the app works offline.

### 2. Scalability
- **Challenge:** In-memory storage does not scale for large numbers of users.
- **Solution:** Future work includes **user authentication** and **persistent storage**.

### 3. Personalization
- **Challenge:** AI-driven personalization requires training data and infrastructure.
- **Solution:** **Mock logic** provides a starting point for future enhancements.

## Future Work
- **User Authentication:** Add login via Google/GitHub to save preferences.
- **Google Calendar Integration:** Sync opportunities with your calendar.
- **Impact Analytics:** Track volunteer hours and impact.
- **Community Board:** Share opportunities with friends.

## License
MIT