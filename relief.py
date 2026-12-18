from math import exp,sin,cos
def ease(x):
 x=max(0,min(1,x))
 return x*x*(3-2*x)
def gradheight(x,y):
 return 1.55*ease((x-289)/30)*ease((444-x)/34)*ease((y+20)/6)*ease((10.4-y)/3.7)
def terrain(x,y):
 if 289<x<444 and -20<y<10.4:return gradheight(x,y)
 if x<79 or y<104 or y>680:return 0.
 m=ease((x-374)/195)*ease((y-115)/123)*ease((663-y)/152)
 hills=49*exp(-((x-655)/183)**2-((y-383)/155)**2)+22*exp(-((x-813)/143)**2-((y-479)/121)**2)
 hills+=5+2.5*sin(x*.039)*cos(y*.024)+1.8*sin(x*.063+y*.023)
 h=m*hills*ease((x-509)/98+max(0,(365-y)/132))
 park=4.8*ease((x-79)/75)*ease((y-118)/65)*ease((406-y)/84)*ease((355-x)/88)
 z=h+park
 if 257<x<519 and 104<y<372:
  # Blend to a common datum below the entire entrance and each of the glass walls.
  wt=ease((x-257)/49)*ease((519-x)/50)*ease((y-104)/31)*ease((372-y)/49)
  z=z+(3.6-z)*wt
 return z


