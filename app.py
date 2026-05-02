"""
GrowthMap — a team web app for career growth, collaboration, and human connection.

Run locally:
    pip install -r requirements.txt
    python app.py
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

import dash
from dash import Dash, Input, Output, State, dcc, html
import dash_bootstrap_components as dbc


@dataclass(frozen=True)
class TeamMember:
    id: str
    name: str
    role: str
    location: str
    headline: str
    bio: str
    skills: List[str]
    wants_to_learn: List[str]
    interests: List[str]
    ask_me_about: List[str]
    career_path: List[str]
    favorite_song: str
    current_obsession: str
    allergies: str
    impacted_by: List[str]
    story: str


TEAM: Dict[str, TeamMember] = {
    "lizbeth": TeamMember(
        id="lizbeth",
        name="Lizbeth Jurado",
        role="Software Developer Rotation Candidate",
        location="Austin, TX",
        headline="Builder of internal tools, automation workflows, and people-centered systems.",
        bio=(
            "Lizbeth enjoys turning manual team workflows into thoughtful web apps. "
            "Her path moved from support and operations into software development, giving her a strong "
            "sense of how tools impact real people day to day."
        ),
        skills=["Python", "Dash", "Flask", "SQL", "Snowflake", "Documentation", "Automation", "User Research"],
        wants_to_learn=["Swift", "AI-assisted development", "System design", "CI/CD"],
        interests=["Concerts", "Photography", "Cooking", "Dogs", "Career growth"],
        ask_me_about=["Dash apps", "Rotation tooling", "Python automation", "Career pivots"],
        career_path=["AppleCare Advisor", "Operations", "Software Developer Rotation", "Internal Tools Builder"],
        favorite_song="When Am I Gonna Lose You — Local Natives",
        current_obsession="Building apps that feel useful and personal",
        allergies="No known food allergies listed",
        impacted_by=["maya", "jordan"],
        story="A great conversation with mentors helped her see that technical growth can come from curiosity, documentation, and solving real workflow problems.",
    ),
    "maya": TeamMember(
        id="maya",
        name="Maya Chen",
        role="Senior Software Developer",
        location="Cupertino, CA",
        headline="Full-stack engineer focused on resilient prototypes and clean handoffs.",
        bio="Maya helps teams move ideas from concept to review-ready prototypes with strong testing and documentation habits.",
        skills=["Python", "React", "APIs", "Testing", "CI/CD", "System design", "Mentorship"],
        wants_to_learn=["Data visualization", "Prompt engineering", "Leadership"],
        interests=["Cafés", "Hiking", "Design systems", "Books"],
        ask_me_about=["Prototype architecture", "Code reviews", "Testing strategy", "Mentorship"],
        career_path=["QA Engineer", "Backend Developer", "Full-stack Developer", "Senior Developer"],
        favorite_song="Sweet Disposition — The Temper Trap",
        current_obsession="Making prototypes easier to hand off",
        allergies="Dairy sensitivity",
        impacted_by=["sam", "nina"],
        story="Maya learned that the best prototypes are not just fast. They are documented well enough for another person to continue confidently.",
    ),
    "jordan": TeamMember(
        id="jordan",
        name="Jordan Patel",
        role="Data Engineer",
        location="Austin, TX",
        headline="Data pipeline builder who loves making messy data reliable.",
        bio="Jordan works across data validation, analytics, and automation to help teams trust their reporting.",
        skills=["SQL", "Snowflake", "Python", "Data validation", "Dashboards", "ETL"],
        wants_to_learn=["Machine learning", "Frontend design", "Product thinking"],
        interests=["Basketball", "Music", "Food trucks", "Volunteering"],
        ask_me_about=["Snowflake", "Data quality", "SQL debugging", "Analytics dashboards"],
        career_path=["Support Analyst", "BI Analyst", "Data Engineer"],
        favorite_song="Texas Sun — Khruangbin & Leon Bridges",
        current_obsession="Finding better ways to explain data quality issues",
        allergies="Peanuts",
        impacted_by=["maya"],
        story="Jordan’s growth accelerated after learning to explain technical risk in simple language for non-technical partners.",
    ),
    "nina": TeamMember(
        id="nina",
        name="Nina Rodriguez",
        role="Product Program Manager",
        location="Remote",
        headline="Connector between people, process, and product decisions.",
        bio="Nina helps teams define scope, reduce ambiguity, and communicate priorities clearly.",
        skills=["Roadmapping", "Requirements", "Stakeholder management", "Documentation", "Facilitation"],
        wants_to_learn=["Python", "Data storytelling", "AI workflows"],
        interests=["Pilates", "Travel", "Podcasts", "Team rituals"],
        ask_me_about=["Requirements", "Project planning", "Cross-functional communication"],
        career_path=["Operations Coordinator", "Project Manager", "Product Program Manager"],
        favorite_song="Good Days — SZA",
        current_obsession="Building team rituals that people actually enjoy",
        allergies="Gluten-free preference",
        impacted_by=["maya"],
        story="Nina believes career growth happens faster when people understand both the work and the humans behind the work.",
    ),
    "sam": TeamMember(
        id="sam",
        name="Sam Brooks",
        role="Engineering Manager",
        location="Austin, TX",
        headline="Manager focused on coaching, clarity, and sustainable engineering habits.",
        bio="Sam supports engineers by helping them turn ambiguous ideas into focused plans and measurable outcomes.",
        skills=["Leadership", "Coaching", "Architecture", "Hiring", "Feedback", "Strategy"],
        wants_to_learn=["New AI development tools", "Inclusive team rituals"],
        interests=["Running", "Movies", "Mentoring", "Austin food spots"],
        ask_me_about=["Career growth", "Feedback", "Technical leadership", "Interview prep"],
        career_path=["Software Engineer", "Tech Lead", "Engineering Manager"],
        favorite_song="Dog Days Are Over — Florence + The Machine",
        current_obsession="Helping people tell stronger career stories",
        allergies="Shellfish",
        impacted_by=["maya", "nina"],
        story="Sam’s best mentors did not just give answers; they asked questions that made the next step clearer.",
    ),
}


app: Dash = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP, dbc.icons.BOOTSTRAP],
    suppress_callback_exceptions=True,
)
server = app.server
app.title = "GrowthMap"


def all_unique(values: List[List[str]]) -> List[str]:
    return sorted({item for sublist in values for item in sublist})


ALL_SKILLS = all_unique([member.skills for member in TEAM.values()])
ALL_LEARNING_GOALS = all_unique([member.wants_to_learn for member in TEAM.values()])
ALL_INTERESTS = all_unique([member.interests for member in TEAM.values()])
ALL_CAREER_STEPS = all_unique([member.career_path for member in TEAM.values()])
ALL_CONVERSATION_TOPICS = all_unique([member.ask_me_about for member in TEAM.values()])
ALL_TEAMMATE_NAMES = sorted(member.name for member in TEAM.values())


def score_connection(current: TeamMember, candidate: TeamMember) -> int:
    if current.id == candidate.id:
        return -1
    score = 0
    score += 3 * len(set(current.wants_to_learn) & set(candidate.skills))
    score += 2 * len(set(current.skills) & set(candidate.skills))
    score += 2 * len(set(current.interests) & set(candidate.interests))
    if candidate.id in current.impacted_by:
        score += 5
    return score


def recommended_people(member: TeamMember, limit: int = 3) -> List[TeamMember]:
    ranked = sorted(TEAM.values(), key=lambda other: score_connection(member, other), reverse=True)
    return [person for person in ranked if person.id != member.id][:limit]


def skill_option(skill: str) -> dict[str, str]:
    return {"label": skill, "value": skill}


PERSONAL_TOPIC_OPTIONS = [
    {"label": "Favorite song of the week", "value": "song"},
    {"label": "Allergies / dietary preferences", "value": "allergies"},
    {"label": "Current obsession", "value": "obsession"},
    {"label": "Hobbies or interests", "value": "hobbies"},
    {"label": "Favorite food or coffee order", "value": "food"},
    {"label": "Fun fact", "value": "fun_fact"},
    {"label": "Pets", "value": "pets"},
    {"label": "Weekend activity", "value": "weekend"},
    {"label": "Other personal note", "value": "personal_note"},
]


def personal_field_style(is_visible: bool) -> Dict[str, str]:
    return {} if is_visible else {"display": "none"}


def tag_badge(text: str, color: str = "light") -> html.Span:
    return html.Span(text, className=f"tag tag-{color}")


def navbar() -> dbc.Navbar:
    return dbc.Navbar(
        dbc.Container(
            [
                dbc.NavbarBrand([html.Span("GrowthMap", className="brand-title"), html.Span("Connect • Learn • Grow", className="brand-subtitle")], href="/"),
                dbc.Nav(
                    [
                        dbc.NavLink("Home", href="/"),
                        dbc.NavLink("Discover", href="/discover"),
                        dbc.NavLink("Add Profile", href="/add-profile"),
                    ],
                    className="ms-auto",
                ),
            ]
        ),
        color="white",
        className="navbar-shadow",
    )


def profile_card(member: TeamMember) -> dbc.Card:
    return dbc.Card(
        dbc.CardBody(
            [
                html.Div(member.name[:1], className="avatar"),
                html.H4(member.name, className="mt-3 mb-1"),
                html.P(member.role, className="muted mb-1"),
                html.P(member.headline, className="small-text"),
                html.Div([tag_badge(skill) for skill in member.skills[:4]], className="tag-row"),
                dbc.Button("View Profile", href=f"/profile/{member.id}", color="dark", className="mt-3 w-100"),
            ]
        ),
        className="profile-card h-100",
    )


def career_roadmap(steps: List[str]) -> html.Div:
    timeline_items = []
    for index, step in enumerate(steps):
        timeline_items.append(
            html.Div(
                html.Span(step, className="roadmap-label"),
                className="roadmap-step",
            )
        )
        if index < len(steps) - 1:
            timeline_items.append(html.Span("→", className="roadmap-arrow", **{"aria-hidden": "true"}))

    return html.Div(timeline_items, className="roadmap")


def profile_personal_details(member: TeamMember) -> html.Div:
    return html.Div(
        [
            html.P(f"Favorite song: {member.favorite_song}"),
            html.P(f"Current obsession: {member.current_obsession}"),
            html.P(f"Allergies / dietary notes: {member.allergies}"),
            html.Div([tag_badge(i, "green") for i in member.interests], className="tag-row"),
        ]
    )


def layout_home() -> html.Div:
    return html.Div(
        [
            navbar(),
            dbc.Container(
                [
                    html.Section(
                        [
                            html.H1("GrowthMap", className="hero-title"),
                            html.P(
                                "Large teams can make career growth easier when people know who to learn from and what stories are worth sharing.",
                                className="hero-text",
                            ),
                            html.Div(
                                [
                                    dbc.Button("Explore Team", href="/discover", color="dark", size="lg", className="me-2"),
                                    dbc.Button("Add Profile", href="/add-profile", color="secondary", outline=True, size="lg"),
                                ],
                                className="mt-4",
                            ),
                        ],
                        className="hero-row hero-simple",
                    ),
                    html.H2("Featured teammates", className="section-title"),
                    dbc.Row([dbc.Col(profile_card(member), md=4, className="mb-4") for member in TEAM.values()][:3]),
                ],
                className="page-container",
            ),
        ]
    )


def layout_discover() -> html.Div:
    return html.Div(
        [
            navbar(),
            dbc.Container(
                [
                    html.H1("Discover teammates", className="page-title"),
                    html.P("Search by name, role, skill, interest, or conversation topic.", className="muted"),
                    dbc.Card(
                        dbc.CardBody(
                            dbc.Row(
                                [
                                    dbc.Col(dbc.Input(id="search-input", placeholder="Try Python, mentorship, concerts, SQL...", type="text"), md=6),
                                    dbc.Col(dcc.Dropdown(id="skill-filter", options=[{"label": s, "value": s} for s in ALL_SKILLS], placeholder="Filter by skill"), md=3),
                                    dbc.Col(dcc.Dropdown(id="interest-filter", options=[{"label": i, "value": i} for i in ALL_INTERESTS], placeholder="Filter by interest"), md=3),
                                ],
                                className="g-3",
                            )
                        ),
                        className="filter-card mb-4",
                    ),
                    html.Div(id="member-results"),
                ],
                className="page-container",
            ),
        ]
    )


def layout_profile(member_id: str) -> html.Div:
    member = TEAM.get(member_id, TEAM["lizbeth"])
    recs = recommended_people(member)
    impacted = [TEAM[mid] for mid in member.impacted_by if mid in TEAM]

    return html.Div(
        [
            navbar(),
            dbc.Container(
                [
                    dbc.Button("← Back to Discover", href="/discover", color="link", className="mb-3 px-0"),
                    dbc.Row(
                        [
                            dbc.Col(
                                dbc.Card(
                                    dbc.CardBody(
                                        [
                                            html.Div(member.name[:1], className="avatar avatar-large"),
                                            html.H1(member.name, className="mt-3"),
                                            html.P(member.role, className="role-text"),
                                            html.P(member.location, className="muted"),
                                            html.P(member.bio),
                                        ]
                                    ),
                                    className="profile-main-card",
                                ),
                                md=4,
                            ),
                            dbc.Col(
                                [
                                    dbc.Card(dbc.CardBody([html.H4("Career Roadmap"), career_roadmap(member.career_path)]), className="mb-4"),
                                    dbc.Card(dbc.CardBody([html.H4("Skills & Growth"), html.H6("Can help with"), html.Div([tag_badge(s) for s in member.skills], className="tag-row"), html.H6("Wants to learn", className="mt-3"), html.Div([tag_badge(s, "blue") for s in member.wants_to_learn], className="tag-row")]), className="mb-4"),
                                    dbc.Card(dbc.CardBody([html.H4("Personal Details"), profile_personal_details(member)]), className="mb-4"),
                                ],
                                md=8,
                            ),
                        ]
                    ),
                    dbc.Row(
                        [
                            dbc.Col(
                                dbc.Card(
                                    dbc.CardBody(
                                        [
                                            html.H4("Ask me about"),
                                            html.Div([tag_badge(topic) for topic in member.ask_me_about], className="tag-row"),
                                            html.Hr(),
                                            html.H5("A story from my journey"),
                                            html.P(member.story),
                                        ]
                                    )
                                ),
                                md=6,
                                className="mb-4",
                            ),
                            dbc.Col(
                                dbc.Card(
                                    dbc.CardBody(
                                        [
                                            html.H4("People who impacted my journey"),
                                            html.P("Career growth often happens through people. These teammates helped shape this person’s path.", className="muted"),
                                            html.Div([mini_person_card(p) for p in impacted] or [html.P("No journey connections added yet.")]),
                                        ]
                                    )
                                ),
                                md=6,
                                className="mb-4",
                            ),
                        ]
                    ),
                    dbc.Card(
                        dbc.CardBody(
                            [
                                html.H4("People you may want to connect with"),
                                html.P("Suggested based on shared skills, learning goals, interests, and journey connections.", className="muted"),
                                dbc.Row([dbc.Col(profile_card(person), md=4, className="mb-3") for person in recs]),
                            ]
                        ),
                        className="mb-5",
                    ),
                ],
                className="page-container",
            ),
        ]
    )


def mini_person_card(member: TeamMember) -> html.Div:
    return html.Div(
        [
            html.Div(member.name[:1], className="mini-avatar"),
            html.Div([html.A(member.name, href=f"/profile/{member.id}", className="mini-name"), html.P(member.role, className="mini-role")]),
        ],
        className="mini-person",
    )


def layout_add_profile() -> html.Div:
    return html.Div(
        [
            navbar(),
            dbc.Container(
                [
                    html.H1("Add a profile", className="page-title"),
                    html.P("Prototype form: enter a teammate profile to preview how the app could collect professional and personal context.", className="muted"),
                    dbc.Card(
                        dbc.CardBody(
                            [
                                dbc.Row(
                                    [
                                        dbc.Col(dbc.Input(id="new-name", placeholder="Name"), md=6),
                                        dbc.Col(dbc.Input(id="new-role", placeholder="Role"), md=6),
                                    ],
                                    className="g-3 mb-3",
                                ),
                                dbc.Input(id="new-location", placeholder="Location", className="mb-3"),
                                dbc.Textarea(id="new-bio", placeholder="Short career story or bio", className="mb-3"),
                                dcc.Dropdown(
                                    id="new-career-path",
                                    options=[skill_option(step) for step in ALL_CAREER_STEPS],
                                    value=[],
                                    multi=True,
                                    searchable=True,
                                    placeholder="Add career roadmap steps in order...",
                                    className="mb-3 skill-picker",
                                ),
                                dcc.Dropdown(
                                    id="new-skills",
                                    options=[skill_option(skill) for skill in ALL_SKILLS],
                                    value=[],
                                    multi=True,
                                    searchable=True,
                                    placeholder="Search skills or type a new one...",
                                    className="mb-3 skill-picker",
                                ),
                                dcc.Dropdown(
                                    id="new-learn",
                                    options=[skill_option(skill) for skill in ALL_LEARNING_GOALS],
                                    value=[],
                                    multi=True,
                                    searchable=True,
                                    placeholder="Search learning goals or type a new one...",
                                    className="mb-3 skill-picker",
                                ),
                                dcc.Dropdown(
                                    id="new-ask-about",
                                    options=[skill_option(topic) for topic in ALL_CONVERSATION_TOPICS],
                                    value=[],
                                    multi=True,
                                    searchable=True,
                                    placeholder="Search or add topics this person is comfortable discussing...",
                                    className="mb-3 skill-picker",
                                ),
                                dbc.Textarea(id="new-story", placeholder="A story from their career journey", className="mb-3"),
                                dcc.Dropdown(
                                    id="new-impacted-by",
                                    options=[skill_option(name) for name in ALL_TEAMMATE_NAMES],
                                    value=[],
                                    multi=True,
                                    searchable=True,
                                    placeholder="Search or add people who impacted this career journey...",
                                    className="mb-3 skill-picker",
                                ),
                                html.H5("Personal details", className="mt-4"),
                                html.P("Choose the non-professional details this teammate wants to share.", className="muted small-text"),
                                dcc.Dropdown(
                                    id="personal-topics",
                                    options=PERSONAL_TOPIC_OPTIONS,
                                    value=["song", "allergies"],
                                    multi=True,
                                    searchable=True,
                                    placeholder="Select personal details to include...",
                                    className="mb-3 skill-picker",
                                ),
                                html.Div(
                                    [
                                        dbc.Label("Favorite song of the week"),
                                        dbc.Input(id="new-song", placeholder="Song and artist"),
                                    ],
                                    id="personal-song-field",
                                    className="mb-3",
                                ),
                                html.Div(
                                    [
                                        dbc.Label("Allergies / dietary preferences"),
                                        dbc.Input(id="new-allergies", placeholder="Allergies or dietary notes"),
                                    ],
                                    id="personal-allergies-field",
                                    className="mb-3",
                                ),
                                html.Div(
                                    [
                                        dbc.Label("Current obsession"),
                                        dbc.Input(id="new-obsession", placeholder="Something they are excited about lately"),
                                    ],
                                    id="personal-obsession-field",
                                    className="mb-3",
                                    style={"display": "none"},
                                ),
                                html.Div(
                                    [
                                        dbc.Label("Hobbies or interests"),
                                        dbc.Input(id="new-hobbies", placeholder="Hobbies, interests, or conversation starters"),
                                    ],
                                    id="personal-hobbies-field",
                                    className="mb-3",
                                    style={"display": "none"},
                                ),
                                html.Div(
                                    [
                                        dbc.Label("Favorite food or coffee order"),
                                        dbc.Input(id="new-food", placeholder="Favorite snack, meal, or coffee order"),
                                    ],
                                    id="personal-food-field",
                                    className="mb-3",
                                    style={"display": "none"},
                                ),
                                html.Div(
                                    [
                                        dbc.Label("Fun fact"),
                                        dbc.Input(id="new-fun-fact", placeholder="A small personal fact they want teammates to know"),
                                    ],
                                    id="personal-fun-fact-field",
                                    className="mb-3",
                                    style={"display": "none"},
                                ),
                                html.Div(
                                    [
                                        dbc.Label("Pets"),
                                        dbc.Input(id="new-pets", placeholder="Pets or pet stories"),
                                    ],
                                    id="personal-pets-field",
                                    className="mb-3",
                                    style={"display": "none"},
                                ),
                                html.Div(
                                    [
                                        dbc.Label("Weekend activity"),
                                        dbc.Input(id="new-weekend", placeholder="What they like doing outside work"),
                                    ],
                                    id="personal-weekend-field",
                                    className="mb-3",
                                    style={"display": "none"},
                                ),
                                html.Div(
                                    [
                                        dbc.Label("Other personal note"),
                                        dbc.Input(id="new-personal-note", placeholder="Anything else they want to share"),
                                    ],
                                    id="personal-note-field",
                                    className="mb-3",
                                    style={"display": "none"},
                                ),
                                dbc.Button("Preview Profile", id="preview-button", color="dark"),
                            ]
                        ),
                        className="mb-4 add-profile-card",
                    ),
                    html.Div(id="profile-preview"),
                ],
                className="page-container",
            ),
        ]
    )


app.layout = html.Div([dcc.Location(id="url"), html.Div(id="page-content")])


@app.callback(Output("page-content", "children"), Input("url", "pathname"))
def route(pathname: str):
    if pathname == "/discover":
        return layout_discover()
    if pathname == "/add-profile":
        return layout_add_profile()
    if pathname and pathname.startswith("/profile/"):
        return layout_profile(pathname.split("/")[-1])
    return layout_home()


@app.callback(
    Output("member-results", "children"),
    Input("search-input", "value"),
    Input("skill-filter", "value"),
    Input("interest-filter", "value"),
)
def filter_members(query: str | None, skill: str | None, interest: str | None):
    query_text = (query or "").lower().strip()
    results: List[TeamMember] = []

    for member in TEAM.values():
        searchable = " ".join(
            [
                member.name,
                member.role,
                member.headline,
                member.bio,
                " ".join(member.skills),
                " ".join(member.wants_to_learn),
                " ".join(member.interests),
                " ".join(member.ask_me_about),
            ]
        ).lower()
        matches_query = not query_text or query_text in searchable
        matches_skill = not skill or skill in member.skills
        matches_interest = not interest or interest in member.interests
        if matches_query and matches_skill and matches_interest:
            results.append(member)

    if not results:
        return dbc.Alert("No teammates matched that search yet. Try a different skill, role, or interest.", color="warning")

    return dbc.Row([dbc.Col(profile_card(member), md=4, className="mb-4") for member in results])


def update_creatable_skill_options(
    search_value: str | None,
    selected_skills: List[str] | None,
    base_options: List[str],
):
    option_values = {skill.lower(): skill for skill in base_options}
    for skill in selected_skills or []:
        clean_skill = skill.strip()
        if clean_skill:
            option_values[clean_skill.lower()] = clean_skill

    typed_skill = (search_value or "").strip()
    if typed_skill:
        option_values.setdefault(typed_skill.lower(), typed_skill)

    return [skill_option(skill) for skill in sorted(option_values.values(), key=str.lower)]


@app.callback(
    Output("new-skills", "options"),
    Input("new-skills", "search_value"),
    Input("new-skills", "value"),
)
def update_new_skill_options(search_value: str | None, selected_skills: List[str] | None):
    return update_creatable_skill_options(search_value, selected_skills, ALL_SKILLS)


@app.callback(
    Output("new-learn", "options"),
    Input("new-learn", "search_value"),
    Input("new-learn", "value"),
)
def update_new_learning_options(search_value: str | None, selected_skills: List[str] | None):
    return update_creatable_skill_options(search_value, selected_skills, ALL_LEARNING_GOALS)


@app.callback(
    Output("new-career-path", "options"),
    Input("new-career-path", "search_value"),
    Input("new-career-path", "value"),
)
def update_new_career_path_options(search_value: str | None, selected_steps: List[str] | None):
    return update_creatable_skill_options(search_value, selected_steps, ALL_CAREER_STEPS)


@app.callback(
    Output("new-ask-about", "options"),
    Input("new-ask-about", "search_value"),
    Input("new-ask-about", "value"),
)
def update_new_ask_about_options(search_value: str | None, selected_topics: List[str] | None):
    return update_creatable_skill_options(search_value, selected_topics, ALL_CONVERSATION_TOPICS)


@app.callback(
    Output("new-impacted-by", "options"),
    Input("new-impacted-by", "search_value"),
    Input("new-impacted-by", "value"),
)
def update_new_impacted_by_options(search_value: str | None, selected_people: List[str] | None):
    return update_creatable_skill_options(search_value, selected_people, ALL_TEAMMATE_NAMES)


@app.callback(
    Output("personal-song-field", "style"),
    Output("personal-allergies-field", "style"),
    Output("personal-obsession-field", "style"),
    Output("personal-hobbies-field", "style"),
    Output("personal-food-field", "style"),
    Output("personal-fun-fact-field", "style"),
    Output("personal-pets-field", "style"),
    Output("personal-weekend-field", "style"),
    Output("personal-note-field", "style"),
    Input("personal-topics", "value"),
)
def toggle_personal_fields(selected_topics: List[str] | None):
    selected = set(selected_topics or [])
    return [
        personal_field_style("song" in selected),
        personal_field_style("allergies" in selected),
        personal_field_style("obsession" in selected),
        personal_field_style("hobbies" in selected),
        personal_field_style("food" in selected),
        personal_field_style("fun_fact" in selected),
        personal_field_style("pets" in selected),
        personal_field_style("weekend" in selected),
        personal_field_style("personal_note" in selected),
    ]


@app.callback(
    Output("profile-preview", "children"),
    Input("preview-button", "n_clicks"),
    State("new-name", "value"),
    State("new-role", "value"),
    State("new-location", "value"),
    State("new-bio", "value"),
    State("new-career-path", "value"),
    State("new-skills", "value"),
    State("new-learn", "value"),
    State("new-ask-about", "value"),
    State("new-story", "value"),
    State("new-impacted-by", "value"),
    State("personal-topics", "value"),
    State("new-song", "value"),
    State("new-allergies", "value"),
    State("new-obsession", "value"),
    State("new-hobbies", "value"),
    State("new-food", "value"),
    State("new-fun-fact", "value"),
    State("new-pets", "value"),
    State("new-weekend", "value"),
    State("new-personal-note", "value"),
    prevent_initial_call=True,
)
def preview_profile(
    n_clicks,
    name,
    role,
    location,
    bio,
    career_path,
    skills,
    learn,
    ask_about,
    story,
    impacted_by,
    personal_topics,
    song,
    allergies,
    obsession,
    hobbies,
    food,
    fun_fact,
    pets,
    weekend,
    personal_note,
):
    career_steps = [s.strip() for s in career_path or [] if s.strip()]
    skill_list = [s.strip() for s in skills or [] if s.strip()]
    learn_list = [s.strip() for s in learn or [] if s.strip()]
    ask_about_list = [s.strip() for s in ask_about or [] if s.strip()]
    impacted_by_list = [s.strip() for s in impacted_by or [] if s.strip()]
    selected_personal_topics = set(personal_topics or [])
    personal_values = {
        "song": ("Favorite song", song),
        "allergies": ("Allergies / dietary notes", allergies),
        "obsession": ("Current obsession", obsession),
        "hobbies": ("Hobbies or interests", hobbies),
        "food": ("Favorite food or coffee order", food),
        "fun_fact": ("Fun fact", fun_fact),
        "pets": ("Pets", pets),
        "weekend": ("Weekend activity", weekend),
        "personal_note": ("Personal note", personal_note),
    }
    personal_details = [
        html.P(f"{label}: {value or 'Not added yet'}")
        for topic, (label, value) in personal_values.items()
        if topic in selected_personal_topics
    ]

    return html.Div(
        [
            dbc.Card(
                dbc.CardBody(
                    [
                        html.H3(name or "New Teammate"),
                        html.P(role or "Role not listed", className="role-text"),
                        html.P(location or "Location not listed", className="muted"),
                        html.P(bio or "No bio added yet."),
                    ]
                ),
                className="preview-card mb-4",
            ),
            dbc.Row(
                [
                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody(
                                [
                                    html.H4("Career Roadmap"),
                                    career_roadmap(career_steps) if career_steps else html.P("No career roadmap added yet."),
                                ]
                            )
                        ),
                        md=12,
                        className="mb-4",
                    ),
                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody(
                                [
                                    html.H4("Skills & Growth"),
                                    html.H6("Can help with"),
                                    html.Div([tag_badge(s) for s in skill_list] or [html.P("No skills added yet.")], className="tag-row"),
                                    html.H6("Wants to learn", className="mt-3"),
                                    html.Div([tag_badge(s, "blue") for s in learn_list] or [html.P("No learning goals added yet.")], className="tag-row"),
                                ]
                            )
                        ),
                        md=6,
                        className="mb-4",
                    ),
                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody(
                                [
                                    html.H4("Personal Details"),
                                    html.Div(personal_details or [html.P("No personal details selected yet.")]),
                                ]
                            )
                        ),
                        md=6,
                        className="mb-4",
                    ),
                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody(
                                [
                                    html.H4("Ask me about"),
                                    html.Div([tag_badge(topic) for topic in ask_about_list] or [html.P("No conversation topics added yet.")], className="tag-row"),
                                    html.Hr(),
                                    html.H5("A story from my journey"),
                                    html.P(story or "No journey story added yet."),
                                ]
                            )
                        ),
                        md=12,
                        className="mb-4",
                    ),
                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody(
                                [
                                    html.H4("People who impacted my journey"),
                                    html.P("Career growth often happens through people. These teammates helped shape this person's path.", className="muted"),
                                    html.Div(
                                        [html.Div([html.Div(person[:1], className="mini-avatar"), html.Div([html.P(person, className="mini-role mb-0")])], className="mini-person") for person in impacted_by_list]
                                        or [html.P("No journey connections added yet.")]
                                    ),
                                ]
                            )
                        ),
                        md=12,
                    ),
                ]
            ),
            html.P("Note: This prototype previews the profile but does not persist new data yet.", className="muted mt-3"),
        ],
        className="profile-preview",
    )


if __name__ == "__main__":
    app.run(debug=True)
