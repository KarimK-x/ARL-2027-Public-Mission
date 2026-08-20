def monitor_following_distance(distances: list[float], speeds: list[float]) -> tuple[int, float, int]:
    if not distances or not speeds:
        return 0, 0.0, 0
    
    tail_sec = 0 
    tail_indicators = 0
    was_tail = False

    for current_dist, speed in zip(distances, speeds):
        safe_dist = 0.5 * speed
        is_tail = current_dist < safe_dist

        if is_tail:
            tail_sec += 1

            if not was_tail: 
                tail_indicators += 1

        was_tail = is_tail # علشان نشوف لو كانت قريبة ولا لا و نرجع للي قبلها
        
    return tail_sec, min(distances), tail_indicators # منطقي ان اول رقم دايما يبقا اكبر من اخر رقم 
