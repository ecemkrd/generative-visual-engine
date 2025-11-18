from PIL import Image, ImageDraw
from pathlib import Path
import math

class Engine:
    def __init__(self,out='assets/output'):
        Path(out).mkdir(parents=True,exist_ok=True)
        self.out=Path(out)

    def frame(self,t):
        img=Image.new('RGB',(800,800),'black')
        d=ImageDraw.Draw(img)
        cx=cy=400
        for i in range(360):
            a=math.radians(i)
            r=300+math.sin(a*3+t*0.05)*40
            x=cx+r*math.cos(a); y=cy+r*math.sin(a)
            d.line((cx,cy,x,y),fill='white')
        return img

    def render(self,n=60):
        for i in range(n):
            self.frame(i).save(self.out/f'frame_{i:04d}.png')

if __name__=='__main__':
    Engine().render()
