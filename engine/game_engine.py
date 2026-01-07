from direct.showbase.ShowBase import ShowBase
from direct.task import Task
from panda3d.core import WindowProperties, AmbientLight, DirectionalLight, Vec3, Vec4
from config import *


class GameEngine(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)
        
        # 윈도우 설정
        props = WindowProperties()
        props.setTitle(WINDOW_TITLE)
        props.setSize(WINDOW_WIDTH, WINDOW_HEIGHT)
        props.setFullscreen(FULLSCREEN)
        self.win.requestProperties(props)
        
        # 카메라 설정
        self.disableMouse()
        self.camera.setPos(0, 0, CAMERA_HEIGHT)
        self.camera.setHpr(0, 0, 0)
        
        # 조명 설정
        self.setup_lighting()
        
        # 환경 설정
        self.setBackgroundColor(0.1, 0.1, 0.15, 1)
        
        # 태스크 매니저
        self.taskMgr.add(self.update, "update")
    
    def setup_lighting(self):
        # 앰비언트 라이트
        ambient_light = AmbientLight('ambient')
        ambient_light.setColor(Vec4(0.4, 0.4, 0.4, 1))
        ambient_light_np = self.render.attachNewNode(ambient_light)
        self.render.setLight(ambient_light_np)
        
        # 방향성 라이트
        directional_light = DirectionalLight('directional')
        directional_light.setDirection(Vec3(-5, -5, -5))
        directional_light.setColor(Vec4(0.8, 0.8, 0.8, 1))
        directional_light_np = self.render.attachNewNode(directional_light)
        self.render.setLight(directional_light_np)
    
    def update(self, task):
        return task.cont

