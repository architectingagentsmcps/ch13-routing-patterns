from .capabilities import read_lesson
from .lab_support import initialize
from .routing import RouteIn, RouteOut, SpecialistClient, route
from .schemas import ErrorOut


MCP_TOOLS = [read_lesson]


def register(app, database, compare_handler, feature_tools):
    @app.post("/routing/answer", response_model=RouteOut, responses={503: {"model": ErrorOut}})
    async def answer(request: RouteIn):
        """Route retained topics, clarify ambiguity, then independently verify the specialist source."""
        return await route(database(), feature_tools or SpecialistClient(), request)
