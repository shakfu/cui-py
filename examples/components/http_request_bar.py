import cui

url = cui.TextBuffer(2048, "https://example.com/users")
method = cui.HTTP_GET


def build(ui: cui.Context) -> None:
    global method
    with ui.column(pad=20, gap=12):
        result, method = ui.request_bar("request", method, url)
        if result.send:
            ui.toast(f"Send to {url.value}")
        ui.response_status(200, 0.142, 5_300)


cui.App("HTTP request bar", 600, 140).run(build)
