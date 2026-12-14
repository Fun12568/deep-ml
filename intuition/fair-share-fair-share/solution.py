def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    n=len(values)
    sum=0
    for value in values:
        sum+=value
    return(sum/n)
