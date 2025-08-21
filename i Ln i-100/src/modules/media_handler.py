import vlc
import os
import time

class MediaHandler:
    def __init__(self):
        self.instance = vlc.Instance()
        self.player = self.instance.media_player_new()
        self._current_playback = None
        
    def play_audio(self, file_path):
        file_name = os.path.basename(file_path)
        full_path = os.path.join("C:", "Users", "SaikatMohanta", "Documents", "i Log i-100", "media", "audio", file_name)
        
        if not os.path.exists(full_path):
            return f"Error: Audio file not found at {full_path}"
        
        media = self.instance.media_new(full_path)
        self.player.set_media(media)
        self.player.play()
        time.sleep(0.1)  # Give VLC time to load the media
        self._current_playback = "audio"
        return f"Playing audio: {file_name}"
    
    def stop_playback(self):
        if self._current_playback:
            self.player.stop()
            self._current_playback = None
        return "Playback stopped"