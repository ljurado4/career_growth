# GrowthMap

**GrowthMap** is a team web app designed to help large teams connect through career growth, skill discovery, collaboration, and personal connection.

The app combines a career scrapbook, skill discovery tool, and a lightweight connection feature called **“Let’s Yap About”**. Instead of only showing someone’s job title, GrowthMap helps teammates understand each other’s skills, backgrounds, interests, career journeys, and the topics they are open to talking about.

## Problem

Joining a new team can be intimidating, especially on a large team where people have different roles, backgrounds, and areas of expertise. As someone who has gone through a couple of rotations and roles, I know that starting fresh on a team often means having to schedule 1:1s, introduce myself, and slowly learn who people are, what they work on, what skills they have, what they enjoy, and how they got to where they are today.

That information is valuable, but it is usually spread across informal conversations. It can be hard to know:

- Who has experience with a specific skill, tool, or project area
- Who is open to helping others learn
- Who has taken a similar career path or rotation journey
- Who might be a good person to reach out to for advice
- What personal interests, hobbies, or preferences can make conversations feel more natural
- How to build connection without making networking feel too formal

For a team that values career growth, learning new skills, and collaboration, there is an opportunity to make this information more visible and approachable.

## Solution

**GrowthMap** solves this by giving team members a shared space to showcase both their professional journey and personal interests.

Each person has a profile that acts like a career scrapbook. It includes their role, skills, learning goals, career roadmap, projects, personal interests, favorite song of the week, allergies or dietary preferences, and topics they are open to discussing through **“Let’s Yap About.”**

The goal is to help teammates:

- Learn who is on the team faster
- Discover skills and knowledge across the team
- Find people to connect with based on shared interests or learning goals
- Better understand different career paths
- Strengthen collaboration through more human, approachable profiles

Instead of being a basic directory, GrowthMap is meant to answer: **“Who should I learn from, connect with, or yap with next?”**

## Key Features

### 1. Team Member Scrapbook Profiles
Each profile includes both professional and personal information:

- Role and location
- Career bio
- Skills
- Skills the person wants to learn
- Career roadmap
- “Ask me about” topics
- Favorite song of the week
- Current obsession
- Allergies / dietary preferences
- Personal interests

### 2. Skill and Interest Discovery
The Discover page lets users search or filter teammates by:

- Name
- Role
- Skill
- Interest
- “Let’s Yap About” topics
- Learning goals

### 3. Let’s Yap About Availability
Each profile shows whether the person is open to **“Let’s Yap About”** conversations and what topics they are open to discussing. I chose this wording instead of using existing internal terminology because I wanted the app to feel original, casual, and approachable while still supporting mentorship and collaboration.

### 4. Career Roadmap
Profiles include a simple career path view to help teammates understand how someone moved through different roles or skill areas. This is especially useful for people exploring rotations, career pivots, or new technical skills.

### 5. “You Might Also Want to Yap With...”
Inspired by recommendation sections like **“You may also like,”** the app recommends other teammates based on:

- Shared skills
- Shared interests
- Learning goals matched with someone else’s skills
- “Let’s Yap About” topics
- People who impacted that person’s journey

This feature helps users move from one meaningful connection to another instead of having to guess who to reach out to next.

### 6. People Who Impacted My Journey
Profiles can include people who influenced the teammate’s career growth. This reinforces the idea that learning and career development often happen through relationships, not just formal training.

## Tech Stack

- **Python**
- **Dash**
- **Flask**
- **Dash Bootstrap Components**
- **CSS**

## Why I Chose This Tech Stack

I chose this stack because it supports fast prototyping, clean data-driven UI development, and strong documentation of the thought process behind the app.

### Python
Python is the main language used for the application because it is readable, flexible, and strong for data-driven internal tools. Since GrowthMap is built around structured profile data, skills, tags, and recommendation logic, Python made it easy to model the data and build matching logic without adding unnecessary complexity.

Python also reflects my current strengths and previous rotation experience building internal tools and automation. Using a stack I am already comfortable with allowed me to focus more on the user problem, product thinking, and feature design instead of spending most of the time fighting with unfamiliar tooling.

### Dash
Dash was the best fit for this project because it allows a full working web app to be built quickly using Python. It is especially useful for internal tools, dashboards, searchable pages, and data-driven interfaces.

For this app, Dash made sense because GrowthMap needs:

- Searchable team data
- Dynamic profile pages
- Filters
- Recommendation logic
- Clean navigation
- Fast iteration

Dash also allowed me to keep the project lightweight while still creating something interactive and useful.

