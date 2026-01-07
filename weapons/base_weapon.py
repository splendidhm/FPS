from abc import ABC, abstractmethod
from panda3d.core import CollisionTraverser, CollisionHandlerQueue
from panda3d.core import CollisionNode, CollisionRay
from panda3d.core import Vec3
import time


class BaseWeapon(ABC):
    def __init__(self, base, render, camera):
        self.base = base
        self.render = render
        self.camera = camera
        
        self.name = ""
        self.damage = 0
        self.fire_rate = 0.0
        self.max_range = 100.0
        self.magazine_size = 0
        self.current_ammo = 0
        self.total_ammo = 0
        self.reload_time = 0.0
        
        self.last_fire_time = 0.0
        self.is_reloading = False
        self.reload_start_time = 0.0
        
        self.setup_raycast()
    
    def setup_raycast(self):
        self.traverser = CollisionTraverser()
        self.queue = CollisionHandlerQueue()
        
        self.ray_node = CollisionNode('weapon_ray')
        self.ray = CollisionRay()
        self.ray_node.addSolid(self.ray)
        self.ray_node.setFromCollideMask(0xffffffff)
        self.ray_node.setIntoCollideMask(0)
        
        self.ray_np = self.render.attachNewNode(self.ray_node)
        self.traverser.addCollider(self.ray_np, self.queue)
    
    def fire(self):
        if self.is_reloading:
            return None
        
        if self.current_ammo <= 0:
            return None
        
        current_time = time.time()
        if current_time - self.last_fire_time < self.fire_rate:
            return None
        
        self.last_fire_time = current_time
        self.current_ammo -= 1
        
        return self.shoot_raycast()
    
    def shoot_raycast(self):
        origin = self.camera.getPos(self.render)
        direction = self.camera.getQuat(self.render).xform(Vec3(0, 1, 0))
        
        self.ray.setFrom(origin)
        self.ray.setDirection(direction)
        
        self.traverser.traverse(self.render)
        
        if self.queue.getNumEntries() > 0:
            self.queue.sortEntries()
            entry = self.queue.getEntry(0)
            hit_point = entry.getSurfacePoint(self.render)
            hit_normal = entry.getSurfaceNormal(self.render)
            hit_node = entry.getIntoNodePath()
            distance = (hit_point - origin).length()
            
            if distance <= self.max_range:
                return {
                    'hit': True,
                    'point': hit_point,
                    'normal': hit_normal,
                    'node': hit_node,
                    'distance': distance,
                    'damage': self.damage
                }
        
        return {'hit': False}
    
    def reload(self):
        if self.is_reloading:
            return False
        
        if self.current_ammo >= self.magazine_size:
            return False
        
        if self.total_ammo <= 0:
            return False
        
        self.is_reloading = True
        self.reload_start_time = time.time()
        return True
    
    def update_reload(self):
        if not self.is_reloading:
            return
        
        current_time = time.time()
        if current_time - self.reload_start_time >= self.reload_time:
            ammo_needed = self.magazine_size - self.current_ammo
            ammo_to_reload = min(ammo_needed, self.total_ammo)
            
            self.current_ammo += ammo_to_reload
            self.total_ammo -= ammo_to_reload
            self.is_reloading = False
    
    def can_fire(self):
        if self.is_reloading:
            return False
        if self.current_ammo <= 0:
            return False
        current_time = time.time()
        return (current_time - self.last_fire_time) >= self.fire_rate
    
    @abstractmethod
    def get_weapon_stats(self):
        pass

