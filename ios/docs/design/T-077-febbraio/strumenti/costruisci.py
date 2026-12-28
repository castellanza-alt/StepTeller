import sys; from pezzi import *; import ritardo as R
S=D+"sorgenti/ios/docs/design/"; sys.path[:0]=[S+"T-037-primo-avvio/animato",S+"T-036-concetto/rive/slo-in-piedi"]
def gira(b):
    s=D+"rive/"+b+"/scene.rml"
    return dict(piume=R.molla(s,(-60,-140),165,.34,brezza=1.1),orecchio=R.molla(s,(-150,75),165,.42,brezza=.5,scatti=dict(fermo=[560],dorme=[300])))
def fai(fondo,suff,quali=("slo","entrata")):
    if "slo" in quali: print("slo KB",A.metti(D+"rive/base-slo",D+"rive/slo"+suff,gruppi(.5,("giorno","sera","notte"),gira("base-slo")),fondo)/1024)
    if "entrata" in quali: print("entrata KB",A.metti(D+"rive/base-entrata",D+"rive/entrata"+suff,gruppi(1.8,("giorno","notte"),gira("base-entrata")),fondo)/1024)
if __name__=="__main__":
    for b in ("base-slo","base-entrata"):
        for k,f in gira(b).items():
            for a in ("fermo","passo","corsa","dorme","saluta","esulta","tocco","entrata"):
                v=f(a)
                if v is not None: print(k,a,round(float(v.min()),1),round(float(v.max()),1),"fine",round(float(v[-1]),2),"inizio",round(float(v[0]),2))
    fai("D6E2E2","-prova")
