from fastapi import FastAPI
from .routers import users, services, organisations, admin, community_services, locations, taxonomies, contacts, cost_options, regular_schedules

app = FastAPI()

app.include_router(users.router)
app.include_router(services.router)
app.include_router(organisations.router)
app.include_router(admin.router)
app.include_router(community_services.router)
app.include_router(locations.router)
app.include_router(taxonomies.router)
app.include_router(contacts.router)
app.include_router(cost_options.router)
app.include_router(regular_schedules.router)

@app.get("/")
def read_root():
    return {"Hello": "World"}
