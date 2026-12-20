from PIL import Image, ImageDraw
import json, zipfile, math
from pathlib import Path
root=Path(__file__).resolve().parent
W,H=48,52
palette={'ink':'#152b48','hair':'#265c91','hairlight':'#4e93c3','hood':'#79c8ed','hoodshade':'#57a5d8','white':'#e5f5ff','skin':'#ffe1cd','blush':'#ef99a2','blue':'#3677a8','dark':'#203851','shoe':'#294664','screen':'#40596e','screenlight':'#80e3eb'}
def frame(row,i):
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im)
    def rect(x,y,x2,y2,c):d.rectangle((x,y,x2,y2),fill=palette.get(c,c))
    def poly(points,c):d.polygon(points,fill=palette.get(c,c))
    def ell(x,y,x2,y2,c):d.ellipse((x,y,x2,y2),fill=palette.get(c,c))
    bob=([0,0,-1,-1,0,0,0,0][i] if row in (0,6,8) else ([0,-1,0,1,0,-1,0,1][i] if row in (1,2,7) else 0))
    if row==4: bob=[0,-4,-9,-4,0,0,0,0][i]
    if row==5:bob=[0,1,2,2,1,0,0,0][i]
    # all body coordinates use a stable ground and subpixel-free integer offsets
    def R(a,b,c,e,f):rect(a,b+bob,c,e+bob,f)
    def P(p,c):poly([(x,y+bob) for x,y in p],c)
    def E(a,b,c,e,f):ell(a,b+bob,c,e+bob,f)
    # whale tail on the hoodie, behind the body
    P([(31,30),(37,31),(41,29),(42,24),(44,26),(44,31),(47,32),(45,35),(40,36),(36,35),(32,38)],'ink')
    P([(33,32),(38,33),(42,30),(43,27),(43,32),(45,33),(43,34),(39,34),(35,36)],'hoodshade')
    # feet alternate for running; seated pose keeps them in place
    step=2 if i%2==0 and row in (1,2,7) else (-2 if row in (1,2,7) else 0)
    R(16,43,21,47+step,'ink');R(17,44,20,46+step,'shoe')
    R(26,43,31,47-step,'ink');R(27,44,30,46-step,'shoe')
    # hoodie and skirt/body
    P([(17,29),(31,29),(35,34),(35,42),(31,45),(17,45),(13,42),(13,34)],'ink')
    P([(18,31),(30,31),(33,35),(33,41),(30,43),(18,43),(15,41),(15,35)],'hoodshade')
    P([(20,31),(28,31),(31,35),(30,41),(18,41),(17,35)],'white')
    R(22,33,25,34,'blue')
    # head and hair
    P([(12,11),(15,7),(20,5),(28,5),(34,8),(37,13),(38,23),(35,31),(31,34),(16,34),(11,29),(9,22),(9,15)],'ink')
    P([(13,12),(16,8),(20,6),(28,6),(33,9),(35,13),(36,23),(33,30),(30,32),(17,32),(13,28),(11,22),(11,15)],'hair')
    # face
    P([(15,15),(19,12),(29,12),(33,16),(33,25),(30,29),(26,30),(21,30),(16,27),(14,23)],'skin')
    # fringe and long side locks
    P([(12,12),(17,9),(29,9),(34,13),(32,18),(27,15),(25,19),(21,16),(17,18),(14,24)],'hair')
    P([(14,10),(20,8),(25,9),(20,11),(17,14),(14,15)],'hairlight')
    P([(33,16),(36,17),(36,26),(32,31),(30,31),(32,25)],'hair')
    R(12,20,13,28,'hairlight')
    # whale hood top, small fin and white markings
    P([(10,13),(10,9),(14,5),(18,4),(20,1),(24,1),(27,4),(31,5),(36,8),(38,13),(34,15),(29,12),(16,12),(12,15)],'ink')
    P([(12,12),(12,9),(15,6),(20,5),(22,2),(24,2),(26,5),(31,6),(35,9),(36,12),(34,13),(30,10),(17,10),(13,13)],'hood')
    R(15,8,17,9,'white'); R(31,8,32,9,'blue')
    # eyes and facial expressions
    blink=(row==0 and i in (2,3)) or row==6
    if row==5:
        R(18,20,20,20,'ink'); R(19,19,19,21,'ink');R(27,20,29,20,'ink');R(28,19,28,21,'ink')
    elif blink or row==4:
        R(18,21,20,21,'ink');R(27,21,29,21,'ink')
    else:
        R(18,19,20,22,'ink');R(27,19,29,22,'ink');R(18,19,18,19,'white');R(27,19,27,19,'white')
    R(16,24,18,24,'blush');R(30,24,32,24,'blush')
    if row==4: R(22,24,25,25,'ink');R(23,24,24,24,'white')
    elif row==5: R(23,25,25,25,'ink')
    else:R(23,24,24,24,'ink')
    # hands and state props
    if row in (7,8):
        R(14,34,17,38,'skin'); R(31,34,34,38,'skin')
        P([(11,34),(35,34),(37,45),(9,45)],'ink')
        P([(13,35),(33,35),(34,42),(12,42)],'screen')
        R(14,43,32,43,'hairlight')
        R(22,37,24,39,'screenlight')
        if i%3==0:R(25,38,25,38,'white')
        if row==8:
            R(39,13,41,15,'white');R(42,10,44,12,'hood')
    elif row==3 or row==4:
        P([(14,33),(10,30),(8,26+(i%2)),(6,28+(i%2)),(8,34),(14,38)],'ink')
        P([(13,34),(10,32),(8,28+(i%2)),(7,29+(i%2)),(9,34),(13,36)],'hood')
        if row==4:
            P([(33,33),(37,27),(40,24),(42,27),(39,34),(34,38)],'ink');P([(34,33),(38,28),(40,26),(40,28),(38,34),(34,36)],'hood')
    else:
        R(12,34,16,39,'ink');R(13,35,15,38,'hood');R(32,34,35,39,'ink');R(33,35,34,38,'hood')
    if row==6:
        R(38,11,42,11,'hood');R(41,12,41,13,'hood');R(39,14,41,14,'hood');R(38,15,38,16,'hood');R(38,17,42,17,'hood')
    if row==5:
        R(39,12,40,16,'#f6a385');R(39,18,40,19,'#f6a385')
    if row==2: im=im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    return im.resize((192,208),Image.Resampling.NEAREST)
