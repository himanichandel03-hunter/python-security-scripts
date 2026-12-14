import string
from random import*
def passcode(n):
    if n<8:
        print("password should have minimum 8 length")
    else:
        a=""
        a=choice(string.ascii_uppercase)
        a=a+(choice(string.ascii_lowercase))
        a=a+(choice(string.digits))
        a=a+(choice(['!','@','#','$','%','^','&','*']))
        rest=string.ascii_letters+" '!','@','#','$','%','^','&','*' "+string.digits
        a=a+"".join(sample(rest,n-4))
        s=list(a)
        shuffle(s)
        b="".join(s)
        return b
