def average(scores):
    length = len(scores)
    total = sum(scores)
    return total/length

def letter(avg):
    if avg>90 :
        return 'A'
    elif avg>80:
        return 'B'
    elif avg>60:
        return 'C'
    else:
        return 'F'

def weightsfunction():
    return 3