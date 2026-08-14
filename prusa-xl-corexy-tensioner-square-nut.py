import os

from pythonscad import *

fn = 64
epsilon = 0.0001
variants = ["corexy-tensioner.stl", "corexy-tensioner R3.stl"]


def corexy_tensioner_square_nut(variant):
    # https://www.printables.com/model/449554-xl-printable-parts
    prusa_tensioner = osimport(variant)
    prusa_tensioner = prusa_tensioner.translate(prusa_tensioner.position * -1)

    screw_offset_x = prusa_tensioner.size[0] / 2
    screw_offset_y = prusa_tensioner.size[1] - ((prusa_tensioner.size[1] - 19) / 2)
    screw_offset = [screw_offset_x, screw_offset_y, 0]
    print(prusa_tensioner.size[1] - screw_offset_y)

    plug_diameter = 7
    plug_hole_diameter = 3.3
    plug_height = 5

    m3ns_slot_width = 2.2
    m3ns_slot_length = 6
    m3ns_slot_depth = prusa_tensioner.size[1] - screw_offset[1] + m3ns_slot_length / 2

    nut_slot = (
        cube([m3ns_slot_length, m3ns_slot_depth, m3ns_slot_width])
        .translate(
            [
                (prusa_tensioner.size[0] - m3ns_slot_length) / 2,
                prusa_tensioner.size[1] - m3ns_slot_depth + epsilon,
                plug_height - m3ns_slot_width,
            ]
        )
        .color("Cyan")
    )

    plug = (
        (
            cylinder(d=plug_diameter, h=plug_height)
            - cylinder(d=plug_hole_diameter, h=plug_height + 3 * epsilon)
        )
        .translate(screw_offset)
        .down(epsilon)
        .down(epsilon)
    )
    return (prusa_tensioner + plug) - nut_slot


for variant in variants:
    export(
        corexy_tensioner_square_nut(variant),
        os.path.join(os.path.dirname(modelpath()), "out", f"{variant}-square-nut.stl"),
    )

show(corexy_tensioner_square_nut(variants[0]))
