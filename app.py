import json
from pathlib import Path
from datetime import date, datetime
import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
EVENTS_FILE = DATA_DIR / "events.json"
REG_FILE = DATA_DIR / "registrations.json"

DEFAULT_EVENTS = [
    {"id": 1, "name": "TechNova 2026", "category": "Technology", "date": "2026-12-12", "venue": "Main Auditorium", "description": "A day of coding, innovation and technology talks.", "capacity": 120},
    {"id": 2, "name": "Campus Photography Walk", "category": "Arts", "date": "2026-12-08", "venue": "Campus Gardens", "description": "Explore campus and capture creative moments.", "capacity": 40},
    {"id": 3, "name": "Inter-College Football", "category": "Sports", "date": "2026-12-18", "venue": "Sports Ground", "description": "Friendly inter-college football tournament.", "capacity": 80},
    {"id": 4, "name": "Winter Cultural Night", "category": "Cultural", "date": "2026-12-20", "venue": "Open Air Stage", "description": "Music, dance and performances by students.", "capacity": 250},
    {"id": 5, "name": "Resume & Career Workshop", "category": "Workshop", "date": "2026-12-05", "venue": "Seminar Room 2", "description": "Practical tips for resumes and career preparation.", "capacity": 60},
]


def load_json(path, fallback):
    try:
        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        pass
    return fallback


def save_json(path, value):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False), encoding="utf-8")


def get_events():
    events = load_json(EVENTS_FILE, None)
    if events is None:
        events = DEFAULT_EVENTS.copy()
        save_json(EVENTS_FILE, events)
    return events


def get_regs():
    return load_json(REG_FILE, [])


def next_id(items):
    return max((item.get("id", 0) for item in items), default=0) + 1


st.set_page_config(page_title="CampusConnect | Event Hub", page_icon="🎓", layout="wide")

