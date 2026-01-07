from weapons.base_weapon import BaseWeapon


class Rifle(BaseWeapon):
    def __init__(self, base, render, camera):
        super().__init__(base, render, camera)
        
        self.name = "Rifle"
        self.damage = 35
        self.fire_rate = 0.1
        self.max_range = 100.0
        self.magazine_size = 30
        self.current_ammo = 30
        self.total_ammo = 120
        self.reload_time = 2.0
    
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

