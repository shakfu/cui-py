import cui

position = [0.0, 1.5, 0.0]
scale, visible, blend, opened = 1.0, True, 0, True
tint = cui.rgb(0x2A9D8F)


def build(ui: cui.Context) -> None:
    global position, scale, visible, blend, opened, tint
    with ui.column(pad=20, gap=12):
        with ui.inspector("object") as panel:
            if panel:
                _, opened = ui.inspector_group("Transform", opened)
                if opened:
                    _, position = ui.prop_vec("Position", position, step=0.1)
                    _, scale = ui.prop_float(
                        "Scale", scale, min=0.01, max=100, step=0.01
                    )
                _, visible = ui.prop_bool("Visible", visible)
                _, blend = ui.prop_enum("Blend", ["Normal", "Add", "Multiply"], blend)
                _, tint = ui.prop_color("Tint", tint)


cui.App("Property inspector", 420, 380).run(build)
