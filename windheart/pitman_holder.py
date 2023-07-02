from solid2 import cylinder
from solid_framework.piece import Piece
import parameters as p

class PitmanHolder(Piece):

    def shape(self):
        height = p.vertical_distance + p.peripheral_gear_height + p.pitman_distance
        return cylinder(r=p.rod_diameter / 2, h=2 *height)
