from panda3d.bullet import BulletWorld, BulletPlaneShape, BulletRigidBodyNode
from panda3d.core import TransformState, Vec3, BitMask32
from config import GRAVITY, PHYSICS_TIMESTEP


class PhysicsWorld:
    def __init__(self, render):
        self.world = BulletWorld()
        self.world.setGravity(Vec3(0, 0, GRAVITY))
        self.render = render
        
        # 바닥 생성
        self.create_ground()
    
    def create_ground(self):
        shape = BulletPlaneShape(Vec3(0, 0, 1), 0)
        ground = self.render.attachNewNode(BulletRigidBodyNode('ground'))
        ground.node().addShape(shape)
        ground.node().setMass(0)
        ground.setPos(0, 0, 0)
        self.world.attachRigidBody(ground.node())
    
    def update(self, dt):
        self.world.doPhysics(dt)
    
    def get_world(self):
        return self.world

