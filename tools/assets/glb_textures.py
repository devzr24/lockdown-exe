# Textures des .glb de vegetation vers tex/foret (dossier a creer), avec une planche de controle. glb_foret.py reprend coun_3_c et coun_3_n (gravier).
import json,struct,io,sys
from PIL import Image,ImageDraw
S=Image.new('RGB',(1600,1500),(255,0,255));d=ImageDraw.Draw(S);k=0
for n,q in(('countryside_scene_free',[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]),('sagano_bamboo_forest',[0,3,4,10,11,14,15,17,20,21,22]),('low_poly_tree_scene_free',[0,1,2,4])):
    f=open(r'C:/Users/6336749/Desktop/assets/%s.glb'%n,'rb');f.read(12);l,=struct.unpack('<I4x',f.read(8));j=json.loads(f.read(l));f.read(8);o=f.tell()
    for mi in q:
        if mi>=len(j['materials']):continue
        m=j['materials'][mi];p=m.get('pbrMetallicRoughness',{})
        for tn,ti in(('c',p.get('baseColorTexture')),('n',m.get('normalTexture'))):
            if not ti:continue
            im=j['textures'][ti['index']]['source'];b=j['bufferViews'][j['images'][im]['bufferView']];f.seek(o+b.get('byteOffset',0));raw=f.read(b['byteLength']);I=Image.open(io.BytesIO(raw))
            I.save('tex/foret/%s_%d_%s.png'%(n[:4],mi,tn))
            if tn=='c':
                J=I.convert('RGBA').resize((195,195));S.paste(J,(k%8*200,k//8*215+15),J);d.text((k%8*200,k//8*215),'%s %d %s %s'%(n[:4],mi,I.size,I.mode),fill=(255,255,255));k+=1
S.save('tex/planche.png')