### Flask
Dash runs on top of Flask, which provides the underlying web server. This gives the project a path to grow if it needed more advanced routing, authentication, APIs, or backend services in the future.

### Dash Bootstrap Components
Dash Bootstrap Components helped create a cleaner and more polished layout without having to build every UI component from scratch. Since the pre-work challenge is focused on how I think and how I communicate my decisions, this helped me spend more time designing the experience and less time rebuilding standard components.

### CSS
Custom CSS was used to give the app more personality and make it feel less like a default dashboard. Since the app is about human connection, the visual design matters. The CSS helps support a softer, scrapbook-inspired feel while keeping the interface professional and work-appropriate.

## Why This Is the Best Stack for This Prototype

For this challenge, I think this is the best stack because it balances speed, clarity, and functionality.

A more complex stack like React with a separate backend could work for a production version, but it would add extra setup and overhead for a prototype. GrowthMap’s main goal is to show the concept, user flow, data structure, and recommendation logic clearly. Dash lets me do that in a way that is simple to run, easy to review, and easy to explain.

This stack is also a good fit for internal team tools because it can quickly turn structured data into a usable interface. If this were expanded later, the same concept could grow into a larger system with a persistent database, authentication, internal directory integration, and calendar or messaging integrations.

## Technical Documentation

### Application Architecture

GrowthMap is currently built as a single-page Dash application with multiple views. The app uses Dash callbacks to update the UI based on user navigation, search input, and selected profiles.

The prototype uses sample team data stored directly in `app.py`. Each team member is represented as structured data with fields such as name, role, skills, interests, learning goals, personal snapshot details, career roadmap, and connection recommendations.

### Data Model

Each sample profile includes:

- Basic information: name, role, location, team
- Professional information: bio, skills, learning goals, projects, career roadmap
- Personal information: favorite song, hobbies, current obsession, allergies or dietary preferences
- Connection information: “Let’s Yap About” topics, availability, people who impacted their journey
- Recommendation data: suggested teammates based on shared skills, interests, or career path relevance

### Recommendation Logic

The **“You Might Also Want to Yap With”** feature is designed to recommend teammates based on meaningful overlap. In this prototype, recommendations are based on sample data and simple matching logic such as:

- Shared skills
- Shared interests
- Similar career journeys
- One person knowing a skill another person wants to learn
- People connected through mentorship or impact stories

In a future version, this logic could become more advanced by weighting skills, interests, learning goals, and profile activity.

### User Flow

1. User opens the home page and learns the purpose of GrowthMap.
2. User goes to Discover to browse or search team members.
3. User filters by skill, interest, role, or “Let’s Yap About” topic.
4. User opens a profile to learn about that person’s background and personal snapshot.
5. User views recommended people through “You Might Also Want to Yap With.”
6. User can explore additional profiles and continue discovering the team.

### Current Limitations

This version is a prototype. It does not include persistent storage, authentication, or real user-submitted profile saving yet. The Add Profile page demonstrates the intended flow, but the app currently uses sample data.

## Project Structure

```text
growthmap_app/
├── app.py
├── requirements.txt
├── README.md
├── AI_USAGE_LOG.md
├── .gitignore
└── assets/
    └── styles.css
```

## How to Run Locally

1. Clone the repository or download the project files.

2. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the app:

```bash
python app.py
```

5. Open the local Dash URL shown in the terminal, usually:

```text
http://127.0.0.1:8050/
```

## Design Decisions

### Why include personal details?
Professional skills are important, but collaboration is easier when people feel approachable. Small personal details like favorite songs, current interests, or dietary preferences help teammates start conversations and make large teams feel more human.

### Why include career roadmaps?
Career growth is not always linear. Showing someone’s path helps others understand what growth can look like and encourages more meaningful career conversations.

### Why include recommendations?
A large team can make it difficult to know who to reach out to. The recommendation feature gives users a starting point by suggesting people who may be relevant to their goals or interests.

### Why use “Let’s Yap About”?
I wanted the connection feature to feel friendly, original, and approachable. “Let’s Yap About” makes the app feel less formal than a traditional mentorship or networking tool while still encouraging career growth, collaboration, and team connection.

## Future Improvements

If this prototype were expanded, I would add:

- User authentication
- Persistent database storage
- Editable profiles
- Calendar integration for scheduling conversations
- Internal directory integration
- AI-assisted profile summaries
- Suggested connections based on stronger matching logic
- Privacy controls for personal information
- Profile visibility settings so users can choose what personal details to share

## Notes

This is a prototype built for a pre-work challenge. The app uses sample data in `app.py` and does not persist new profiles yet. The Add Profile page previews what a profile could look like, but does not save data.
