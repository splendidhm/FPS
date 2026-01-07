from direct.showbase.DirectObject import DirectObject
from direct.task import Task
from panda3d.core import Vec3
from weapons.raycast import RaycastSystem
from config import FIRE_RATE, DAMAGE
import time


class Weapon(DirectObject):
    def __init__(self, base, render, camera):
        self.base = base
        self.render = render
        self.camera = camera
        
        self.raycast = RaycastSystem(base, render)
        self.last_fire_time = 0.0
        self.can_fire = True
        
        # 무기 모델 (간단한 큐브로 대체)
        self.setup_weapon_model()
        
        # 입력 바인딩
        self.accept('mouse1', self.fire)
    
    def setup_weapon_model(self):
        # 간단한 무기 모델 (큐브)
        from panda3d.core import CardMaker
        cm = CardMaker('weapon')
        cm.setFrame(-0.1, 0.1, -0.1, 0.1)
        self.weapon_model = self.camera.attachNewNode(cm.generate())
        self.weapon_model.setPos(0.3, 0.5, -0.3)
        self.weapon_model.setHpr(0, 0, 0)
        self.weapon_model.setColor(0.3, 0.3, 0.3, 1)
    
    def fire(self):
        """사격"""
        current_time = time.time()
        
        if current_time - self.last_fire_time < FIRE_RATE:
            return
        
        self.last_fire_time = current_time
        
        # 레이캐스트 사격
        hit_result = self.raycast.shoot(self.camera)
        
        if hit_result:
            # 히트 마커 표시 (선택사항)
            self.show_hit_marker(hit_result['point'])
            
            # 사운드 재생
            if hasattr(self.base, 'sound_manager'):
                self.base.sound_manager.play_gunshot()
        
        return hit_result
    
    def show_hit_marker(self, hit_point):
        """히트 포인트 표시 (디버그용)"""
        # 간단한 파티클 효과나 마커를 여기에 추가할 수 있음
        pass

