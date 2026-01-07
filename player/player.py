from player.camera import FPSCamera
from player.movement import Movement
from panda3d.core import NodePath


class Player:
    def __init__(self, base, physics_world):
        self.base = base
        self.physics_world = physics_world
        
        self.camera_pivot = self.base.render.attachNewNode('camera_pivot')
        self.base.camera.reparentTo(self.camera_pivot)
        self.base.camera.setPos(0, 0, 0)
        
        self.movement = Movement(self.base, self.physics_world, self.camera_pivot)
        self.camera = FPSCamera(self.base, self.camera_pivot)
    
    def get_character(self):
        return self.movement.get_character()

