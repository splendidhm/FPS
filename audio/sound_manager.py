from panda3d.core import AudioSound
import os


class SoundManager:
    def __init__(self, base):
        self.base = base
        self.sounds = {}
        
        # 사운드 파일 경로 (없으면 생성)
        self.sound_dir = "sounds"
        if not os.path.exists(self.sound_dir):
            os.makedirs(self.sound_dir)
        
        # 기본 사운드 로드 시도
        self.load_sounds()
    
    def load_sounds(self):
        """사운드 파일 로드"""
        gunshot_path = os.path.join(self.sound_dir, "gunshot.wav")
        
        # 파일이 없으면 생성하지 않고 None으로 설정
        if os.path.exists(gunshot_path):
            try:
                self.sounds['gunshot'] = self.base.loader.loadSfx(gunshot_path)
            except:
                pass
    
    def play_gunshot(self):
        """총소리 재생"""
        if 'gunshot' in self.sounds and self.sounds['gunshot']:
            self.sounds['gunshot'].play()
        else:
            # 사운드 파일이 없으면 간단한 비프음 생성
            self.play_beep()
    
    def play_beep(self):
        """간단한 비프음 (사운드 파일이 없을 때)"""
        # Panda3D의 기본 사운드 생성 기능 사용
        pass

