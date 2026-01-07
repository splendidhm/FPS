from direct.showbase.DirectObject import DirectObject
from weapons.pistol import Pistol
from weapons.rifle import Rifle
from weapons.knife import Knife


class WeaponManager(DirectObject):
    def __init__(self, base, render, camera):
        self.base = base
        self.render = render
        self.camera = camera
        
        self.weapons = []
        self.current_weapon_index = 0
        self.current_weapon = None
        
        self.setup_weapons()
        self.setup_input()
        self.base.taskMgr.add(self.update, "weapon_update")
    
    def setup_weapons(self):
        self.weapons.append(Knife(self.base, self.render, self.camera))
        self.weapons.append(Pistol(self.base, self.render, self.camera))
        self.weapons.append(Rifle(self.base, self.render, self.camera))
        
        self.current_weapon = self.weapons[0]
    
    def setup_input(self):
        self.accept('mouse1', self.fire)
        self.accept('r', self.reload)
        self.accept('1', self.switch_weapon, [0])
        self.accept('2', self.switch_weapon, [1])
        self.accept('3', self.switch_weapon, [2])
    
    def fire(self):
        if self.current_weapon:
            return self.current_weapon.fire()
        return None
    
    def reload(self):
        if self.current_weapon:
            return self.current_weapon.reload()
        return False
    
    def switch_weapon(self, index):
        if 0 <= index < len(self.weapons):
            self.current_weapon_index = index
            self.current_weapon = self.weapons[index]
    
    def update(self, task):
        if self.current_weapon:
            self.current_weapon.update_reload()
        return task.cont
    
    def get_current_weapon(self):
        return self.current_weapon

