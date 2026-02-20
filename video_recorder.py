# video_recorder.py
import cv2
import numpy as np
import pyautogui
import threading
import time
import os
from datetime import datetime

class ScreenRecorder:
    """Clase para grabar la pantalla durante la ejecucion de pruebas"""
    
    def __init__(self, output_dir="videos", fps=15):
        self.output_dir = output_dir
        self.fps = fps
        self.recording = False
        self.video_writer = None
        self.thread = None
        
        # Crear directorio si no existe
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
    
    def start_recording(self):
        """Inicia la grabacion en un hilo separado"""
        self.recording = True
        self.thread = threading.Thread(target=self._record)
        self.thread.start()
        print("=== INICIANDO GRABACION DE VIDEO ===")
    
    def _record(self):
        """Metodo interno que realiza la grabacion"""
        # Obtener tamaño de la pantalla
        screen_size = pyautogui.size()
        
        # Definir codec y crear VideoWriter
        fourcc = cv2.VideoWriter_fourcc(*'XVID')
        filename = f"VideoRecording_{datetime.now().strftime('%Y%m%d_%H%M%S')}.avi"
        filepath = os.path.join(self.output_dir, filename)
        
        self.video_writer = cv2.VideoWriter(
            filepath, fourcc, self.fps, 
            (screen_size.width, screen_size.height)
        )
        
        while self.recording:
            # Capturar pantalla
            img = pyautogui.screenshot()
            frame = np.array(img)
            frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
            
            # Escribir frame
            self.video_writer.write(frame)
            time.sleep(1/self.fps)
        
        # Liberar recursos
        if self.video_writer:
            self.video_writer.release()
    
    def stop_recording(self):
        """Detiene la grabacion"""
        self.recording = False
        if self.thread:
            self.thread.join()
        print("=== GRABACION DE VIDEO FINALIZADA ===")
        print(f"Videos guardados en: {self.output_dir}/")