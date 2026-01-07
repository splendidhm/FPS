from panda3d.core import WindowProperties
from config import MOUSE_SENSITIVITY


class FPSCamera:
    def __init__(self, base, camera_pivot):
        self.base = base
        self.camera_pivot = camera_pivot
        self.pitch = 0.0
        
        self.base.disableMouse()
        self.base.taskMgr.add(self.update_mouse, "update_mouse")
    
    def update_mouse(self, task):
        if self.base.mouseWatcherNode.hasMouse():
            md = self.base.win.getPointer(0)
            center_x = self.base.win.getProperties().getXSize() // 2
            center_y = self.base.win.getProperties().getYSize() // 2
            
            if center_x != 0 and center_y != 0:
                dx = md.getX() - center_x
                dy = md.getY() - center_y
                
                self.camera_pivot.setH(self.camera_pivot.getH() - dx * MOUSE_SENSITIVITY)
                
                self.pitch -= dy * MOUSE_SENSITIVITY
                self.pitch = max(-90, min(90, self.pitch))
                self.base.camera.setP(self.pitch)
                
                self.base.win.movePointer(0, center_x, center_y)
        
        return task.cont

