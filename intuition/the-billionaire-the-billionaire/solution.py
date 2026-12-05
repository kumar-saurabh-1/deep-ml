import numpy as np
def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    # [ 1 2 3 4 100000]
    salaries.sort()
    # salaries.pop()
    typical_value = np.median(salaries)
    return typical_value
    
