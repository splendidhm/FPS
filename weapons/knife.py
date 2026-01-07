from weapons.base_weapon import BaseWeapon
import time


class Knife(BaseWeapon):
    def __init__(self, base, render, camera):
        super().__init__(base, render, camera)
        
        self.name = "Knife"
        self.damage = 50
        self.fire_rate = 0.5
        self.max_range = 2.0
        self.magazine_size = 999
        self.current_ammo = 999
        self.total_ammo = 999
        self.reload_time = 0.0
    
    def fire(self):
        current_time = time.time()
        if current_time - self.last_fire_time < self.fire_rate:
            return None
        
        self.last_fire_time = current_time
        return self.shoot_raycast()
    
    def reload(self):
        return False
    
    def get_weapon_stats(self):
        return {
            'name': self.name,
            'damage': self.damage,
            'fire_rate': self.fire_rate,
            'max_range': self.max_range,
            'magazine_size': self.magazine_size,
            'current_ammo': self.current_ammo,
            'total_ammo': self.total_ammo,
            'reload_time': self.reload_time
        }

