from panda3d.core import Vec3
from panda3d.bullet import BulletCharacterControllerNode, BulletCapsuleShape
from direct.showbase.DirectObject import DirectObject
from config import PLAYER_SPEED, PLAYER_JUMP_FORCE, GRAVITY, CAMERA_HEIGHT


class Movement(DirectObject):
    def __init__(self, base, physics_world, camera_pivot):
        self.base = base
        self.physics_world = physics_world
        self.camera_pivot = camera_pivot
        self.world = physics_world.get_world()
        
        self.move_forward = False
        self.move_backward = False
        self.move_left = False
        self.move_right = False
        self.jump = False
        
        self.setup_character()
        self.setup_input()
        self.base.taskMgr.add(self.update_movement, "update_movement")
    
    def setup_character(self):
        shape = BulletCapsuleShape(0.4, 1.6, 1)
        self.character = self.base.render.attachNewNode(
            BulletCharacterControllerNode('player')
        )
        self.character.node().addShape(shape)
        self.character.node().setGravity(GRAVITY)
        self.character.setPos(0, 0, 2)
        self.world.attachCharacter(self.character.node())
        
        self.camera_pivot.reparentTo(self.character)
        self.camera_pivot.setPos(0, 0, CAMERA_HEIGHT)
    
    def setup_input(self):
        self.accept('w', self.set_move_forward, [True])
        self.accept('w-up', self.set_move_forward, [False])
        self.accept('s', self.set_move_backward, [True])
        self.accept('s-up', self.set_move_backward, [False])
        self.accept('a', self.set_move_left, [True])
        self.accept('a-up', self.set_move_left, [False])
        self.accept('d', self.set_move_right, [True])
        self.accept('d-up', self.set_move_right, [False])
        self.accept('space', self.set_jump, [True])
        self.accept('space-up', self.set_jump, [False])
    
    def set_move_forward(self, value):
        self.move_forward = value
    
    def set_move_backward(self, value):
        self.move_backward = value
    
    def set_move_left(self, value):
        self.move_left = value
    
    def set_move_right(self, value):
        self.move_right = value
    
    def set_jump(self, value):
        self.jump = value
    
    def update_movement(self, task):
        move_vec = Vec3(0, 0, 0)
        
        if self.move_forward:
            move_vec.y += 1
        if self.move_backward:
            move_vec.y -= 1
        if self.move_left:
            move_vec.x -= 1
        if self.move_right:
            move_vec.x += 1
        
        if move_vec.length() > 0:
            move_vec.normalize()
            move_vec *= PLAYER_SPEED
        
        move_vec = self.camera_pivot.getQuat().xform(move_vec)
        move_vec.z = 0
        
        self.character.node().setWalkDirection(move_vec)
        
        if self.jump and self.character.node().isOnGround():
            self.character.node().setJumpSpeed(PLAYER_JUMP_FORCE)
            self.jump = False
        
        return task.cont
    
    def get_character(self):
        return self.character

