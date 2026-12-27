from PIL import Image, ImageDraw, ImageFont
import os, textwrap
W,H=1080,1350
base='workspace/bloomy-logo'
dana=f'{base}/fonts/Dana-Medium.ttf'
BROWN=(74,33,21); DARKPINK=(190,60,95)
def font(s): return ImageFont.truetype(dana,s)
def sample(name): return Image.open(f'{base}/{name}').convert('RGB').getpixel((5,5))
CREAM=sample('bloomy-logo-top-left-cream.jpg')
PINK=sample('bloomy-logo-top-right-pink.jpg')
BROWNBG=sample('bloomy-logo-bottom-left-brown.jpg')
def paste_logo(canvas,name,y,width):
    logo=Image.open(f'{base}/{name}').convert('RGB'); w,h=logo.size
    logo=logo.crop((int(w*0.03),int(h*0.28),int(w*0.97),int(h*0.72)))
    logo=logo.resize((width,int(width*logo.height/logo.width)),Image.LANCZOS)
    canvas.paste(logo,((W-width)//2,y)); return y+logo.height
def lines(d,y,text,size,fill,leading=1.55):
    for ln in text.split('\n'):
        d.text((W/2,y),ln,font=font(size),fill=fill,anchor='ma',direction='rtl',language='fa')
        y+=int(size*leading)
    return y
def slide(bg,logo_name,logo_y,logo_w,title,title_size,title_color,body,body_size,body_color,out):
    im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
    end=paste_logo(im,logo_name,logo_y,logo_w) if logo_name else logo_y
    y=lines(d,end+80,title,title_size,title_color)
    if body: lines(d,y+30,body,body_size,body_color)
    os.makedirs(os.path.dirname(out),exist_ok=True)
    im.save(out,quality=95)
    print(out)
