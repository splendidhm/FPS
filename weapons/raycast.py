from panda3d.core import CollisionTraverser, CollisionHandlerQueue
from panda3d.core import CollisionNode, CollisionRay, BitMask32
from panda3d.core import CollisionSegment
from config import MAX_RANGE, DAMAGE


class RaycastSystem:
    def __init__(self, base, render):
        self.base = base
        self.render = render
        
        # 충돌 탐지 설정
        self.traverser = CollisionTraverser()
        self.queue = CollisionHandlerQueue()
        
        # 레이캐스트 노드
        self.ray_node = CollisionNode('raycast')
        self.ray = CollisionRay()
        self.ray_node.addSolid(self.ray)
        self.ray_node.setFromCollideMask(BitMask32.allOn())
        self.ray_node.setIntoCollideMask(BitMask32.allOff())
        
        self.ray_np = self.render.attachNewNode(self.ray_node)
        self.traverser.addCollider(self.ray_np, self.queue)
    
    def cast_ray(self, origin, direction):
        """레이캐스트 수행"""
        self.ray.setFrom(origin)
        self.ray.setDirection(direction)
        
        self.traverser.traverse(self.render)
        
        if self.queue.getNumEntries() > 0:
            self.queue.sortEntries()
            entry = self.queue.getEntry(0)
            hit_point = entry.getSurfacePoint(self.render)
            hit_normal = entry.getSurfaceNormal(self.render)
            hit_node = entry.getIntoNodePath()
            
            return {
                'hit': True,
                'point': hit_point,
                'normal': hit_normal,
                'node': hit_node,
                'distance': (hit_point - origin).length()
            }
        
        return {'hit': False}
    
    def shoot(self, camera):
        """카메라에서 레이캐스트 사격"""
        origin = camera.getPos(self.render)
        direction = camera.getQuat(self.render).xform((0, 1, 0))
        
        result = self.cast_ray(origin, direction)
        
        if result['hit'] and result['distance'] <= MAX_RANGE:
            return result
        
        return None

