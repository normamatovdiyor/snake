# Some Bullshit, I do not know

def main():
    items = "#"*3
    qw =[]
    print(len(items))

    for i in range(len(items)):
            qw.append("d")
            if i !=0:
                qw[0]=qw[0]+qw[-1]
                qw.pop()

    print(qw)

main()