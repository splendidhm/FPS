from direct.showbase.ShowBase import ShowBase
from direct.task import Task
from engine.physics import PhysicsWorld
from player.player import Player
from config import PHYSICS_TIMESTEP


class GameApp(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)
        
        self.physics_world = PhysicsWorld(self.render)
        self.player = Player(self, self.physics_world)
        
        self.taskMgr.add(self.update, "update")
        self.taskMgr.add(self.update_physics, "update_physics")
    
    def update(self, task):
        return task.cont
    
    def update_physics(self, task):
        dt = globalClock.getDt()
        self.physics_world.update(dt)
        return task.cont