# UI styling
st.markdown("""
<style>
.block-container {padding-top: 1.5rem; padding-bottom: 2rem;}
[data-testid="stMetric"] {background: rgba(70, 130, 180, 0.08); padding: 15px; border-radius: 12px;}
.event-card {border: 1px solid rgba(120,120,120,.25); border-radius: 14px; padding: 15px; margin-bottom: 8px;}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("🎓 CampusConnect")
st.sidebar.caption("Campus Event & Participation Management")
page = st.sidebar.radio("Navigate", ["Dashboard", "Explore Events", "Register", "Manage Events", "Participants", "About Project"])
st.sidebar.divider()
st.sidebar.caption("ADA Capstone • Local JSON storage")

events = get_events()
registrations = get_regs()

# Helpers
def reg_count(event_id):
    return sum(1 for r in registrations if r.get("event_id") == event_id)


def event_table(rows):
    if not rows:
        st.info("No events match your selection.")
        return
    df = pd.DataFrame(rows)
    df["Registrations"] = df["id"].apply(reg_count)
    df = df.rename(columns={"name": "Event", "category": "Category", "date": "Date", "venue": "Venue", "capacity": "Capacity"})
    columns = [c for c in ["Event", "Category", "Date", "Venue", "Capacity", "Registrations"] if c in df.columns]
    st.dataframe(df[columns], use_container_width=True, hide_index=True)

if page == "Dashboard":
    st.title("📊 Campus Event Dashboard")
    st.write("Welcome! Explore campus activities and keep track of student participation.")
    today = date.today().isoformat()
    upcoming = [e for e in events if e.get("date", "") >= today]
    total_regs = len(registrations)
    active_categories = len(set(e.get("category", "Other") for e in events))
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Events", len(events))
    c2.metric("Upcoming Events", len(upcoming))
    c3.metric("Registrations", total_regs)
    c4.metric("Categories", active_categories)
    st.subheader("Upcoming events")
    upcoming_sorted = sorted(upcoming, key=lambda e: e.get("date", ""))
    if upcoming_sorted:
        for e in upcoming_sorted[:4]:
            with st.container(border=True):
                left, right = st.columns([3, 1])
                left.markdown(f"**{e['name']}** · {e['category']}")
                left.caption(f"📅 {e['date']}  |  📍 {e['venue']}")
                left.write(e.get("description", ""))
                right.metric("Registered", f"{reg_count(e['id'])}/{e.get('capacity', 0)}")
    else:
        st.info("No upcoming events currently. Add an event from Manage Events.")
    st.subheader("Participation by category")
    if events:
        cat_data = []
        for cat in sorted(set(e.get("category", "Other") for e in events)):
            cat_data.append({"Category": cat, "Events": sum(1 for e in events if e.get("category", "Other") == cat)})
        st.bar_chart(pd.DataFrame(cat_data).set_index("Category"))
    st.subheader("Most popular events")
    popularity = sorted(events, key=reg_count, reverse=True)
    if popularity:
        st.bar_chart(pd.DataFrame([{"Event": e["name"], "Registrations": reg_count(e["id"])} for e in popularity[:5]]).set_index("Event"))

elif page == "Explore Events":
    st.title("🔎 Explore Campus Events")
    categories = ["All"] + sorted(set(e.get("category", "Other") for e in events))
    f1, f2 = st.columns([2, 1])
    search = f1.text_input("Search event name or venue", placeholder="e.g. technology, auditorium")
    category = f2.selectbox("Category", categories)
    filtered = events.copy()
    if search.strip():
        query = search.lower().strip()
        # Linear search through event name, category, venue, and description.
        filtered = [e for e in filtered if query in e.get("name", "").lower() or query in e.get("category", "").lower() or query in e.get("venue", "").lower() or query in e.get("description", "").lower()]
    if category != "All":
        filtered = [e for e in filtered if e.get("category") == category]
    sort_option = st.selectbox("Sort by", ["Date (earliest first)", "Name (A–Z)", "Popularity (high to low)"])
    if sort_option == "Date (earliest first)":
        filtered.sort(key=lambda e: e.get("date", ""))
    elif sort_option == "Name (A–Z)":
        filtered.sort(key=lambda e: e.get("name", "").lower())
    else:
        filtered.sort(key=reg_count, reverse=True)
    st.caption(f"Showing {len(filtered)} event(s)")
    for e in filtered:
        with st.container(border=True):
            st.markdown(f"### {e['name']}")
            st.caption(f"{e.get('category','')} · 📅 {e.get('date','')} · 📍 {e.get('venue','')}")
            st.write(e.get("description", ""))
            st.progress(min(reg_count(e['id']) / max(int(e.get('capacity', 1)), 1), 1.0))
            st.caption(f"{reg_count(e['id'])} / {e.get('capacity', 0)} registrations")

elif page == "Register":
    st.title("📝 Student Registration")
    if not events:
        st.warning("No events are available for registration yet.")
    else:
        with st.form("register_form", clear_on_submit=True):
            student_name = st.text_input("Student name")
            student_id = st.text_input("Student ID / Roll number")
            email = st.text_input("Email (optional)")
            event_choice = st.selectbox("Choose event", [e["name"] for e in events])
            submitted = st.form_submit_button("Register", type="primary")
        if submitted:
            chosen = next(e for e in events if e["name"] == event_choice)
            if not student_name.strip() or not student_id.strip():
                st.error("Please enter your name and student ID.")
            elif any(r.get("student_id", "").lower() == student_id.strip().lower() and r.get("event_id") == chosen["id"] for r in registrations):
                st.warning("This student is already registered for this event.")
            elif reg_count(chosen["id"]) >= int(chosen.get("capacity", 0)):
                st.error("This event has reached its registration capacity.")
            else:
                registrations.append({"id": next_id(registrations), "student_name": student_name.strip(), "student_id": student_id.strip(), "email": email.strip(), "event_id": chosen["id"], "event_name": chosen["name"], "registered_at": datetime.now().strftime("%Y-%m-%d %H:%M")})
                save_json(REG_FILE, registrations)
                st.success(f"Registration successful for {chosen['name']}!")
                st.rerun()

elif page == "Manage Events":
    st.title("⚙️ Manage Events")
    st.subheader("Add a new event")
    with st.form("add_event_form", clear_on_submit=True):
        name = st.text_input("Event name")
        category = st.selectbox("Category", ["Technology", "Cultural", "Sports", "Arts", "Workshop", "Other"])
        event_date = st.date_input("Event date", value=date.today())
        venue = st.text_input("Venue")
        capacity = st.number_input("Registration capacity", min_value=1, max_value=10000, value=50)
        description = st.text_area("Description")
        add_submitted = st.form_submit_button("Add event", type="primary")
    if add_submitted:
        if not name.strip() or not venue.strip():
            st.error("Event name and venue are required.")
        else:
            events.append({"id": next_id(events), "name": name.strip(), "category": category, "date": event_date.isoformat(), "venue": venue.strip(), "description": description.strip(), "capacity": int(capacity)})
            save_json(EVENTS_FILE, events)
            st.success("Event added successfully.")
            st.rerun()
    st.divider()
    st.subheader("Edit or delete an event")
    if events:
        selected_id = st.selectbox("Select event", [e["id"] for e in events], format_func=lambda eid: next(e["name"] for e in events if e["id"] == eid))
        selected = next(e for e in events if e["id"] == selected_id)
        with st.form("edit_event_form"):
            edit_name = st.text_input("Name", value=selected.get("name", ""))
            edit_category = st.selectbox("Category", ["Technology", "Cultural", "Sports", "Arts", "Workshop", "Other"], index=["Technology", "Cultural", "Sports", "Arts", "Workshop", "Other"].index(selected.get("category", "Other")) if selected.get("category", "Other") in ["Technology", "Cultural", "Sports", "Arts", "Workshop", "Other"] else 5)
            try:
                edit_date = date.fromisoformat(selected.get("date", date.today().isoformat()))
            except ValueError:
                edit_date = date.today()
            edit_date = st.date_input("Date", value=edit_date)
            edit_venue = st.text_input("Venue", value=selected.get("venue", ""))
            edit_capacity = st.number_input("Capacity", min_value=1, max_value=10000, value=int(selected.get("capacity", 50)))
            edit_desc = st.text_area("Description", value=selected.get("description", ""))
            update = st.form_submit_button("Save changes")
        if update:
            selected.update({"name": edit_name.strip(), "category": edit_category, "date": edit_date.isoformat(), "venue": edit_venue.strip(), "capacity": int(edit_capacity), "description": edit_desc.strip()})
            save_json(EVENTS_FILE, events)
            st.success("Event updated.")
            st.rerun()
        if st.button("Delete selected event", type="secondary"):
            events = [e for e in events if e["id"] != selected_id]
            registrations = [r for r in registrations if r.get("event_id") != selected_id]
            save_json(EVENTS_FILE, events)
            save_json(REG_FILE, registrations)
            st.success("Event and its registrations deleted.")
            st.rerun()
    event_table(events)

elif page == "Participants":
    st.title("👥 Participants")
    if registrations:
        event_names = ["All Events"] + sorted(set(r.get("event_name", "") for r in registrations))
        selected_event = st.selectbox("Filter by event", event_names)
        visible = registrations if selected_event == "All Events" else [r for r in registrations if r.get("event_name") == selected_event]
        df = pd.DataFrame(visible).rename(columns={"student_name": "Student", "student_id": "Student ID", "email": "Email", "event_name": "Event", "registered_at": "Registered at"})
        cols = [c for c in ["Student", "Student ID", "Email", "Event", "Registered at"] if c in df.columns]
        st.dataframe(df[cols], use_container_width=True, hide_index=True)
        st.download_button("Download participant CSV", df[cols].to_csv(index=False).encode("utf-8"), "campusconnect_participants.csv", "text/csv")
        st.caption(f"Displayed participants: {len(visible)}")
    else:
        st.info("No student registrations yet. Add registrations from the Register page.")

elif page == "About Project":
    st.title("📚 About CampusConnect")
    st.markdown("""
    **CampusConnect** is a simple campus event and participation management application developed as an Analysis and Design of Algorithms capstone project.

    **Problem:** Campus events and registrations can be difficult to track when information is scattered across notices and spreadsheets.

    **Objective:** Provide a central place to browse events, register students, and review participation.

    **Algorithms and techniques:**
    - Linear search for matching event details.
    - Sorting by date, name, and registration popularity.
    - Filtering by event category.
    - List and dictionary data structures.
    - JSON file storage for persistence.

    **Technology:** Python, Streamlit, Pandas, JSON, and Streamlit charting.
    """)
    st.subheader("Algorithm analysis")
    st.table(pd.DataFrame([{"Operation": "Linear search", "Time complexity": "O(n)"}, {"Operation": "Filtering", "Time complexity": "O(n)"}, {"Operation": "Sorting", "Time complexity": "O(n log n)"}, {"Operation": "Appending an item", "Time complexity": "O(1) amortized"}]))
    st.caption("Student project demo. Data is saved locally in the data folder.")
