import cui

jobs = [
    cui.PipelineJob("lint", 0, cui.JOB_PASSED, 12),
    cui.PipelineJob("build", 0, cui.JOB_PASSED, 65),
    cui.PipelineJob("linux", 1, cui.JOB_PASSED, 140),
    cui.PipelineJob("macos", 1, cui.JOB_RUNNING, 95),
    cui.PipelineJob("publish", 2, cui.JOB_PENDING),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.pipeline("ci", ["Build", "Test", "Release"], jobs)


cui.App("Pipeline", 640, 150).run(build)
