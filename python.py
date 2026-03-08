from pydub import AudioSegment

video = AudioSegment.from_file("C:\\Users\\ilaki\\OneDrive\\Desktop\\speech-confidence-analyzer\\sample_audio\\test_speech.mp4", format="mp4")

video.export("C:\\Users\\ilaki\\OneDrive\\Desktop\\speech-confidence-analyzer\\sample_audio\\test_speech.wav", format="wav")