atlas=Image.new('RGBA',(1536,1872))
lengths=[6,8,8,4,5,8,6,6,6]
for y,n in enumerate(lengths):
    for i in range(n):
        atlas.paste(frame(y,i),(i*192,y*208))
atlas.save(root/'spritesheet.webp',lossless=True,exact=True)
manifest={'id':'dsh-whale-girl','displayName':'DSH クジラ娘','description':'An original blue whale girl desktop companion inspired by AI coding. Unofficial.','spritesheetPath':'spritesheet.webp','kind':'mascot'}
(root/'pet.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with zipfile.ZipFile(root/'dsh-whale-girl.codex-pet.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in ('pet.json','spritesheet.webp'): z.write(root/p,p)
preview=Image.new('RGBA',(48*3*3,52*3),(30,34,45,255))
for j,r in enumerate([0,7,4]):preview.alpha_composite(frame(r,0).resize((144,156),Image.Resampling.NEAREST),(j*144,0))
preview.save(root/'preview.png')
with Image.open(root/'spritesheet.webp') as t: assert t.size==(1536,1872) and t.mode=='RGBA'
with zipfile.ZipFile(root/'dsh-whale-girl.codex-pet.zip') as z: assert z.testzip() is None and set(z.namelist())=={'pet.json','spritesheet.webp'}
print((root/'spritesheet.webp').stat().st_size,(root/'dsh-whale-girl.codex-pet.zip').stat().st_size)
