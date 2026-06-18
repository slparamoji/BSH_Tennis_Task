def winner(points):
    g,p={'A':0,'B':0},{'A':0,'B':0}
    tb=False

    for x in points:
        p[x]+=1
        y='B' if x=='A' else 'A'

        if tb:
            if p[x]>=7 and p[x]-p[y]>=2:
                g[x]+=1
                return x,g
        else:
            if p[x]>=4 and p[x]-p[y]>=2:
                g[x]+=1
                p={'A':0,'B':0}

                if g[x]>=6 and g[x]-g[y]>=2:
                    return x,g

                if g['A']==6 and g['B']==6:
                    tb=True
                    p={'A':0,'B':0}