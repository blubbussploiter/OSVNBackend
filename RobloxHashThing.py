
def get_contentserver(hash):
    i = 31;
    for t in hash:
        print(t)
        i = pow(i,ord(t))
    i = i % 8
    return i

s = get_contentserver("4df253f22f492b2199ba8c48d8cb0269")