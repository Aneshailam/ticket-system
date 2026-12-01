"""FastAPI application: routes for the Customer Support Ticket system."""
from contextlib import asynccontextmanager
from typing import List, Optional

from fastapi import FastAPI, HTTPException, Query, status
from fastapi.openapi.utils import get_openapi

from . import crud
from .database import init_db
from .models import (Priority, Status, SummaryReport, TicketCreate,
                     TicketOut, TicketUpdate)


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()  # create the table on startup if needed
    yield


app = FastAPI(
    title="Customer Support Ticket Management System",
    description="Create, view, update, search and report on support tickets.",
    version="1.0.0",
    lifespan=lifespan,
    swagger_ui_parameters={"defaultModelsExpandDepth": -1},  # hide Schemas section
)


def custom_openapi():
    """Keep /docs tidy: remove the example response tables and the auto 422 entry."""
    if app.openapi_schema:
        return app.openapi_schema
    schema = get_openapi(title=app.title, version=app.version,
                         description=app.description, routes=app.routes)
    for path in schema["paths"].values():
        for operation in path.values():
            operation["responses"].pop("422", None)
            for response in operation["responses"].values():
                response.pop("content", None)
    app.openapi_schema = schema
    return schema


app.openapi = custom_openapi


@app.get("/health", tags=["System"])
def health():
    return {"status": "ok"}


@app.post("/tickets", response_model=TicketOut,
          status_code=status.HTTP_201_CREATED, tags=["Tickets"])
def create_ticket(ticket: TicketCreate):
    data = ticket.model_dump(mode="json")  # enums become plain strings
    return crud.create_ticket(data)


@app.get("/tickets", response_model=List[TicketOut], tags=["Tickets"])
def list_tickets(
    status: Optional[Status] = Query(None, description="Filter by status"),
    priority: Optional[Priority] = Query(None, description="Filter by priority"),
    email: Optional[str] = Query(None, description="Search by customer email"),
    ticket_id: Optional[str] = Query(None, description="Search by ticket ID"),
):
    return crud.list_tickets(
        status=status.value if status else None,
        priority=priority.value if priority else None,
        email=email,
        ticket_id=ticket_id,
    )


@app.get("/reports/summary", response_model=SummaryReport, tags=["Reports"])
def summary_report():
    return crud.summary()


@app.get("/tickets/{ticket_id}", response_model=TicketOut, tags=["Tickets"])
def get_ticket(ticket_id: str):
    ticket = crud.get_ticket(ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404,
                            detail=f"Ticket '{ticket_id}' not found")
    return ticket


@app.patch("/tickets/{ticket_id}", response_model=TicketOut, tags=["Tickets"])
def update_ticket(ticket_id: str, update: TicketUpdate):
    ticket = crud.update_ticket(
        ticket_id,
        status=update.status.value if update.status else None,
        priority=update.priority.value if update.priority else None,
    )
    if ticket is None:
        raise HTTPException(status_code=404,
                            detail=f"Ticket '{ticket_id}' not found")
    return ticket