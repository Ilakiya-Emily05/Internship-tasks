from typing import Dict

def compute_confidence(features: Dict) -> int:
    score = 0
    weight_sum = 0

    pitch = features.get("pitch", 0)
    intonation_var = features.get("intonation_variation", 0)
    pitch_score = max(0, 50 - intonation_var*10) 
    weight_sum += 1
    score += pitch_score

    energy = features.get("energy", 0)
    energy_score = min(50, energy*100)  
    weight_sum += 1
    score += energy_score

    pauses = features.get("pauses", 0)
    pause_score = max(0, 50 - pauses*5)  
    weight_sum += 1
    score += pause_score

    wpm = features.get("speech_rate_wpm", 0)
    if 100 <= wpm <= 160:  
        wpm_score = 50
    else:
        wpm_score = max(0, 50 - abs(130 - wpm)/2)
    weight_sum += 1
    score += wpm_score

    fillers = features.get("filler_words", {})
    filler_count = sum(fillers.values())
    filler_score = max(0, 50 - filler_count*5)
    weight_sum += 1
    score += filler_score

    volume_std = features.get("volume_consistency", 0)
    volume_score = max(0, 50 - volume_std*50)
    weight_sum += 1
    score += volume_score

    clarity_val = features.get("clarity", 0)
    clarity_score = clarity_val * 50  # scale to 0-50
    weight_sum += 1
    score += clarity_score

    confidence = score / weight_sum
    return int(round(confidence))