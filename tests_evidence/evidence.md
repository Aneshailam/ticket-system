### 1. Health check
```
GET /health
{
  "status": "ok"
}
HTTP status: 200
```

### 2a. Create ticket (High)
```
POST /tickets
Body: {"customer_name":"Anita Kumar","email":"anita@example.com","subject":"Unable to log in","description":"Password reset link is not working.","priority":"High"}
{
  "ticket_id": "TCK-1001",
  "customer_name": "Anita Kumar",
  "email": "anita@example.com",
  "subject": "Unable to log in",
  "description": "Password reset link is not working.",
  "priority": "High",
  "status": "Open",
  "created_at": "2026-11-30T14:13:19"
}
HTTP status: 201
```

### 2b. Create ticket (Medium)
```
POST /tickets
Body: {"customer_name":"Ravi Shankar","email":"ravi@example.com","subject":"Invoice amount incorrect","description":"October invoice shows a duplicate charge.","priority":"Medium"}
{
  "ticket_id": "TCK-1002",
  "customer_name": "Ravi Shankar",
  "email": "ravi@example.com",
  "subject": "Invoice amount incorrect",
  "description": "October invoice shows a duplicate charge.",
  "priority": "Medium",
  "status": "Open",
  "created_at": "2026-11-30T14:13:19"
}
HTTP status: 201
```

### 2c. Create ticket (Low)
```
POST /tickets
Body: {"customer_name":"Meena Iyer","email":"meena@example.com","subject":"Change profile photo","description":"Profile photo upload button is greyed out.","priority":"Low"}
{
  "ticket_id": "TCK-1003",
  "customer_name": "Meena Iyer",
  "email": "meena@example.com",
  "subject": "Change profile photo",
  "description": "Profile photo upload button is greyed out.",
  "priority": "Low",
  "status": "Open",
  "created_at": "2026-11-30T14:13:19"
}
HTTP status: 201
```

### 3a. List all tickets
```
GET /tickets
[
  {
    "ticket_id": "TCK-1001",
    "customer_name": "Anita Kumar",
    "email": "anita@example.com",
    "subject": "Unable to log in",
    "description": "Password reset link is not working.",
    "priority": "High",
    "status": "Open",
    "created_at": "2026-11-30T14:13:19"
  },
  {
    "ticket_id": "TCK-1002",
    "customer_name": "Ravi Shankar",
    "email": "ravi@example.com",
    "subject": "Invoice amount incorrect",
    "description": "October invoice shows a duplicate charge.",
    "priority": "Medium",
    "status": "Open",
    "created_at": "2026-11-30T14:13:19"
  },
  {
    "ticket_id": "TCK-1003",
    "customer_name": "Meena Iyer",
    "email": "meena@example.com",
    "subject": "Change profile photo",
    "description": "Profile photo upload button is greyed out.",
    "priority": "Low",
    "status": "Open",
    "created_at": "2026-11-30T14:13:19"
  }
]
HTTP status: 200
```

### 3b. Get one ticket by ID
```
GET /tickets/TCK-1001
{
  "ticket_id": "TCK-1001",
  "customer_name": "Anita Kumar",
  "email": "anita@example.com",
  "subject": "Unable to log in",
  "description": "Password reset link is not working.",
  "priority": "High",
  "status": "Open",
  "created_at": "2026-11-30T14:13:19"
}
HTTP status: 200
```

### 4a. Update status to In Progress
```
PATCH /tickets/TCK-1002
Body: {"status":"In Progress"}
{
  "ticket_id": "TCK-1002",
  "customer_name": "Ravi Shankar",
  "email": "ravi@example.com",
  "subject": "Invoice amount incorrect",
  "description": "October invoice shows a duplicate charge.",
  "priority": "Medium",
  "status": "In Progress",
  "created_at": "2026-11-30T14:13:19"
}
HTTP status: 200
```

### 4b. Update priority to High
```
PATCH /tickets/TCK-1003
Body: {"priority":"High"}
{
  "ticket_id": "TCK-1003",
  "customer_name": "Meena Iyer",
  "email": "meena@example.com",
  "subject": "Change profile photo",
  "description": "Profile photo upload button is greyed out.",
  "priority": "High",
  "status": "Open",
  "created_at": "2026-11-30T14:13:19"
}
HTTP status: 200
```

### 4c. Update status to Resolved
```
PATCH /tickets/TCK-1003
Body: {"status":"Resolved"}
{
  "ticket_id": "TCK-1003",
  "customer_name": "Meena Iyer",
  "email": "meena@example.com",
  "subject": "Change profile photo",
  "description": "Profile photo upload button is greyed out.",
  "priority": "High",
  "status": "Resolved",
  "created_at": "2026-11-30T14:13:19"
}
HTTP status: 200
```

### 5a. Filter by status=In Progress
```
GET /tickets?status=In%20Progress
[
  {
    "ticket_id": "TCK-1002",
    "customer_name": "Ravi Shankar",
    "email": "ravi@example.com",
    "subject": "Invoice amount incorrect",
    "description": "October invoice shows a duplicate charge.",
    "priority": "Medium",
    "status": "In Progress",
    "created_at": "2026-11-30T14:13:19"
  }
]
HTTP status: 200
```

