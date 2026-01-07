from panda3d.core import AudioSound, NodePath
from panda3d.core import Vec3
import os


class SoundManager:
    def __init__(self, base):
        self.base = base
        self.sounds = {}
        self.sound_nodes = {}
        
        self.sound_dir = "sounds"
        self.setup_audio()
        self.load_sounds()
    
    def setup_audio(self):
        self.audio_manager = self.base.musicManager
        self.listener = self.base.render.attachNewNode('audio_listener')
        self.base.camera.reparentTo(self.listener)
    
    def load_sounds(self):
        if not os.path.exists(self.sound_dir):
            os.makedirs(self.sound_dir)
        
        self.load_sound('gunshot_pistol', 'gunshot_pistol.wav')
        self.load_sound('gunshot_rifle', 'gunshot_rifle.wav')
        self.load_sound('knife_swing', 'knife_swing.wav')
        self.load_sound('footstep', 'footstep.wav')
        self.load_sound('reload', 'reload.wav')
        self.load_sound('reload_empty', 'reload_empty.wav')
    
    def load_sound(self, name, filename):
        filepath = os.path.join(self.sound_dir, filename)
        
        if os.path.exists(filepath):
            try:
                sound = self.base.loader.loadSfx(filepath)
                self.sounds[name] = sound
            except Exception as e:
                print(f"Failed to load sound {filename}: {e}")
        else:
            self.sounds[name] = None
    
    def play_sound(self, name, loop=False, volume=1.0):
        if name not in self.sounds:
            return None
        
        sound = self.sounds[name]
        if sound is None:
            return None
        
        sound.setLoop(loop)
        sound.setVolume(volume)
        sound.play()
        return sound
    
    def play_3d_sound(self, name, position, loop=False, volume=1.0, max_distance=50.0):
        if name not in self.sounds:
            return None
        
        sound = self.sounds[name]
        if sound is None:
            return None
        
        sound_node = self.base.render.attachNewNode(f'sound_{name}')
        sound_node.setPos(position)
        
        sound.set3dAttributes(sound_node, 0.0)
        sound.setVolume(volume)
        sound.setLoop(loop)
        sound.setMinDistance(1.0)
        sound.setMaxDistance(max_distance)
        sound.play()
        
        if name not in self.sound_nodes:
            self.sound_nodes[name] = []
        self.sound_nodes[name].append(sound_node)
        
        return sound
    
    def play_gunshot(self, weapon_type='pistol'):
        if weapon_type == 'pistol':
            self.play_sound('gunshot_pistol', volume=0.8)
        elif weapon_type == 'rifle':
            self.play_sound('gunshot_rifle', volume=0.9)
        elif weapon_type == 'knife':
            self.play_sound('knife_swing', volume=0.6)
    
    def play_footstep(self, position=None):
        if position:
            self.play_3d_sound('footstep', position, volume=0.4, max_distance=10.0)
        else:
            self.play_sound('footstep', volume=0.4)
    
    def play_reload(self, empty=False):
        if empty:
            self.play_sound('reload_empty', volume=0.7)
        else:
            self.play_sound('reload', volume=0.7)
    
    def stop_sound(self, name):
        if name in self.sounds:
            sound = self.sounds[name]
            if sound and sound.status() == AudioSound.PLAYING:
                sound.stop()
    
    def stop_all_sounds(self):
        for name in self.sounds:
            self.stop_sound(name)
    
    def cleanup_3d_sounds(self):
        for name, nodes in list(self.sound_nodes.items()):
            for node in nodes[:]:
                if node.isEmpty():
                    nodes.remove(node)
                else:
                    sound = self.sounds.get(name)
                    if sound and sound.status() != AudioSound.PLAYING:
                        node.removeNode()
                        nodes.remove(node)
            if not nodes:
                del self.sound_nodes[name]
    
    def update_listener_position(self, position, orientation=None):
        self.listener.setPos(position)
        if orientation:
            self.listener.setHpr(orientation)

