def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip
    n=len(speeds)
    sum=0
    for i in range(n):
        sum+=1/speeds[i]
    return(n/sum)
