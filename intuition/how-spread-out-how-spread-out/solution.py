import numpy as np
def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    values.sort()
    median_value = np.median(values)
    answer = 0
    for x in values:
        answer += (x - median_value)**2
    return np.sqrt(answer / len(values))
