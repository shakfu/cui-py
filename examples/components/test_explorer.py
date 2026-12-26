import cui

tests = [
    cui.TestItem("test_shapes.py", 0),
    cui.TestItem("test_area", 1, cui.JOB_PASSED, 0.012),
    cui.TestItem("test_negative", 1, cui.JOB_FAILED, 0.031, "assert -1 == 0"),
    cui.TestItem("test_main.py", 0),
    cui.TestItem("test_start", 1, cui.JOB_PASSED, 0.24),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        result = ui.test_explorer("tests", tests, height=270)
        if result.run_all:
            ui.toast("Run all tests")


cui.App("Test explorer", 560, 320).run(build)
