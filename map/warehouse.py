from panda3d.core import CardMaker, Vec3
from map.collision import CollisionBuilder


class Warehouse:
    def __init__(self, base, render, physics_world):
        self.base = base
        self.render = render
        self.physics_world = physics_world
        self.collision_builder = CollisionBuilder(render, physics_world)
        
        self.spawn_point = Vec3(0, 0, 2)
        self.map_objects = []
        
        self.create_warehouse()
    
    def create_warehouse(self):
        warehouse_size_x = 40.0
        warehouse_size_y = 30.0
        warehouse_height = 8.0
        wall_thickness = 0.5
        
        self.create_floor(warehouse_size_x, warehouse_size_y)
        self.create_walls(warehouse_size_x, warehouse_size_y, warehouse_height, wall_thickness)
        self.create_obstacles(warehouse_size_x, warehouse_size_y)
        self.create_visual_elements(warehouse_size_x, warehouse_size_y, warehouse_height)
    
    def create_floor(self, size_x, size_y):
        floor_visual = self.create_floor_visual(size_x, size_y)
        self.map_objects.append(floor_visual)
        
        self.collision_builder.create_floor(size_x, size_y, (0, 0, 0))
    
    def create_floor_visual(self, size_x, size_y):
        cm = CardMaker('floor')
        cm.setFrame(-size_x / 2, size_x / 2, -size_y / 2, size_y / 2)
        floor = self.render.attachNewNode(cm.generate())
        floor.setPos(0, 0, 0)
        floor.setHpr(0, 0, 0)
        floor.setColor(0.4, 0.4, 0.4, 1)
        return floor
    
    def create_walls(self, size_x, size_y, height, thickness):
        half_x = size_x / 2
        half_y = size_y / 2
        
        walls = [
            ((half_x, 0, height / 2), (0, 0, 0), (thickness, size_y, height)),
            ((-half_x, 0, height / 2), (0, 0, 0), (thickness, size_y, height)),
            ((0, half_y, height / 2), (0, 0, 0), (size_x, thickness, height)),
            ((0, -half_y, height / 2), (0, 0, 0), (size_x, thickness, height)),
        ]
        
        for pos, rot, size in walls:
            wall_visual = self.create_wall_visual(size, pos, rot)
            self.map_objects.append(wall_visual)
            
            self.collision_builder.create_wall(
                size[0], size[1], size[2], 
                pos, rot
            )
    
    def create_wall_visual(self, size, position, rotation):
        cm = CardMaker('wall')
        cm.setFrame(-size[0] / 2, size[0] / 2, -size[1] / 2, size[1] / 2)
        wall = self.render.attachNewNode(cm.generate())
        wall.setPos(position)
        wall.setHpr(rotation)
        wall.setColor(0.5, 0.5, 0.5, 1)
        return wall
    
    def create_obstacles(self, size_x, size_y):
        obstacles = [
            ((8, 5, 1), (2, 2, 2)),
            ((-8, 5, 1), (2, 2, 2)),
            ((8, -5, 1), (1.5, 1.5, 1.5)),
            ((-8, -5, 1), (1.5, 1.5, 1.5)),
            ((0, 8, 1), (3, 1, 2)),
            ((0, -8, 1), (1, 3, 2)),
            ((12, 0, 1), (1, 1, 3)),
            ((-12, 0, 1), (1, 1, 3)),
        ]
        
        for pos, size in obstacles:
            obstacle_visual = self.create_obstacle_visual(size, pos)
            self.map_objects.append(obstacle_visual)
            
            self.collision_builder.create_box_obstacle(
                size[0], size[1], size[2],
                pos
            )
    
    def create_obstacle_visual(self, size, position):
        cm = CardMaker('obstacle')
        cm.setFrame(-size[0] / 2, size[0] / 2, -size[1] / 2, size[1] / 2)
        obstacle = self.render.attachNewNode(cm.generate())
        obstacle.setPos(position[0], position[1], position[2] + size[2] / 2)
        obstacle.setColor(0.6, 0.4, 0.2, 1)
        return obstacle
    
    def create_visual_elements(self, size_x, size_y, height):
        ceiling = self.create_ceiling_visual(size_x, size_y, height)
        self.map_objects.append(ceiling)
    
    def create_ceiling_visual(self, size_x, size_y, height):
        cm = CardMaker('ceiling')
        cm.setFrame(-size_x / 2, size_x / 2, -size_y / 2, size_y / 2)
        ceiling = self.render.attachNewNode(cm.generate())
        ceiling.setPos(0, 0, height)
        ceiling.setHpr(0, 0, 0)
        ceiling.setColor(0.3, 0.3, 0.3, 1)
        return ceiling
    
    def get_spawn_point(self):
        return self.spawn_point

