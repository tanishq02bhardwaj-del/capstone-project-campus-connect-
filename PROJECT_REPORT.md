# CampusConnect — Capstone Project Report

## Title
CampusConnect: Campus Event and Participation Management System

## Abstract
CampusConnect is a small web-based application designed to organize campus events and student registrations. It provides a dashboard to summarize event activity, an event exploration page with search and filtering, a registration form, event management functions, and a participant list. The application is implemented using Python and Streamlit, while JSON files provide local data storage. Its search, filtering, and sorting features demonstrate core Analysis and Design of Algorithms concepts in an accessible practical project.

## Problem Statement
Campus event information and student registrations may be managed through separate notices, forms, or spreadsheets. This can make event discovery, participant tracking, and basic reporting less convenient. CampusConnect offers a centralized prototype for these tasks.

## Objectives
1. Display campus events in one interface.
2. Allow students to search and filter events.
3. Provide a simple registration workflow.
4. Allow an organizer to add, update, and remove events.
5. Display and export participant information.
6. Demonstrate searching, sorting, filtering, and data structures.

## Proposed System
The system contains a dashboard, event browser, registration page, event manager, and participant page. Data is stored in local JSON files so the project can run without a remote database.

## Technologies Used
- Python: application logic
- Streamlit: user interface
- Pandas: tabular display and basic analysis
- JSON: local persistence

## Algorithms
### Linear Search
The application checks event name, category, venue, and description one event at a time against the user's query. If a match is found, that event is included in the search results.

**Time complexity:** O(n), where n is the number of events.

### Filtering
The application scans the event list and selects events matching a chosen category.

**Time complexity:** O(n).

### Sorting
Events are sorted by date, name, or number of registrations using Python's built-in sort.

**Average time complexity:** O(n log n).

## Data Structures
- List: collection of events and registrations
- Dictionary: fields of each event/registration
- JSON: serialized local data

## Modules
1. Dashboard — summary metrics and charts.
2. Explore Events — searching, filtering, sorting.
3. Registration — validates and records student signup.
4. Manage Events — add/edit/delete events.
5. Participants — view and export participant list.

## Testing Plan
| Test | Input / Action | Expected Result |
|---|---|---|
| Search | Search for a keyword present in event name | Matching event is displayed |
| Category filter | Choose Sports | Sports events only appear |
| Register | Enter name, ID and select event | Registration is saved and confirmation appears |
| Duplicate registration | Register same student ID for same event again | Duplicate is rejected |
| Add event | Enter valid event details | Event is added to the event list |
| Edit event | Change a field and save | Updated details appear |
| Delete event | Delete selected event | Event is removed |
| Export | Click participant CSV download | CSV file is downloaded |

## Limitations
This prototype is intended for a classroom demonstration. It does not have user authentication, cloud synchronization, or production-grade privacy/security. Data is stored on the machine where the app runs.

## Conclusion
CampusConnect demonstrates how a basic event-management workflow can be implemented using simple Python data structures and algorithmic operations. It provides practical examples of linear search, filtering, sorting, and data persistence in an easy-to-run capstone project.
