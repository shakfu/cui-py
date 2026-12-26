# click: 200, 130
import cui

endpoints = [
    cui.ApiEndpoint("GET", "/users", "List users", "Users"),
    cui.ApiEndpoint(
        "GET",
        "/users/{id}",
        "Get one user",
        "Users",
        params=[cui.ApiParam("id", "path", "integer", True, "The user")],
    ),
    cui.ApiEndpoint("DELETE", "/users/{id}", "Delete a user", "Users", deprecated=True),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        result = ui.api_explorer("api", endpoints, height=250)
        if result.try_it >= 0:
            ui.toast(f"Try {endpoints[result.try_it].path}")


cui.App("API explorer", 640, 300).run(build)
