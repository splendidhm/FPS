from panda3d.bullet import BulletRigidBodyNode, BulletBoxShape, BulletPlaneShape
from panda3d.core import Vec3


class CollisionBuilder:
    def __init__(self, render, physics_world):
        self.render = render
        self.physics_world = physics_world
        self.world = physics_world.get_world()
    
    def create_floor(self, size_x, size_y, position=(0, 0, 0)):
        shape = BulletPlaneShape(Vec3(0, 0, 1), 0)
        floor = self.render.attachNewNode(BulletRigidBodyNode('floor'))
        floor.node().addShape(shape)
        floor.node().setMass(0)
        floor.setPos(position)
        self.world.attachRigidBody(floor.node())
        return floor
    
    def create_wall(self, size_x, size_y, size_z, position, rotation=(0, 0, 0)):
        shape = BulletBoxShape((size_x / 2, size_y / 2, size_z / 2))
        wall = self.render.attachNewNode(BulletRigidBodyNode('wall'))
        wall.node().addShape(shape)
        wall.node().setMass(0)
        wall.setPos(position)
        wall.setHpr(rotation)
        self.world.attachRigidBody(wall.node())
        return wall
    
    def create_box_obstacle(self, size_x, size_y, size_z, position):
        shape = BulletBoxShape((size_x / 2, size_y / 2, size_z / 2))
        box = self.render.attachNewNode(BulletRigidBodyNode('obstacle_box'))
        box.node().addShape(shape)
        box.node().setMass(0)
        box.setPos(position)
        self.world.attachRigidBody(box.node())
        return box
    
    def create_cylinder_obstacle(self, radius, height, position):
        from panda3d.bullet import BulletCylinderShape
        shape = BulletCylinderShape(radius, height, 1)
        cylinder = self.render.attachNewNode(BulletRigidBodyNode('obstacle_cylinder'))
        cylinder.node().addShape(shape)
        cylinder.node().setMass(0)
        cylinder.setPos(position)
        self.world.attachRigidBody(cylinder.node())
        return cylinder

