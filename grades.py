def average(scores):
    length = len(scores)
    total = sum(scores)
    return total/length

def letter(avg):
    if avg>90 :
        return 'A'
    elif avg>75:
        return 'B'
    elif avg>60:
        return 'C'
    else:
        return 'F'
