# AI Usage Log

This project allowed AI usage as long as it was documented clearly. I used AI as an engineering support tool for planning, code review, usability checks, and documentation support. I made the final decisions about the product direction, features, implementation, and wording.

## Prompt 1

**Prompt:**

> I am designing a small internal team discovery app in Python Dash. Help me define a simple architecture for a prototype with a home page, discovery/search page, profile detail pages, and an add-profile preview flow.

**How I used the output:**

I used this to think through the app structure before implementation. It helped me separate the app into reusable layout functions, routing callbacks, profile cards, and helper functions instead of putting everything into one large block.

## Prompt 2

**Prompt:**

> What data fields should a team profile model include if the goal is to support career growth, skill discovery, personal context, and teammate recommendations?

**How I used the output:**

I used this to validate the `TeamMember` data model. I included fields for role, location, headline, bio, skills, learning goals, interests, career path, personal details, people who impacted the journey, and a short career story.

## Prompt 3

**Prompt:**

> Help me create realistic fake teammate data for a prototype that will not connect to a database yet. The sample data should support profile pages, skills, learning goals, career paths, personal details, and recommendation testing.

**How I used the output:**

I used this to build sample `TeamMember` records directly in `app.py`. The fake data made it possible to test search, filters, profile pages, career roadmap display, and recommendation logic without needing persistent storage or a real employee database.

## Prompt 4

**Prompt:**

> Review this recommendation approach: score teammates based on learning goals matching another person’s skills, shared skills, shared interests, and people connected through career impact. What are the tradeoffs for a prototype?

**How I used the output:**

I used this to keep the recommendation logic simple and explainable. Since this is a prototype, I chose a lightweight scoring function instead of adding a more complex matching algorithm or external dependency.

## Prompt 5

**Prompt:**

> In Dash, what is a clean way to build searchable multi-select inputs where users can select existing options or create new values?

**How I used the output:**

I used this to implement dynamic `dcc.Dropdown` fields for skills, learning goals, career roadmap steps, conversation topics, and people who impacted a user’s career journey. I reviewed the callback pattern and reused it across similar fields.

## Prompt 6

**Prompt:**

> Evaluate the Add Profile form from a usability perspective. Which fields should be free text, which should be searchable multi-selects, and which should be optional?

**How I used the output:**

I used this to improve the form experience. Text inputs made sense for name, role, location, bio, and story. Searchable multi-selects worked better for reusable structured data like skills and career steps. Personal details became optional so users could choose what they wanted to share.

## Prompt 7

**Prompt:**

> Suggest a Dash callback design for showing or hiding optional personal detail fields based on a user’s selected topics.

**How I used the output:**

I used this to create a personal details selector. The callback controls which optional fields appear, keeping the form shorter and more respectful of what each person wants to share.

## Prompt 8

**Prompt:**

> How can I make the profile detail page and the add-profile preview render the same information structure so the preview feels accurate?

**How I used the output:**

I used this to compare the profile showcase and Add Profile preview. I aligned both around the same sections: profile summary, Career Roadmap, Skills & Growth, Personal Details, Ask me about, career story, and People who impacted my journey.

## Prompt 9

**Prompt:**

> Provide CSS suggestions for making a Dash form feel visually consistent, especially when Bootstrap inputs and Dash dropdowns have different default styles.

**How I used the output:**

I used this to style text inputs, textareas, and dropdowns with consistent rounded corners, borders, spacing, and selected-value bubbles. I kept the styling scoped to avoid changing unrelated parts of the app unexpectedly.

## Prompt 10

**Prompt:**

> What is a simple responsive design for a career roadmap component that shows progression without using a charting library?

**How I used the output:**

I used this to build a lightweight timeline with career steps and arrows. I added CSS so the roadmap can wrap on larger screens and stack vertically on smaller screens.

## Prompt 11

**Prompt:**

> Review this README outline for a Dash prototype. What sections should be included to explain the problem, solution, technical choices, current limitations, and future save/edit profile flow?

**How I used the output:**

I used this to organize the README around the project purpose, features, tech stack, architecture, data model, user flow, current limitations, and future improvements. I also documented that Add Profile currently previews data but does not persist it yet.

## Prompt 12

**Prompt:**

> What lightweight verification steps should I run for a single-file Dash app after changing callbacks and layout components?

**How I used the output:**

I used this to confirm basic quality checks. For this prototype, I ran Python compilation checks after code changes and manually reviewed callback inputs, states, outputs, and component IDs for consistency.

## Reflection

AI was useful as a second set of eyes for architecture, usability, callback patterns, styling consistency, and documentation. I used it to ask engineering questions and compare options, not to avoid understanding the code. I reviewed the suggestions, adapted them to the project, and made the final implementation decisions based on the app’s goals.
