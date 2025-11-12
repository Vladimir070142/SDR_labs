import numpy as np
import librosa
from pydub import AudioSegment
pcm_file = "/home/plutoSDR/Рабочий стол/SDRlabs/dev/tx_audio.pcm"
mp3_file = "IluhaG.mp3"
pcm_data = np.fromfile(pcm_file, dtype=np.int16)
audio = AudioSegment(
    data=pcm_data.tobytes(),
    sample_width=2,
    frame_rate=44100,
    channels = 1 
)
audio.export(mp3_file, format="mp3", bitrate="192k")  
