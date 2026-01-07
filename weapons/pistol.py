from weapons.base_weapon import BaseWeapon


class Pistol(BaseWeapon):
    def __init__(self, base, render, camera):
        super().__init__(base, render, camera)
        
        self.name = "Pistol"
        self.damage = 25
        self.fire_rate = 0.3
        self.max_range = 50.0
        self.magazine_size = 12
        self.current_ammo = 12
        self.total_ammo = 60
        self.reload_time = 1.5
    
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