### 5b. Filter by priority=High
```
GET /tickets?priority=High
[
  {
    "ticket_id": "TCK-1001",
    "customer_name": "Anita Kumar",
    "email": "anita@example.com",
    "subject": "Unable to log in",
    "description": "Password reset link is not working.",
    "priority": "High",
    "status": "Open",
    "created_at": "2026-11-30T14:13:19"
  },
  {
    "ticket_id": "TCK-1003",
    "customer_name": "Meena Iyer",
    "email": "meena@example.com",
    "subject": "Change profile photo",
    "description": "Profile photo upload button is greyed out.",
    "priority": "High",
    "status": "Resolved",
    "created_at": "2026-11-30T14:13:19"
  }
]
HTTP status: 200
```

### 5c. Search by email
```
GET /tickets?email=anita@example.com
[
  {
    "ticket_id": "TCK-1001",
    "customer_name": "Anita Kumar",
    "email": "anita@example.com",
    "subject": "Unable to log in",
    "description": "Password reset link is not working.",
    "priority": "High",
    "status": "Open",
    "created_at": "2026-11-30T14:13:19"
  }
]
HTTP status: 200
```

### 5d. Search by ticket ID
```
GET /tickets?ticket_id=TCK-1002
[
  {
    "ticket_id": "TCK-1002",
    "customer_name": "Ravi Shankar",
    "email": "ravi@example.com",
    "subject": "Invoice amount incorrect",
    "description": "October invoice shows a duplicate charge.",
    "priority": "Medium",
    "status": "In Progress",
    "created_at": "2026-11-30T14:13:19"
  }
]
HTTP status: 200
```

### 6. Summary report
```
GET /reports/summary
{
  "total_tickets": 3,
  "open": 1,
  "in_progress": 1,
  "resolved": 1,
  "high_priority": 2
}
HTTP status: 200
```

### 7a. INVALID: bad email
```
POST /tickets
Body: {"customer_name":"Test","email":"not-an-email","subject":"x","description":"y","priority":"High"}
{
  "detail": [
    {
      "type": "value_error",
      "loc": [
        "body",
        "email"
      ],
      "msg": "value is not a valid email address: An email address must have an @-sign.",
      "input": "not-an-email",
      "ctx": {
        "reason": "An email address must have an @-sign."
      }
    }
  ]
}
HTTP status: 422
```

### 7b. INVALID: priority 'Urgent'
```
POST /tickets
Body: {"customer_name":"Test","email":"t@example.com","subject":"x","description":"y","priority":"Urgent"}
{
  "detail": [
    {
      "type": "enum",
      "loc": [
        "body",
        "priority"
      ],
      "msg": "Input should be 'Low', 'Medium' or 'High'",
      "input": "Urgent",
      "ctx": {
        "expected": "'Low', 'Medium' or 'High'"
      }
    }
  ]
}
HTTP status: 422
```

### 7c. INVALID: missing fields
```
POST /tickets
Body: {"subject":"only subject"}
{
  "detail": [
    {
      "type": "missing",
      "loc": [
        "body",
        "customer_name"
      ],
      "msg": "Field required",
      "input": {
        "subject": "only subject"
      }
    },
    {
      "type": "missing",
      "loc": [
        "body",
        "email"
      ],
      "msg": "Field required",
      "input": {
        "subject": "only subject"
      }
    },
    {
      "type": "missing",
      "loc": [
        "body",
        "description"
      ],
      "msg": "Field required",
      "input": {
        "subject": "only subject"
      }
    },
    {
      "type": "missing",
      "loc": [
        "body",
        "priority"
      ],
      "msg": "Field required",
      "input": {
        "subject": "only subject"
      }
    }
  ]
}
HTTP status: 422
```

### 7d. INVALID: status 'Closed'
```
PATCH /tickets/TCK-1001
Body: {"status":"Closed"}
{
  "detail": [
    {
      "type": "enum",
      "loc": [
        "body",
        "status"
      ],
      "msg": "Input should be 'Open', 'In Progress' or 'Resolved'",
      "input": "Closed",
      "ctx": {
        "expected": "'Open', 'In Progress' or 'Resolved'"
      }
    }
  ]
}
HTTP status: 422
```

### 7e. NOT FOUND: unknown ticket
```
GET /tickets/TCK-9999
{
  "detail": "Ticket 'TCK-9999' not found"
}
HTTP status: 404
```

### 8. Server stopped and restarted... (persistence check)

### 8a. List tickets after restart
```
GET /tickets
[
  {
    "ticket_id": "TCK-1001",
    "customer_name": "Anita Kumar",
    "email": "anita@example.com",
    "subject": "Unable to log in",
    "description": "Password reset link is not working.",
    "priority": "High",
    "status": "Open",
    "created_at": "2026-11-30T14:13:19"
  },
  {
    "ticket_id": "TCK-1002",
    "customer_name": "Ravi Shankar",
    "email": "ravi@example.com",
    "subject": "Invoice amount incorrect",
    "description": "October invoice shows a duplicate charge.",
    "priority": "Medium",
    "status": "In Progress",
    "created_at": "2026-11-30T14:13:19"
  },
  {
    "ticket_id": "TCK-1003",
    "customer_name": "Meena Iyer",
    "email": "meena@example.com",
    "subject": "Change profile photo",
    "description": "Profile photo upload button is greyed out.",
    "priority": "High",
    "status": "Resolved",
    "created_at": "2026-11-30T14:13:19"
  }
]
HTTP status: 200
```

### 8b. Summary after restart
```
GET /reports/summary
{
  "total_tickets": 3,
  "open": 1,
  "in_progress": 1,
  "resolved": 1,
  "high_priority": 2
}
HTTP status: 200
```

