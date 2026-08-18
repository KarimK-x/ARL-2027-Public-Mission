def monitor_following_distance(distances: list[float], speeds: list[float]) -> tuple[int, float, int]:
    """
    Analyzes following distance compared to safe distance (speed * 0.5).
    
    Args:
        distances (list[float]): Distance to the lead car at each second.
        speeds (list[float]): Speed of our car at each second.
        
    Returns:
        tuple[int, float, int]: (tailgating_seconds, minimum_distance, tailgate_incidents)
            - tailgating_seconds: total seconds distance was < safe distance
            - minimum_distance: absolute closest distance to the lead car (return 0.0 if empty list)
            - tailgate_incidents: number of separate instances the car started tailgating
    """

def monitor_distance_check(distances,speeds):
    minimum_distance=min(distances)
    print("Minimum ditsance is",minimum_distance)
    tailgatingseconds=0
    tailgatingincidents=0
    danger=False
    if not distances:
        return("Invalid")
    for y,z in zip(distances,speeds):
        safedistance=(z*0.5)
        if y<safedistance:
            tailgatingseconds=tailgatingseconds+1
            if not danger:
                tailgatingincidents=tailgatingincidents+1
                danger=True
        else:
            danger=False
    return(tailgatingseconds,minimum_distance,tailgatingincidents)
