from panda3d.core import Vec3, CollisionTraverser, CollisionHandlerQueue
from panda3d.core import CollisionNode, CollisionRay, BitMask32
from panda3d.bullet import BulletCharacterControllerNode, BulletCapsuleShape
from direct.showbase.DirectObject import DirectObject
from direct.task import Task
from config import *


class PlayerController(DirectObject):
    def __init__(self, base, physics_world):
        self.base = base
        self.physics_world = physics_world
        self.world = physics_world.get_world()
        
        # 이동 상태
        self.move_forward = False
        self.move_backward = False
        self.move_left = False
        self.move_right = False
        self.jump = False
        
        # 마우스 상태
        self.mouse_dx = 0
        self.mouse_dy = 0
        
        # 플레이어 캐릭터 컨트롤러
        self.setup_character()
        
        # 입력 바인딩
        self.setup_input()
        
        # 업데이트 태스크
        self.base.taskMgr.add(self.update_movement, "update_movement")
        self.base.taskMgr.add(self.update_mouse, "update_mouse")
    
    def setup_character(self):
        shape = BulletCapsuleShape(0.4, 1.6, 1)
        self.character = self.base.render.attachNewNode(
            BulletCharacterControllerNode('player')
        )
        self.character.node().addShape(shape)
        self.character.node().setGravity(GRAVITY)
        self.character.setPos(0, 0, 2)
        self.world.attachCharacter(self.character.node())
        
        # 카메라 피벗을 캐릭터에 연결
        self.camera_pivot = self.character.attachNewNode('camera_pivot')
        self.camera_pivot.setPos(0, 0, CAMERA_HEIGHT)
        self.base.camera.reparentTo(self.camera_pivot)
        self.base.camera.setPos(0, 0, 0)
        
        self.pitch = 0.0
    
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
        self.accept('escape', self.base.userExit)
    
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
        dt = globalClock.getDt()
        
        # 이동 방향 계산
        move_vec = Vec3(0, 0, 0)
        
        if self.move_forward:
            move_vec.y += 1
        if self.move_backward:
            move_vec.y -= 1
        if self.move_left:
            move_vec.x -= 1
        if self.move_right:
            move_vec.x += 1
        
        # 정규화
        if move_vec.length() > 0:
            move_vec.normalize()
            move_vec *= PLAYER_SPEED
        
        # 캐릭터 회전에 따라 이동 방향 조정
        hpr = self.camera_pivot.getHpr()
        move_vec = self.camera_pivot.getQuat().xform(move_vec)
        move_vec.z = 0
        
        # 이동 적용
        self.character.node().setWalkDirection(move_vec)
        
        # 점프
        if self.jump and self.character.node().isOnGround():
            self.character.node().setJumpSpeed(PLAYER_JUMP_FORCE)
            self.jump = False
        
        return task.cont
    
    def update_mouse(self, task):
        if self.base.mouseWatcherNode.hasMouse():
            md = self.base.win.getPointer(0)
            center_x = self.base.win.getProperties().getXSize() // 2
            center_y = self.base.win.getProperties().getYSize() // 2
            
            if center_x != 0 and center_y != 0:
                dx = md.getX() - center_x
                dy = md.getY() - center_y
                
                # 수평 회전
                self.camera_pivot.setH(self.camera_pivot.getH() - dx * MOUSE_SENSITIVITY)
                
                # 수직 회전 (피치)
                self.pitch -= dy * MOUSE_SENSITIVITY
                self.pitch = max(-90, min(90, self.pitch))
                self.base.camera.setP(self.pitch)
                
                # 마우스 커서 중앙으로
                self.base.win.movePointer(0, center_x, center_y)
        
        return task.cont
    
    def get_camera_pivot(self):
        return self.camera_pivot
    
    def get_character(self):
        return self.character

