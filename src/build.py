import sys,base64,json,os
art,tpl,out=sys.argv[1:4]
names=["ash_idle","ash_walk","ash_jump","ash_sneeze","ash_eat","gordita_idle","gordita_nap","gordita_smack","coco_idle","coco_night","searcher_walk","bowl","house_bg","human_hold","intro_street","intro_hoarder","intro_pound","yard","gordita_walk","coco_walk","living_bg","kids_room"]
A={n:"data:image/png;base64,"+base64.b64encode(open(os.path.join(art,n+".png"),"rb").read()).decode() for n in names}
open(out,"w").write(open(tpl).read().replace("/*ASSETS*/",json.dumps(A)))
