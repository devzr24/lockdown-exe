# Trace du sentier : points de passage, echantillons lisses tous les ~50 cm, longueur. Commun au masque et a la carte.
import math
K=[(4200,-19900),(4200,-19000),(3900,-18450),(2800,-18000),(1300,-16800),(900,-14600),(2300,-12600),(3100,-10400),(2000,-8300),(1700,-6700),(2900,-5400),(3700,-4600),(3400,-3500),(2500,-3150),(1000,-3080),(480,-2800),(420,-2400),(420,-2122)]
def smooth():
    P=[(2*K[0][0]-K[1][0],2*K[0][1]-K[1][1])]+K+[(420,-1800)];out=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3];n=max(2,int(math.dist(b,c)/50))
        for j in range(n):
            t=j/n;out.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in(0,1)))
    return out+[K[-1]]
S=smooth()
def length(p=S):return sum(math.dist(a,b) for a,b in zip(p,p[1:]))
DEPART=next(i for i in range(len(S)) if length(S[i:])<=15300)   # depart du joueur : 153 m avant la cour, 40 s de marche jusqu'a l'interphone, 27 s en courant (237 m au debut)
def cap(i):   # direction du sentier en S[i], en degres
    a,b=S[max(0,i-3)],S[min(len(S)-1,i+3)];return math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
def pres(x,y):return min(range(len(S)),key=lambda i:math.dist(S[i],(x,y)))   # repere du sentier le plus proche
X0,X1,Y0_,Y1_=-2600,7400,-22400,-1322   # emprise du sol
if __name__=='__main__':print(len(S),length(),length()/400)
