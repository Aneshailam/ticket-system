# Completion Note

## What I completed
- Create a ticket (checks required fields, email and priority). The ID, status and date are created automatically.
- View all tickets and view one ticket by its ID.
- Update the status and priority of a ticket. Wrong values are rejected.
- Search by ticket ID or email. Filter by status and priority.
- Summary report with the total, Open, In Progress, Resolved and High priority counts.
- Tickets are saved in SQLite, so they are still there after restarting the app.
- Health check endpoint.
- Test evidence screenshots are in the tests_evidence folder.

## What remains incomplete
- Nothing required is missing. All the features in the assignment are working.

## Issues faced
- Python was not installed on my PC, so I installed it and fixed the PATH.
- I created a few duplicate tickets while testing. They are harmless.
- I typed a wrong ticket ID once (TCK-001 instead of TCK-1001) and the app correctly returned a 404 error.

## Assumptions
- Ticket IDs start from TCK-1001.
- The created date uses the computer's local time.
- A ticket's status can be changed to any allowed value at any time.
- An update request must include at least a status or a priority.
- I used plain SQL with the built-in sqlite3 module to keep it simple.